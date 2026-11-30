"""Acesso à rede: intervalo mínimo entre pedidos, novas tentativas e nenhuma credencial em disco ou na tela.

As credenciais vão só em cabeçalho. Um desvio para outro servidor é recusado, porque levaria o cabeçalho junto.
"""
import time
import urllib.error
import urllib.parse
import urllib.request

AGENTE = "coleta-bibliografica/1.0 (Python urllib)"
TENTAR_DE_NOVO = (429, 500, 502, 503, 504)
OCULTO = "OCULTO"


class Falha(Exception):
    pass


class MesmoServidor(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        antes, depois = urllib.parse.urlsplit(req.full_url), urllib.parse.urlsplit(newurl)
        if depois.netloc != antes.netloc or depois.scheme != "https":
            raise Falha(f"desvio recusado de {antes.netloc} para {depois.scheme}://{depois.netloc}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Cliente:
    def __init__(self, intervalo: float, segredos=(), abrir=None, dormir=time.sleep, relogio=time.monotonic,
                 tentativas: int = 5, avisar=print, marca=None, hora=time.time):
        """`marca` é um arquivo com a hora do último pedido à base: o intervalo vale entre fórmulas e entre comandos."""
        self.intervalo, self.tentativas = intervalo, tentativas
        self.segredos = [s for s in segredos if s]
        self.abrir = abrir or urllib.request.build_opener(MesmoServidor).open
        self.dormir, self.relogio, self.avisar = dormir, relogio, avisar
        self.marca, self.hora = marca, hora
        self.ultimo = None

    def _aguardar(self) -> None:
        if self.ultimo is not None:
            passou = self.relogio() - self.ultimo
        else:
            try:
                passou = self.hora() - float(self.marca.read_text(encoding="ascii")) if self.marca else None
            except (OSError, ValueError):
                passou = None
        if passou is not None and passou < self.intervalo:
            self.dormir(min(self.intervalo, self.intervalo - passou))

    def _marcar(self) -> None:
        self.ultimo = self.relogio()
        if self.marca:
            self.marca.parent.mkdir(parents=True, exist_ok=True)
            self.marca.write_text(f"{self.hora():.3f}", encoding="ascii")

    def ocultar(self, dados):
        """Tira as credenciais de um texto ou de bytes, caso o serviço as devolva."""
        for s in self.segredos:
            dados = dados.replace(s.encode(), OCULTO.encode()) if isinstance(dados, bytes) else dados.replace(s, OCULTO)
        return dados

    def pedir(self, url: str, cabecalhos: dict | None = None, corpo: bytes | None = None) -> tuple:
        """(código, cabeçalhos da resposta, bytes). Repete em limite de uso e falha do servidor, com espera crescente."""
        if not url.startswith("https://"):
            raise Falha("só endereços https")
        for tentativa in range(1, self.tentativas + 1):
            self._aguardar()
            pedido = urllib.request.Request(url, data=corpo, headers={"User-Agent": AGENTE, **(cabecalhos or {})})
            try:
                with self.abrir(pedido, timeout=90) as r:
                    dados = r.read()
                    self._marcar()
                    return r.status, dict(r.headers.items()), self.ocultar(dados)
            except urllib.error.HTTPError as e:
                self._marcar()
                detalhe = self.ocultar(e.read()[:600]).decode("utf-8", "replace")
                cota = str(e.headers.get("X-ELS-Status", "") if e.headers else "").startswith("QUOTA")
                if e.code in TENTAR_DE_NOVO and not cota and tentativa < self.tentativas:
                    self._esperar(e.headers, tentativa, f"código {e.code}")
                    continue
                extra = " (cota do serviço esgotada)" if cota else ""
                raise Falha(f"código {e.code}{extra} em {self.ocultar(url)[:200]}: {' '.join(detalhe.split())}") from None
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                self._marcar()
                if tentativa < self.tentativas:
                    self._esperar(None, tentativa, "falha de conexão")
                    continue
                raise Falha(f"sem resposta de {self.ocultar(url)[:200]}: {self.ocultar(str(e))}") from None
        raise Falha("nenhuma tentativa feita")

    def _esperar(self, cabecalhos, tentativa: int, motivo: str) -> None:
        pedido = str(cabecalhos.get("Retry-After", "")) if cabecalhos else ""
        espera = float(pedido) if pedido.isdigit() else max(1.0, self.intervalo) * 2 ** tentativa
        espera = min(espera, 120.0)
        self.avisar(f"{motivo}; nova tentativa em {espera:.0f} s ({tentativa + 1} de {self.tentativas})")
        self.dormir(espera)
