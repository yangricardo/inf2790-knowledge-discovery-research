---
titulo: "Jobin-Ienca-Vayena-AI-ethics-MAIN-citUpdated-usletter"
title: "panorama global das diretrizes de ética em IA"
sidebar_label: "Jobin-2019-ai-ethics-guidelines"
type: Extracted Text
resource: "https://arxiv.org/pdf/1906.11668"
sources:
  - resource: "https://arxiv.org/pdf/1906.11668"
  - resource: "https://arxiv.org/abs/1906.11668"
  - resource: "https://doi.org/10.1038/s42256-019-0088-2"
  - resource: ../referencias-pdf/Jobin-2019-ai-ethics-guidelines.pdf
  - resource: ../fichas-de-leitura/Jobin-2019-ai-ethics-guidelines.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/1906.11668"
pdf-local: ../referencias-pdf/Jobin-2019-ai-ethics-guidelines.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1TY2ZYwQsCpXAGY4ayINmlZGPBvJ7777X/view"
url-inferida: nao
sha256-pdf: 55b194a2240867dd6b8b8618d84d58c33b335b31b6b22076863a6fc9b6d1551e
paginas: 42
paginas-com-texto: 42
imagens-unicas: 2
paginas-com-tabela-em-colunas: []
tabelas-html: 12
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Jobin-2019-ai-ethics-guidelines.md
---

# panorama global das diretrizes de ética em IA

> **PDF original:** [https://arxiv.org/pdf/1906.11668](https://arxiv.org/pdf/1906.11668) · **DOI:** [https://doi.org/10.1038/s42256-019-0088-2](https://doi.org/10.1038/s42256-019-0088-2) · **Página do artigo:** [https://arxiv.org/abs/1906.11668](https://arxiv.org/abs/1906.11668) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Jobin-2019-ai-ethics-guidelines.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1TY2ZYwQsCpXAGY4ayINmlZGPBvJ7777X/view) · **Ficha de leitura:** [Jobin-2019-ai-ethics-guidelines.md](../fichas-de-leitura/Jobin-2019-ai-ethics-guidelines.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (42 páginas); 2 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 12 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/1906.11668#page=1)*

## Artificial Intelligence: the global landscape of ethics guidelines

Anna Jobin a , Marcello Ienca a , Effy Vayena a \*

a Health Ethics & Policy Lab, ETH Zurich, 8092 Zurich, Switzerland

\* Corresponding author: [e-mail omitido]

Preprint version

© The authors 2019

## ABSTRACT

In the last five years, private companies, research institutions as well as public sector organisations have issued principles and guidelines for ethical AI, yet there is debate about both what constitutes “ethical AI” and which ethical requirements, technical standards and best practices are needed for its realization. To investigate whether a global agreement on these questions is emerging, we mapped and analyzed the current corpus of principles and guidelines on ethical AI. Our results reveal a global convergence emerging around five ethical principles (transparency, justice and fairness, non-maleficence, responsibility and privacy), with substantive divergence in relation to how these principles are interpreted; why they are deemed important; what issue, domain or actors they pertain to; and how they should be implemented. Our findings highlight the importance of integrating guidelinedevelopment efforts with substantive ethical analysis and adequate implementation strategies.

*[página 2 do PDF](https://arxiv.org/pdf/1906.11668#page=2)*

## MAIN ARTICLE

## Introduction

Artificial Intelligence (AI), or the theory and development of computer systems able to perform tasks normally requiring human intelligence, is widely heralded as an ongoing “revolution” transforming science and society altogether1,2. While approaches to AI such as machine learning, deep learning and artificial neural networks are reshaping data processing and analysis3 , autonomous and semi-autonomous systems are being increasingly used in a variety of sectors including healthcare, transportation and the production chain4. In light of its powerful transformative force and profound impact across various societal domains, AI has sparked ample debate about the principles and values that should guide its development and use5,6. Fears that AI might jeopardize jobs for human workers7, be misused by malevolent actors8 , elude accountability or inadvertently disseminate bias and thereby undermine fairness9 have been at the forefront of the recent scientific literature and media coverage. Several studies have discussed the topic of ethical AI10–13, notably in metaassessments^{14-16}\$ o r i n r e l a t i o n t o s y s t e m i c r i s k s  $^{17,18}$  a n d u n i n t e n d e d n e g a t i v e c o n s e q u e n c e s\$ like algorithmic bias or discrimination19–21.

National and international organisations have responded to these societal fears by developing ad hoc expert committees on AI, often commissioned with the drafting of policy documents. These include the High-Level Expert Group on Artificial Intelligence appointed by the European Commission, the expert group on AI in Society of the Organisation for Economic Co-operation and Development (OECD), the Advisory Council on the Ethical Use of Artificial Intelligence and Data in Singapore, and the select committee on Artificial Intelligence of the United Kingdom (UK) House of Lords. As part of their institutional appointments, these committees have produced or are reportedly producing reports and guidance documents on AI. Similar efforts are taking place in the private sector, especially among corporations who rely on AI for their business. In 2018 alone, companies such as Google and SAP have publicly released AI guidelines and principles. Declarations and recommendations have also been issued by professional associations and non-profit organisations such as the Association of Computing Machinery (ACM), Access Now and Amnesty International. The intense efforts of such a diverse set of stakeholders in issuing AI principles and policies demonstrate not only the need for ethical guidance, but also the

*[página 3 do PDF](https://arxiv.org/pdf/1906.11668#page=3)*

strong interest of these stakeholders to shape the ethics of AI in ways that meet their respective priorities16. Notably, the private sector’s involvement in the AI-ethics arena has been called into question for potentially using such high-level soft-policy as a portmanteau to either render a social problem technical16 or to eschew regulation altogether22. Beyond the composition of the groups that have produced ethical guidance on AI, the content of this guidance itself is of interest. Are these various groups converging on what ethical AI should be, and the ethical principles that will determine the development of AI? If they diverge, what are these differences and can they be reconciled?

To answer these questions, we conducted a scoping review of the existing corpus of guidelines on ethical AI. Our analysis aims at mapping the global landscape of existing principles and guidelines for ethical AI and thereby determining whether a global convergence is emerging regarding both the principles for ethical AI and the requirements for its realization. This analysis will inform scientists, research institutions, funding agencies, governmental and inter-governmental organisations and other relevant stakeholders involved in the advancement of ethically responsible innovation in AI.

## Results

Our search identified 84 documents containing ethical principles or guidelines for AI (cf. Table 1). Data reveal a significant increase over time in the number of publications, with 88% having been released after 2016 (cf. SI Table S1). Data breakdown by type and geographic location of issuing organisation (cf. SI Table S1) shows that most documents were produced by private companies (n=19; 22.6%) and governmental agencies respectively (n=18; 21.4%), followed by academic and research institutions (n=9; 10.7%), inter-governmental or supra-national organisations (n=8; 9.5%), non-profit organisations and professional associations/scientific societies (n=7 each; 8.3% each), private sector alliances (n=4; 4.8%), research alliances (n=1; 1.2%), science foundations (n=1; 1.2%), federations of worker unions (n=1; 1.2%) and political parties (n=1; 1.2%). Four documents were issued by initiatives belonging to more than one of the above categories and four more could not be classified at all (4.8% each).

*[página 4 do PDF](https://arxiv.org/pdf/1906.11668#page=4)*

## Table 1- Ethical guidelines for AI by country of issuer

<table>
<tr><th>Name of Document/Website</th><th>Issuer</th><th>Country of</th></tr>
<tr><td></td><td></td><td>issuer</td></tr>
<tr><td>Artificial Intelligence. Australia's Ethics Framework. A</td><td>Department of Industry Innovation and Science</td><td>Australia</td></tr>
<tr><td>discussion Paper</td><td></td><td></td></tr>
<tr><td>Montréal Declaration: Responsible AI</td><td>Université de Montréal</td><td>Canada</td></tr>
<tr><td>Work in the age of artificial intelligence. Four perspectives on the</td><td>Ministry of Economic Affairs and Employment</td><td>Finland</td></tr>
<tr><td>economy, employment, skills and ethics</td><td></td><td></td></tr>
<tr><td>Tieto’s AI ethics guidelines</td><td>Tieto</td><td>Finland</td></tr>
<tr><td>Commitments and principles</td><td>OP Group</td><td>Finland</td></tr>
<tr><td>How can humans keep the upper hand? Report on the ethical</td><td>French Data Protection Authority (CNIL)</td><td>France</td></tr>
<tr><td>matters raised by AI algorithms</td><td></td><td></td></tr>
<tr><td>For a meaningful Artificial Intelligence. Towards a French and</td><td>Mission Villani</td><td>France</td></tr>
<tr><td>European strategy</td><td></td><td></td></tr>
<tr><td>Ethique de la recherche en robotique</td><td>CERNA (Allistene)</td><td>France</td></tr>
<tr><td>AI Guidelines</td><td>Deutsche Telekom</td><td>Germany</td></tr>
<tr><td>SAP’s guiding principles for artificial intelligence</td><td>SAP</td><td>Germany</td></tr>
<tr><td>Automated and Connected Driving: Report</td><td>Federal Ministry of Transport and Digital Infrastructure, Ethics</td><td>Germany</td></tr>
<tr><td></td><td>Commission</td><td></td></tr>
<tr><td>Ethics Policy</td><td>Icelandic Institute for Intelligent Machines (IIIM)</td><td>Iceland</td></tr>
<tr><td>Discussion Paper: National Strategy for Artificial Intelligence</td><td>National Institution for Transforming India (Niti Aayog)</td><td>India</td></tr>
<tr><td>L'intelligenzia artificiale al servizio del cittadino</td><td>Agenzia per l'Italia Digitale (AGID)</td><td>Italy</td></tr>
<tr><td>The Japanese Society for Artificial Intelligence Ethical</td><td>Japanese Society for Artificial Intelligence</td><td>Japan</td></tr>
<tr><td>Guidelines</td><td></td><td></td></tr>
<tr><td>Report on Artificial Intelligence and Human Society (Unofficial</td><td>Advisory Board on Artificial Intelligence and Human Society</td><td>Japan</td></tr>
<tr><td>translation)</td><td>(initiative of the Minister of State for Science and Technology</td><td></td></tr>
<tr><td></td><td>Policy)</td><td></td></tr>
<tr><td>Draft AI R&amp;D Guidelines for International Discussions</td><td>Institute for Information and Communications Policy (IICP), The</td><td>Japan</td></tr>
<tr><td></td><td>Conference toward AI Network Society</td><td></td></tr>
<tr><td>Sony Group AI Ethics Guidelines</td><td>SONY</td><td>Japan</td></tr>
<tr><td>Human Rights in the Robot Age Report</td><td>The Rathenau Institute</td><td>Netherlands</td></tr>
<tr><td>Dutch Artificial Intelligence Manifesto</td><td>Special Interest Group on Artificial Intelligence (SIGAI), ICT</td><td>Netherlands</td></tr>
<tr><td></td><td>Platform Netherlands (IPN)</td><td></td></tr>
<tr><td>Artificial intelligence and privacy</td><td>The Norwegian Data Protection Authority</td><td>Norway</td></tr>
<tr><td>Discussion Paper on Artificial Intelligence (AI) and Personal</td><td>Personal Data Protection Commission Singapore</td><td>Singapore</td></tr>
<tr><td>Data - Fostering Responsible Development and Adoption of AI</td><td></td><td></td></tr>
<tr><td>Mid- to Long-Term Master Plan in Preparation for the Intelligent</td><td>Government of the Republic of Korea</td><td>South Korea</td></tr>
<tr><td>Information Society</td><td></td><td></td></tr>
<tr><td>AI Principles of Telefónica</td><td>Telefonica</td><td>Spain</td></tr>
<tr><td>AI Principles &amp; Ethics</td><td>Smart Dubai</td><td>UAE</td></tr>
<tr><td>Principles of robotics</td><td>Engineering and Physical Sciences Research Council UK (EPSRC)</td><td>UK</td></tr>
<tr><td>The Ethics of Code: Developing AI for Business with Five Core</td><td>Sage</td><td>UK</td></tr>
<tr><td>Principles</td><td></td><td></td></tr>
<tr><td>Big data, artificial intelligence, machine learning and data</td><td>Information Commissioner's Office</td><td>UK</td></tr>
<tr><td>protection</td><td></td><td></td></tr>
<tr><td>DeepMind Ethics &amp; Society Principles</td><td>DeepMind Ethics &amp; Society</td><td>UK</td></tr>
<tr><td>Business Ethics and Artificial Intelligence</td><td>Institute of Business Ethics</td><td>UK</td></tr>
<tr><td>AI in the UK: ready, willing and able?</td><td>UK House of Lords, Select Committee on Artificial Intelligence</td><td>UK</td></tr>
<tr><td>Artificial Intelligence (AI) in Health</td><td>Royal College of Physicians</td><td>UK</td></tr>
<tr><td>Initial code of conduct for data-driven health and care technology</td><td>UK Department of Health &amp; Social Care</td><td>UK</td></tr>
<tr><td>Ethics Framework - Responsible AI</td><td>Machine Intelligence Garage Ethics Committee</td><td>UK</td></tr>
<tr><td>The responsible AI framework</td><td>PriceWaterhouseCoopers UK</td><td>UK</td></tr>
<tr><td>Responsible AI and robotics. An ethical framework.</td><td>Accenture UK</td><td>UK</td></tr>
<tr><td>Machine learning: the power and promise of computers that learn</td><td>The Royal Society</td><td>$\mathrm { U K }$</td></tr>
<tr><td>by example</td><td></td><td></td></tr>
<tr><td>Ethical, social, and political challenges of Artificial Intelligence</td><td>Future Advocacy</td><td>UK</td></tr>
<tr><td>in Health</td><td></td><td></td></tr>
<tr><td>Unified Ethical Frame for Big Data Analysis. IAF Big Data</td><td>The Information Accountability Foundation</td><td>$\mathrm { U K }$</td></tr>
<tr><td>Ethics Initiative, Part A</td><td></td><td></td></tr>
<tr><td>The AI Now Report. The Social and Economic Implications of</td><td>AI Now Institute</td><td>USA</td></tr>
<tr><td>Artificial Intelligence Technologies in the Near-Term</td><td></td><td></td></tr>
<tr><td>Statement on Algorithmic Transparency and Accountability</td><td>Association for Computing Machinery (ACM)</td><td>USA</td></tr>
<tr><td>AI Principles</td><td>Future of Life Institute</td><td>USA</td></tr>
<tr><td>AI - Our approach</td><td>Microsoft</td><td>USA</td></tr>
<tr><td>Artificial Intelligence. The Public Policy Opportunity</td><td>Intel Corporation</td><td>USA</td></tr>
<tr><td>IBM’s Principles for Trust and Transparency</td><td>IBM</td><td>USA</td></tr>
<tr><td>OpenAI Charter</td><td>OpenAI</td><td>USA</td></tr>
<tr><td>Our principles</td><td>Google</td><td>USA</td></tr>
<tr><td>Policy Recommendations on Augmented Intelligence in Health</td><td>American Medical Association (AMA)</td><td>USA</td></tr>
<tr><td>Care H-480.940</td><td></td><td></td></tr>
<tr><td>Everyday Ethics for Artificial Intelligence. A practical guide for</td><td>$\mathrm { I B M }$</td><td>USA</td></tr>
<tr><td>designers &amp; developers</td><td></td><td></td></tr>
<tr><td>Governing Artificial Intelligence. Upholding Human Rights &amp;</td><td>Data &amp; Society</td><td>USA</td></tr>
<tr><td>Dignity</td><td></td><td></td></tr>
<tr><td>Intel’s AI Privacy Policy White Paper. Protecting individuals’</td><td>Intel Corporation</td><td>USA</td></tr>
<tr><td>privacy and data in the artificial intelligence world</td><td></td><td></td></tr>
<tr><td>Introducing Unity’s Guiding Principles for Ethical AI – Unity</td><td>Unity Technologies</td><td>USA</td></tr>
<tr><td>Blog</td><td></td><td></td></tr>
<tr><td>Digital Decisions</td><td>Center for Democracy &amp; Technology</td><td>USA</td></tr>
<tr><td>Science, Law and Society (SLS) Initiative</td><td>The Future Society</td><td>USA</td></tr>
<tr><td>AI Now 2018 Report</td><td>AI Now Institute</td><td>USA</td></tr>
<tr><td>Responsible bots: 10 guidelines for developers of conversational</td><td>Microsoft</td><td>USA</td></tr>
<tr><td>AI</td><td></td><td></td></tr>
<tr><td>Preparing for the future of Artificial Intelligence</td><td>Executive Office of the President; National Science and Technology</td><td>USA</td></tr>
<tr><td></td><td>Council; Committee on Technology</td><td></td></tr>
<tr><td>The National Artificial Intelligence Research and Development</td><td>National Science and Technology Council; Networking and</td><td>USA</td></tr>
<tr><td>Strategic Plan</td><td>Information Technology Research and Development Subcommittee</td><td></td></tr>
</table>

*[página 5 do PDF](https://arxiv.org/pdf/1906.11668#page=5)*

<table>
<tr><th>AI Now 2017 Report</th><th>AI Now Institute</th><th>$\mathrm { U S A }$</th></tr>
<tr><td>Position on Robotics and Artificial Intelligence</td><td>The Greens (Green Working Group Robots)</td><td>EU</td></tr>
<tr><td>Report with recommendations to the Commission on Civil Law</td><td>European Parliament</td><td>EU</td></tr>
<tr><td>Rules on Robotics</td><td></td><td></td></tr>
<tr><td>Ethics Guidelines for Trustworthy AI</td><td>High-Level Expert Group on Artificial Intelligence</td><td>EU</td></tr>
<tr><td>AI4People—An Ethical Framework for a Good AI Society:</td><td>AI4People</td><td>EU</td></tr>
<tr><td>Opportunities, Risks, Principles, and Recommendations</td><td></td><td></td></tr>
<tr><td>European ethical Charter on the use of Artificial Intelligence in</td><td>Concil of Europe: European Commission for the efficiency of</td><td>EU</td></tr>
<tr><td>judicial systems and their environment</td><td>Justice (CEPEJ)</td><td></td></tr>
<tr><td>Statement on Artificial Intelligence, Robotics and 'Autonomous'</td><td>European Commission, European Group on Ethics in Science and</td><td>EU</td></tr>
<tr><td>Systems</td><td>New Technologies</td><td></td></tr>
<tr><td>Artificial Intelligence and Machine Learning: Policy Paper</td><td>Internet Society</td><td>international</td></tr>
<tr><td>Report of COMEST on Robotics Ethics</td><td>COMEST/UNESCO</td><td>international</td></tr>
<tr><td>Ethical Principles for Artificial Intelligence and Data Analytics</td><td>Software &amp; Information Industry Association (SIIA), Public Policy</td><td>international</td></tr>
<tr><td></td><td>Division</td><td></td></tr>
<tr><td>ITI AI Policy Principles</td><td>Information Technology Industry Council (ITI)</td><td>international</td></tr>
<tr><td>Ethically Aligned Design. A Vision for Prioritizing Human Well-</td><td>Institute of Electrical and Electronics Engineers (IEEE), The IEEE</td><td>international</td></tr>
<tr><td>being with Autonomous and Intelligent Systems, version 2</td><td>Global Initiative on Ethics of Autonomous and Intelligent Systems</td><td></td></tr>
<tr><td>Top 10 Principles for Ethical Artificial Intelligence</td><td>UNI Global Union</td><td>international</td></tr>
<tr><td>The Malicious Use of Artificial Intelligence: Forecasting,</td><td>Future of Humanity Institute; University of Oxford; Centre for the</td><td>international</td></tr>
<tr><td>Prevention, and Mitigation</td><td>Study of Existential Risk; University of Cambridge; Center for a</td><td></td></tr>
<tr><td></td><td>New American Security; Electronic Frontier Foundation; OpenAI</td><td></td></tr>
<tr><td>White Paper: How to Prevent Discriminatory Outcomes in</td><td>WEF, Global Future Council on Human Rights 2016-2018</td><td>international</td></tr>
<tr><td>Machine Learning</td><td></td><td></td></tr>
<tr><td>Privacy and Freedom of Expression In the Age of Artificial</td><td>Privacy International &amp; Article 19</td><td>international</td></tr>
<tr><td>Intelligence</td><td></td><td></td></tr>
<tr><td>The Toronto Declaration: Protecting the right to equality and non-</td><td>Access Now ; Amnesty International</td><td>international</td></tr>
<tr><td>discrimination in machine learning systems</td><td></td><td></td></tr>
<tr><td>Charlevoix Common Vision for the Future of Artificial</td><td>Leaders of the G7</td><td>international</td></tr>
<tr><td>Intelligence</td><td></td><td></td></tr>
<tr><td>Artificial Intelligence: open questions about gender inclusion</td><td>W20</td><td>international</td></tr>
<tr><td>Declaration on ethics and data protection in Artificial Intelligence</td><td>ICDPPC</td><td>international</td></tr>
<tr><td>Universal Guidelines for Artificial Intelligence</td><td>The Public Voice</td><td>international</td></tr>
<tr><td>Ethics of AI in Radiology: European and North American</td><td>American College of Radiology; European Society of Radiology;</td><td>international</td></tr>
<tr><td>Multisociety Statement</td><td>Radiology Society of North America; Society for Imaging</td><td></td></tr>
<tr><td></td><td>Informatics in Medicine; European Society of Medical Imaging</td><td></td></tr>
<tr><td></td><td>Informatics; Canadian Association of Radiologists; American</td><td></td></tr>
<tr><td></td><td>Association of Physicists in Medicine</td><td></td></tr>
<tr><td>Ethically Aligned Design: A Vision for Prioritizing Human Well-</td><td>Institute of Electrical and Electronics Engineers (IEEE), The IEEE</td><td>international</td></tr>
<tr><td>being with Autonomous and Intelligent Systems, First Edition</td><td>Global Initiative on Ethics of Autonomous and Intelligent Systems</td><td></td></tr>
<tr><td>(EAD1e)</td><td></td><td></td></tr>
<tr><td>Tenets</td><td>Partnership on AI</td><td>n.a.</td></tr>
<tr><td>Principles for Accountable Algorithms and a Social Impact</td><td>Fairness, Accountability, and Transparency in Machine Learning</td><td>n.a.</td></tr>
<tr><td>Statement for Algorithms</td><td>(FATML)</td><td></td></tr>
<tr><td>10 Principles of responsible AI</td><td>Women leading in AI</td><td>n.a.</td></tr>
</table>

In terms of geographic distribution, data show a significant representation of more economically developed countries (MEDC), with the USA (n=20; 23.8%) and the UK (n=14; 16.7%) together accounting for more than a third of all ethical AI principles, followed by Japan (n=4; 4.8%), Germany, France, and Finland (each n=3; 3.6% each). The cumulative number of sources from the European Union, comprising both documents issued by EU institutions (n=6) and documents issued within each member state (13 in total), accounts for 19 documents overall. African and South-American countries are not represented independently from international or supra-national organisations (cf. Figure 1).

*[página 6 do PDF](https://arxiv.org/pdf/1906.11668#page=6)*

Figure 1- Geographic distribution of issuers of ethical AI guidelines by number of documents released

Figure 1: Geographic distribution of issuers of ethical AI guidelines by number of documents released. Most ethics guidelines are released in the United States (n=20) and within the European Union (19), followed by the United Kingdom (14) and Japan (4). Canada, Iceland, Norway, the United Arab Emirates, India, Singapore, South Korea, Australia are represented with 1 document each. Having endorsed a distinct G7 statement, member states of the G7 countries are highlighted separately. Map created using mapchart.net.

Data breakdown by target audience indicates that most principles and guidelines are addressed to multiple stakeholder groups (n=27; 32.1%). Another significant portion of the documents is self-directed, as they are addressed to a category of stakeholders within the sphere of activity of the issuer such as the members of the issuing organisation or the issuing company’s employees (n=24; 28.6%). Finally, some documents target the public sector (n=10; 11.9%), the private sector (n=5; 6.0%), or other specific stakeholders beyond members of the issuing organisation, namely developers or designers (n=3; 3.6%), ‘organisations’ (n=1; 1.2%) and researchers (n=1; 1.2%). 13 sources (15.5%) do not specify their target audience (cf. SI Table S1).

Eleven overarching ethical values and principles have emerged from our content analysis. These are, by frequency of the number of sources in which they were featured: transparency, justice and fairness, non-maleficence, responsibility, privacy, beneficence, freedom and autonomy, trust, dignity, sustainability, and solidarity (cf. Table 2).

![imagem 1 da página 6 do PDF (815x346 px)](imagens/a1cea22defd6c83a.png)

*[página 7 do PDF](https://arxiv.org/pdf/1906.11668#page=7)*

Table 2 – Ethical principles identified in existing AI guidelines

<table>
<tr><th>Ethical principle</th><th>Number of</th><th>Included codes</th></tr>
<tr><td></td><td>documents</td><td></td></tr>
<tr><td>Transparency</td><td>73/84</td><td>Transparency, explainability, explicability, understandability,</td></tr>
<tr><td></td><td></td><td>interpretability, communication, disclosure, showing</td></tr>
<tr><td>Justice &amp; fairness</td><td>68/84</td><td>Justice, fairness, consistency, inclusion, equality, equity, (non-)bias,</td></tr>
<tr><td></td><td></td><td>(non-)discrimination, diversity, plurality, accessibility, reversibility,</td></tr>
<tr><td></td><td></td><td>remedy, redress, challenge, access and distribution</td></tr>
<tr><td>Non-maleficence</td><td>60/84</td><td>Non-maleficence, security, safety, harm, protection, precaution,</td></tr>
<tr><td></td><td></td><td>prevention, integrity (bodily or mental), non-subversion</td></tr>
<tr><td>Responsibility</td><td>60/84</td><td>Responsibility, accountability, liability, acting with integrity</td></tr>
<tr><td>Privacy</td><td>47/84</td><td>Privacy, personal or private information</td></tr>
<tr><td>Beneficence</td><td>41/84</td><td>Benefits, beneficence, well-being, peace, social good, common good</td></tr>
<tr><td>Freedom &amp;</td><td>34/84</td><td>Freedom, autonomy, consent, choice, self-determination, liberty,</td></tr>
<tr><td>autonomy</td><td></td><td>empowerment</td></tr>
<tr><td>Trust</td><td>28/84</td><td>Trust</td></tr>
<tr><td>Sustainability</td><td>14/84</td><td>Sustainability, environment (nature), energy, resources (energy)</td></tr>
<tr><td>Dignity</td><td>13/84</td><td>Dignity</td></tr>
<tr><td>Solidarity</td><td>6/84</td><td>Solidarity, social security, cohesion</td></tr>
</table>

No single ethical principle appeared to be common to the entire corpus of documents, although there is an emerging convergence around the following principles: transparency, justice and fairness, non-maleficence, responsibility, and privacy. These principles are referenced in more than half of all the sources. Nonetheless, further thematic analysis reveals significant semantic and conceptual divergences in both how the eleven ethical principles are interpreted and the specific recommendations or areas of concern derived from each. A detailed thematic evaluation is presented in the following.

## Transparency

Featured in 73/84 sources, transparency is the most prevalent principle in the current literature. Thematic analysis reveals significant variation in relation to the interpretation,

*[página 8 do PDF](https://arxiv.org/pdf/1906.11668#page=8)*

justification, domain of application, and mode of achievement. References to transparency comprise efforts to increase explainability, interpretability or other acts of communication and disclosure (cf. Table 2). Principal domains of application include data use23–26, human- AI interaction^{23,27-35},\$ a u t o m a t e d d e c i s i o n s ^ { 2 6 , 3 6 - 4 6 } ,\$ and the purpose of data use or application of AI systems24,27,47–51. Primarily, transparency is presented as a way to minimize harm and improve AI36–38,44,45,49,52–55, though some sources underline its benefit for legal reasons^{37,45,46,49,50,52}\,\,\$ o r  $\mathrm{~to~}$  f o s t e r  $^{23,24,29,33,36,37,48,51,52,56-58}.\,\textrm{A}$  f e w  $\textrm{sources}$  a l s o l i n k\$ transparency to dialogue, participation, and the principles of democracy30,41,49,50,52,59

To achieve greater transparency, many sources suggest increased disclosure of information by those developing or deploying AI systems36,51,60,61, although specifications regarding what should be communicated vary greatly: use of AI45, source code31,52,62, data use35,47,50,58, evidence  $\mathrm { ~ b a s e ~ f o r ~ A I ~ }$  use^{57},~limitations^{25.33,47,58,60,63},~\mathrm{~laws}^{62,64},~\mathrm{~responsibility~for~AI^{40},~} investments in  $\mathrm { A I } ^ { 4 4 , 6 5 }$  and possible impact^{66}. The provision of explanations  $^ { \cdot } i n$  non-technical terms’26 or auditable by humans37,60 is encouraged. Whereas audits and auditability^{28,39,44,45,50,59,61,62,67,68}\$ a r e m a i n l y p r o p o s e d b y d a t a p r o t e c t i o n o f f i c e s a n d N P O s ,\$ it is mostly the private sector that suggests technical solutions27,30,52,59,69,70. Alternative measures focus on oversight^{45,47,48,55,62},\$ i n t e r a c t i o n a n d m e d i a t i o n w i t h s t a k e h o l d e r s a n d t h e\$ public24,32,36,51,61,71 and the facilitation of whistleblowing36,60.

## Justice, fairness, and equity

Justice is mainly expressed in terms of fairness^{23,25,27-29,48,50,58,60,66,72-77},\$ a n d o f p r e v e n t i o n ,\$ monitoring or mitigation of unwanted bias23,28,33,40,47,52,54,58,64,69,73,74,78–80 and discrimination28,33,36,38,44,45,50,55,56,60,68,81–84, the latter being significantly less referenced than the first two by the private sector. Whereas some sources focus on justice as respect for diversity31,38,56,59,65,66,70,72,78,80,85,86, inclusion31,45,47,51,72,80 and equality41,45,51,59,60,72,78, others call for a possibility to appeal or challenge decisions28,35–37,74,79, or the right to redress^{33,42,45,46,50,68,85}\$ a n d r e m e d y ^ { 4 5 , 4 8 } . S o u r c e s a l s o e m p h a s i z e t h e i m p o r t a n c e o f f a i r a c c e s s\$ to AI^{59,70,87},\$ t o d a t a ^ { 3 , 3 7 , 4 4 , 6 7 , 8 3 , 8 8 - 9 0 } ,\$ and to the benefits of AI^{37,38,80,91}. Issuers from the public sector place particular emphasis on AI’s impact on the labor market^{37,38,5,84,92},\$ a n d t h e n e e d\$ to address democratic^{33,38,59,73}\$ o r s o c i e t a l ^ { 3 1 , 4 8 , 5 , 6 5 }\$ issues. Sources focusing on the risk of biases within datasets underline the importance of acquiring and processing accurate, complete and diverse data23,28,52,70,93, especially training data27,33,35,38,52,58.

*[página 9 do PDF](https://arxiv.org/pdf/1906.11668#page=9)*

If specified, the preservation and promotion of justice are proposed to be pursued through: (a) technical solutions such as standards^{50,68,89}\$ o r e x p l i c i t n o r m a t i v e e n c o d i n g ^ { 2 8 , 3 7 , 4 3 , 6 7 } ; ( b )\$ transparency^{54,62},\$ n o t a b l y b y p r o v i d i n g i n f o r m a t i o n ^ { 3 6 , 3 8 , 7 9 }\$ and raising public awareness of existing rights and regulation^{28,59}; (c) testing^{52,58,67,69},\$ m o n i t o r i n g ^ { 5 4 , 5 6 } a n d a u d i t i n g ^ { 3 9 , 4 6 , 5 0 , 6 7 ,\$ the preferred solution of notably data protection offices; (d) developing or strengthening the rule of law and the right to appeal, recourse, redress, or remedy37,38,42,45,46,48,68,74,79; (e) via systemic changes and processes such as governmental action42,45,87,92 and oversight94, a more interdisciplinary^{47,65,85,93}\$ o r o t h e r w i s e d i v e r s e ^ { 5 8 , 5 9 , 7 0 , 8 5 , 8 7 , 9 5 }\$ workforce, as well as better inclusion of civil society or other relevant stakeholders in an interactive manner28,33,41,46,55,57,58,65,68,69,79,80,86 and increased attention to the distribution of benefits25,33,38,48,63,76.

## Non-maleficence

References to non-maleficence outweigh those to beneficence by a factor of 1.5 and encompass general calls for safety and security^{80,90,96,97}\$ o r s t a t e t h a t A I s h o u l d n e v e r c a u s e\$ foreseeable or unintentional harm23,30,33,56,60,79. More granular considerations entail the avoidance of specific risks or potential harms, e.g. intentional misuse via cyberwarfare and malicious hacking51,53,54,78,81,89, and suggest risk-management strategies. Harm is primarily interpreted as discrimination38,44,47,48,50,95,98, violation of privacy23,35,44,64,78,98,99, or bodily  $\mathrm { h a r m ^ { 2 5 , 3 0 , 3 1 , 3 3 , 5 6 , 9 6 , 1 0 0 } . }$  Less frequent characterizations include loss of trust^{30}\,\mathrm{or}\,\mathrm{skills^{44}}, ‘radical individualism’38, the risk that technological progress might outpace regulatory measures57, negative impacts on long-term social well-being44, on infrastructure44, or on psychological^{35,56},\$ e m o t i o n a l ^ { 5 6 } o r e c o n o m i c a s p e c t s ^ { 4 4 , 5 6 } .\$

Harm-prevention guidelines focus primarily on technical measures and governance strategies, ranging from interventions at the level of AI research27,47,64,79,85,101, design23,25,27,32,39,56,58, technology development and/or deployment54 to lateral and continuous approaches33,55,63. Technical solutions include in-built data quality evaluations25 or security23 and privacy by design23,27,39, though notable exceptions also advocate for establishing industry standards30,64,102. Proposed governance strategies include active cooperation across disciplines and stakeholders33,47,53,62, compliance with existing or new legislation27,31,35,81,95,99, and the need to establish oversight processes and practices, notably

*[página 10 do PDF](https://arxiv.org/pdf/1906.11668#page=10)*

$\mathrm { t e s t s ^ { 3 6 , 3 8 , 4 7 , 7 4 , 7 9 } , }$  monitoring^{36,58}, audits and assessments by internal units, customers, users, independent third parties, or governmental entities40,48,51,58,81,94,95,98, often geared towards standards for AI implementation and outcome assessment. Most sources explicitly mention potential ‘dual-use’ 8,32,33,38,60,79 or imply that damages may be unavoidable, in which case risks should be assessed40,48,51, reduced40,69,72–74, and mitigated34,35,38,53,63,68, and the attribution of liability should be clearly defined31,37,38,44,82.

## Responsibility and accountability

Despite widespread references to ‘responsible AI’43,51,78,83, responsibility and accountability are rarely defined. Nonetheless, specific recommendations include acting with ‘integrity’47,52,60 and clarifying the attribution of responsibility and legal liability23,58,78,103, if possible upfront^{36}, in contracts^{52}\$ o r , a l t e r n a t i v e l y , b y c e n t e r i n g o n r e m e d y ^ { 2 6 } . I n c o n t r a s t ,\$ other sources suggest focusing on the underlying reasons and processes that may lead to potential harm74,83. Yet others underline the responsibility of whistleblowing in case of potential harm^{36,5,60},\$ a n d a i m a t p r o m o t i n g d i v e r s i t y ^ { 4 9 , 9 2 } o r i n t r o d u c i n g e t h i c s i n t o S T E M\$ education59. Very different actors are named as being responsible and accountable for AI’s actions and decisions: AI developers58,60,73,96, designers36,44, ‘institutions’ 40,42 or ‘industry’69. Further disagreement emerged on whether AI should be held accountable in a human-like manner70 or whether humans should always be the only actors who are ultimately responsible for technological artifacts31,32,35,37,52,92.

## Privacy

Ethical AI sees privacy both as a value to uphold44,64,75,99 and as a right to be protected27,28,37,38,53. While often undefined, privacy is often presented in relation to data protection^{23,27,36,53,58,66,71,79,83,98}\$ a n d d a t a s e c u r i t y ^ { 2 7 , 3 , 6 4 , 6 6 , 8 8 , 9 8 . A f e w s o u r c e s l i n k p r i v a c y t o\$ freedom38,53 or trust74,92. Suggested modes of achievement fall into three categories: technical solutions^{64,80}\$ s u c h a s d i f f e r e n t i a l p r i v a c y ^ { 7 4 , 8 9 } , p r i v a c y b y d e s i g n ^ { 2 5 , 2 8 , 7 9 , 9 8 } ,\$ data minimization^{36,58},\$ a n d a c c e s s c o n t r o l ^ { 3 6 , 5 8 } , c a l l s f o r m o r e r e s e a r c h ^ { 4 7 , 6 4 , 7 4 , 9 8 }\$ and awarenesss^{64,74}, and regulatory approaches25,52,71, with sources referring to legal compliance more broadly  $^ { 2 7 , 3 2 , 3 6 , 5 8 , 6 0 , 8 1 } ,$  or suggesting certificates^{104}\$ o r t h e c r e a t i o n o r a d a p t a t i o n o f l a w s a n d\$ regulations to accommodate the specificities of AI64,74,88,105.

*[página 11 do PDF](https://arxiv.org/pdf/1906.11668#page=11)*

## Beneficence

While promoting good (beneficence in ethical terms) is often mentioned, it is rarely defined, though notable exceptions mention the augmentation of human senses86, the promotion of human well-being and flourishing34,90, peace and happiness60, the creation of socioeconomic opportunities36, and economic prosperity37,53. Similar uncertainty concerns the actors that should benefit from AI: private sector issuers tend to highlight the benefit of AI for  $\mathrm { \ c u s t o m e r s ^ { 2 3 , 4 8 } , \ t h o u g h \ m a n y \ s o u r c e s \ r e q u i r e \ A I \ t o \ b e \ s h a r e d ^ { 4 9 , 5 2 , 7 6 } \ a n d \ \mathrm { ~ t o ~ b e n e f i t ~ } }$  ‘everyone’ 36,59,65,84, ‘humanity’ 27,37,44,60,100,102, both of the above48,66, ‘society’34,87, ‘as many people as possible’37,53,99,  $^ { : 3 . 9 9 } ,$  all sentient creatures’83, the  $^ { \cdot 3 7 , 7 2 }$  and the environment^{38,90}. Strategies for the promotion of good include aligning AI with human values^{34,44},\$ a d v a n c i n g\$ ‘scientific understanding of the world’ 100, minimizing power concentration102 or, conversely, using power ‘for the benefit of human rights’ 82; working more closely with ‘affected’ people65, minimizing conflicts of interests102; proving beneficence through customer demand48 and feedback58, and developing new metrics and measurements for human well-being44,90.

## Freedom and autonomy

Whereas some sources specifically refer to the freedom of expression28,73,82,105 or informational self-determination28,90 and ‘privacy-protecting user controls’58, others generally  $\mathrm { \ p r o m o t e \ \ f r e e d o m ^ { 3 1 , 6 9 , 7 2 } , \ e m p o w e r m e n t ^ { 2 8 , 5 2 , 9 9 } \ o r \ \ a u t o n o m y ^ { 3 1 , 3 3 , 6 2 , 7 7 , 8 1 , 9 6 . \ S o m e } }$  Some documents refer to autonomy as a positive freedom, specifically the freedom to flourish36, to self-determination through democratic means38, the right to establish and develop relationships with other human beings38,92, the freedom to withdraw consent67, or the freedom to use a preferred platform or technology73,80. Other documents focus on negative freedom, for example freedom from technological experimentation82, manipulation33 or surveillance38. Freedom and autonomy are believed to be promoted through transparency and predictable AI38, by not ‘reducing options for and knowledge of citizens’38, by actively increasing people’s knowledge about  $\mathrm { A I ^ { 3 } , 5 2 , 6 2 } ,$  giving notice and consent^{79}\$ o r , c o n v e r s e l y ,\$ by actively refraining from collecting and spreading data in absence of informed consent30,38,44,55,74.

*[página 12 do PDF](https://arxiv.org/pdf/1906.11668#page=12)*

## Trust

References to trust include calls for trustworthy AI research and technology50,97,99, trustworthy  $\mathrm { ~ A I ~ }$  developers  $\mathrm { \ a n d }$  organisations^{51,60,66},\$ t r u s t w o r t h y  $^{\cdot}\mathrm{design}\,$  p r i n c i p l e s ’ 9 1 } , \, o r\$ underline the importance of customers’ trust23,52,58,66,74,80. Calls for trust are proposed because a culture of trust among scientists and engineers is believed to support the achievement of other organisational goals99, or because overall trust in the recommendations, judgments and uses of AI is indispensable for AI to ‘fulfill its world changing potential’ 24. This last point is contradicted by one guideline explicitly warning against excessive trust in AI81. Suggestions for building or sustaining trust include education^{33},\$ r e l i a b i l i t y ^ { 5 0 , 5 1 } , a c c o u n t a b i l i t y ^ { 5 6 } , p r o c e s s e s t o m o n i t o r a n d e v a l u a t e t h e i n t e g r i t y\$ of AI systems over time51 and tools and techniques ensuring compliance with norms and standards43,63. Whereas some guidelines require AI to be transparent37,43,57,58, understandable^{36,37},\$ o r e x p l a i n a b l e ^ { 5 2 }\$ in order to build trust, another one explicitly suggests that, instead of demanding understandability, it should be ensured that AI fulfills public expectations50. Other reported facilitators of trust include ‘a Certificate of Fairness’104, multi-stakeholder dialogue64, awareness about the value of using personal data74, and avoiding harm30,56.

## Sustainability

To the extent that is referenced, sustainability calls for development and deployment of AI to consider protecting the environment33,38,46, improving the planet’s ecosystem and biodiversity37, contributing to fairer and more equal societies65 and promoting peace66. Ideally, AI creates  $\mathrm { \ s u s t a i n a b l e \ s y s t e m s ^ { 4 4 , 7 6 , 9 0 } }$  that process data sustainably^{43} and whose insights remain valid over time48. To achieve this aim, AI should be designed, deployed and managed with care38 to increase its energy efficiency and minimize its ecological footprint31. To make future developments sustainable, corporations are asked to create policies ensuring accountability in the domain of potential job losses37 and to use challenges as an opportunity for innovation38.

## Dignity

While dignity remains undefined in existing guidelines, safe the specification that it is a prerogative of humans but not robots92, there is frequent reference to what it entails: dignity is intertwined with human rights101 or otherwise means avoiding harm31, forced

*[página 13 do PDF](https://arxiv.org/pdf/1906.11668#page=13)*

acceptance31, automated classification38, and unknown human-AI interaction38. It is argued that AI should not diminish  $^ { 3 3 }$  or destroy^{80}\$ b u t r e s p e c t ^ { 8 2 } , p r e s e r v e ^ { 6 9 }\$ or even increase human dignity36,37. Dignity is believed to be preserved if it is respected by AI developers in the first  $\mathrm { \ p l a c e ^ { 9 6 } }$  and promoted through new legislation^{38},through governance initiatives^{36},or through government-issued technical and methodological guidelines82.

## Solidarity

Solidarity is mostly referenced in relation to the implications of AI for the labor market104. Sources call for a strong social safety  $\mathrm { n e t } ^ { 3 7 , 8 4 } .$  They underline the need for redistributing the benefits of AI in order not to threaten social cohesion49 and respecting potentially vulnerable persons and groups33. Lastly, there is a warning of data collection and practices focused on individuals which may undermine solidarity in favour of ‘radical individualism’38.

## Discussion

We found a rapid increase in the number and variety of guidance documents for ethical AI, demonstrating the increasing active involvement of the international community. Organisations publishing AI guidelines come from a wide range of sectors. In particular the nearly equivalent proportion of documents issued by the public sector (i.e. governmental and inter-governmental organisations) and the private sector (companies and private sector alliances) indicate that the ethical challenges of AI concern both public entities and private enterprises. However, there is significant divergence in the solutions proposed to meet the ethical challenges of AI. Further, the relative underrepresentation of geographic areas such as Africa, South and Central America and Central Asia indicates that the international debate over ethical AI may not be happening globally in equal measures. MEDC countries are shaping this debate more than others, which raises concerns about neglecting local knowledge, cultural pluralism and global fairness.

The proliferation of soft-law efforts can be interpreted as a governance response to advanced research into AI, whose research output and market size have drastically increased106 in recent years. Our analysis shows the emergence of an apparent cross-stakeholder convergence on promoting the ethical principles of transparency, justice, non-maleficence, responsibility, and privacy. Nonetheless, our thematic analysis reveals substantive divergences in relation to four major factors: (i) how ethical principles are interpreted, (ii)

*[página 14 do PDF](https://arxiv.org/pdf/1906.11668#page=14)*

why they are deemed important, (iii) what issue, domain or actors they pertain to, and (iv) how they should be implemented. Furthermore, unclarity remains as to which ethical principles should be prioritized, how conflicts between ethical principles should be resolved, who should enforce ethical oversight on AI and how researchers and institutions can comply with the resulting guidelines. These findings suggest the existence of a gap at the crosssection of principles formulation and their implementation into practice which can hardly be solved through technical expertise or top-down approaches.

Although no single ethical principle is explicitly endorsed by all existing guidelines, transparency, justice and fairness, non-maleficence, responsibility and privacy are each referenced in more than half of all guidelines. This focus could be indicating a developing convergence on ethical AI around these principles in the global policy landscape. In particular, the prevalence of calls for transparency, justice and fairness points to an emerging moral priority to require transparent processes throughout the entire AI continuum (from transparency in the development and design of algorithms to transparent practices for AI use), and to caution the global community against the risk that AI might increase inequality if justice and fairness considerations are not adequately addressed. Both these themes appear to be intertwined with the theme of responsibility, as the promotion of both transparency and justice seems to postulate increased responsibility and accountability on the side of AI makers and deployers.

It has been argued that transparency is not an ethical principle per se, but rather “a proethical condition for enabling or impairing other ethical practices or principles”107. The proethical nature of transparency might partly explain its higher prevalence compared to other ethical principles. It is notable that current guidelines place significant value in the promotion of responsibility and accountability, yet few of them emphasize the duty of all stakeholders involved in the development and deployment of AI to act with integrity. This mismatch is probably associated with the observation that existing guidelines fail to establish a full correspondence between principles and actionable requirements, with several principles remaining uncharacterized or disconnected from the requirements necessary for their realization.

*[página 15 do PDF](https://arxiv.org/pdf/1906.11668#page=15)*

As codes related to non-maleficence outnumber those related to beneficence, it appears that, for the current AI community, the moral obligation to preventing harm takes precedence over the promotion of good. This fact can be partly interpreted as an instance of the socalled negativity bias, i.e. a general cognitive bias to give greater weight to negative entities108,109. This negative characterization of ethical values is further emphasized by the fact that existing guidelines focus primarily on how to preserve privacy, dignity, autonomy and individual freedom  $i n \ s p i t e \ o f$  advances in AI, while largely neglecting whether these principles could be promoted through responsible innovation in AI110.

The issue of trust in AI, while being addressed by less than one third of all sources, tackles a critical ethical dilemma in AI governance: determining whether it is morally desirable to foster public trust in AI. While several sources, especially those produced within the private sector, highlight the importance of fostering trust in AI through educational and awarenessraising activities, a smaller number of sources contend that trust in AI may actually diminish scrutiny and undermine some societal obligations of AI producers111. This possibility would challenge the dominant view in AI ethics that building public trust in AI is a fundamental requirement for ethical governance112.

The relative thematic underrepresentation of sustainability and solidarity suggests that these topics might be currently flying under the radar of the mainstream ethical discourse on AI. The underrepresentation of sustainability-related principles is particularly problematic in light of the fact that the deployment of AI requires massive computational resources which, in turn, require high energy consumption. The environmental impact of AI, however, does not only involve the negative effects of high-footprint digital infrastructures, but also the possibility of harnessing AI for the benefit of ecosystems and the entire biosphere. This latter point, highlighted in a report by the World Economic Forum113 though not in the AI guidelines by the same institution,requires wider endorsement to become entrenched in the ethical AI narrative. The ethical principle of solidarity is sparsely referenced, typically in association with the development of inclusive strategies for the prevention of job losses and unfair sharing of burdens. Little attention is devoted to promoting solidarity through the emerging possibility of using AI expertise for solving humanitarian challenges, a mission that is currently being pursued, among others, by intergovernmental organisations such as the United Nations Office for Project Services (UNOPS)114 or the World Health

*[página 16 do PDF](https://arxiv.org/pdf/1906.11668#page=16)*

Organization (WHO) and private companies such as Microsoft115. As the humanitarian cost of anthropogenic climate change is rapidly increasing116, the principles of sustainability and solidarity appear strictly intertwined though poorly represented compared to other principles.

While numerical data indicate an emerging convergence around the promotion of some ethical principles, in-depth thematic analysis paints a more complicated picture, as there are critical differences in how these principles are interpreted as well as what requirements are considered to be necessary for their realization. Results show that different and often conflicting measures are proposed for the practical achievement of ethical AI. For example, the need for ever larger, more diverse datasets to “unbias” AI appears difficult to conciliate with the requirement to give individuals increased control over their data and its use in order to respect their privacy and autonomy. Similar contrasts emerge between the requirement of avoiding harm at all costs and that of balancing risks and benefits. Furthermore, it should be noted that risk-benefit evaluations will lead to different results depending on whose wellbeing it will be optimized for by which actors. If not resolved, such divergences and tensions may undermine attempts to develop a global agenda for ethical AI.

Despite a general agreement that AI should be ethical, significant divergences emerge within and between guidelines for ethical AI. Furthermore, uncertainty remains regarding how ethical principles and guidelines should be implemented. These challenges have implications for science policy, technology governance and research ethics. At the policy level, they urge increased cooperative efforts among governmental organisations to harmonize and prioritize their AI agendas, an effort that can be mediated and facilitated by inter-governmental organisations. While harmonization is desirable, however, it should not come at the costs of obliterating cultural and moral pluralism over AI. Therefore, a fundamental challenge for developing a global agenda for AI is balancing the need for crossnational harmonization over the respect for cultural diversity and moral pluralism. This challenge will require the development of deliberative mechanisms to adjudicate disagreement concerning the values and implications of AI advances among different stakeholders from different global regions. At the level of technology governance, harmonization is typically implemented in terms of standardizations. Efforts in this direction have been made, among others, by the Institute of Electrical and Electronics Engineers

*[página 17 do PDF](https://arxiv.org/pdf/1906.11668#page=17)*

(IEEE) through the “Ethically Aligned Designed” initiative117. Finally, soft governance mechanisms such as Independent Review Boards (IRBs) will be increasingly required to assess the ethical validity of AI applications in scientific research, especially those in the academic domain. However, AI applications by governments or private corporations will unlikely fall under their oversight, unless significant expansions to the IRBs’ purview are made.

The international community seems to converge on the importance of transparency, nonmaleficence, responsibility, and privacy for the development and deployment of ethical AI. However, enriching the current ethical AI discourse through a better appraisal of critical yet underrepresented ethical principles such as human dignity, solidarity and sustainability is likely to result into a better articulated ethical landscape for artificial intelligence. Furthermore, shifting the focus from principle-formulation to translation into practice must be the next step. A global agenda for ethical AI should balance the need for cross-national and cross-domain harmonization over the respect for cultural diversity and moral pluralism. Overall, our review provides a useful starting point for understanding the inherent diversity of current principles and guidelines for ethical AI and outlines the challenges ahead for the global community.

## Limitations

This study has several limitations. First, guidelines and soft-law documents are an instance of gray literature, hence not indexed in conventional scholarly databases. Therefore, their retrieval is inevitably less replicable and unbiased compared to systematic database search of peer-reviewed literature. Following best practices for gray literature review, this limitation has been mitigated by developing a discovery and eligibility protocol which was pilot-tested prior to data collection. Although search results from search engines are personalized, the risk of personalization influencing discovery has been mitigated through the broadness of both the keyword search and the inclusion of results. A language bias may have skewed our corpus towards English results. Our content analysis presents the typical limitations of qualitative analytic methods. Following best practices for content analysis, this limitation has been mitigated by developing an inductive coding strategy which was conducted independently by two reviewers to minimize subjective bias. Finally, given the rapid pace of publication of AI guidance documents, there is a possibility that new policy

*[página 18 do PDF](https://arxiv.org/pdf/1906.11668#page=18)*

documents were published after our search was completed. To minimize this risk, continuous monitoring of the literature was conducted in parallel with the data analysis and until April 23, 2019.

## Methods

We conducted a scoping review of the gray literature reporting principles and guidelines for ethical AI. A scoping review is a method aimed at synthesizing and mapping the existing literature118, which is considered particularly suitable for complex or heterogeneous areas of research118,119. Given the absence of a unified database for AI-specific ethics guidelines, we developed a protocol for discovery and eligibility, adapted from the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) framework120. The protocol was pilot-tested and calibrated prior to data collection. Following best practices for gray literature retrieval, a multi-stage screening strategy involving both inductive screening via search engine and deductive identification of relevant entities with associated websites and online collections was conducted. To achieve comprehensiveness and systematicity, relevant documents were retrieved by relying on three sequential search strategies (cf. Figure 2): First, a manual search of four link hub webpages (“linkhubs”)121–124 was performed. 68 sources were retrieved, out of which 30 were eligible (27 after removing duplicates). Second, a keyword-based web search of the Google.com search engine was performed in private browsing modus, after log-out from personal accounts and erasure of all web cookies and history. 125,126 Search was performed using the following keywords: [AI principles], [artificial intelligence principles], [AI guidelines], [artificial intelligence guidelines], [ethical AI] and [ethical artificial intelligence]. Every link in the first thirty search results was followed and screened (i) for AI principles, resulting in 10 more sources after removing duplicates, and (ii) for articles mentioning AI principles, leading to the identification of 3 additional non-duplicate sources. The remaining Google results up to the 200th listings for each Google search were followed and screened for AI principles only. Within these additional 1020 link listings we identified 15 non-duplicate documents. After identifying relevant documents through the two processes above, we used citation-chaining to manually screen the full-texts and, if applicable, reference lists of all eligible sources in order to identify other relevant documents. 17 additional sources were identified. We continued to monitor the literature in parallel with the data analysis and until April 23, 2019, to retrieve eligible documents that were released after our search was completed. Twelve

*[página 19 do PDF](https://arxiv.org/pdf/1906.11668#page=19)*

new sources were included within this extended time frame. To ensure theoretical saturation, we exhausted the citation chaining within all identified sources until no additional relevant document could be identified.

Figure 2- PRISMA-based flowchart of retrieval process

<table>
<tr><th>LINKHUBS</th><th>WEB SEARCH</th><th></th><th></th></tr>
<tr><td>Records identified</td><td>Records in web search</td><td></td><td></td></tr>
<tr><td>on Linkhubs</td><td>results 1-30</td><td></td><td></td></tr>
<tr><td>(n = 68)</td><td>(n = 180)</td><td></td><td></td></tr>
<tr><td></td><td> 38 excl.</td><td></td><td> 142 excl.</td></tr>
<tr><td></td><td></td><td></td><td>Records excluded</td></tr>
<tr><td>Records after applying</td><td>Records after applying</td><td></td><td>from web search</td></tr>
<tr><td>inclusion/exclusion</td><td>inclusion/exclusion</td><td>results 1-30</td><td></td></tr>
<tr><td>60 criteria •</td><td>criteria</td><td></td><td>(n = 142) o</td></tr>
<tr><td>(n = 30)</td><td>(n = 38)</td><td></td><td></td></tr>
<tr><td></td><td> 3 dupl.</td><td> 24 dupl.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Referenced records in</td></tr>
<tr><td>Records after</td><td>Records after</td><td></td><td>web search results no.</td></tr>
<tr><td>removing duplicates</td><td>removing duplicates</td><td></td><td>60 1-30</td></tr>
<tr><td>(n =27)</td><td>(n = 14)</td><td></td><td>(n = 28)</td></tr>
<tr><td></td><td></td><td></td><td> 12 dupl.</td></tr>
<tr><td></td><td> 4 dupl.</td><td></td><td></td></tr>
<tr><td></td><td></td><td>Records after</td><td></td></tr>
<tr><td></td><td>Records after removing duplicates</td><td></td><td>removing duplicates</td></tr>
<tr><td></td><td>(n = 37)</td><td></td><td>(n = 16)</td></tr>
<tr><td></td><td></td><td> 13 dupl.</td><td></td></tr>
<tr><td></td><td></td><td>Records after removing duplicates</td><td></td></tr>
<tr><td></td><td></td><td>(n = 40)</td><td></td></tr>
<tr><td>Additional records</td><td></td><td></td><td></td></tr>
<tr><td>identified in web</td><td></td><td></td><td></td></tr>
<tr><td>search results 31-200</td><td></td><td></td><td></td></tr>
<tr><td>(n = 15)</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Records after removing duplicates</td><td></td></tr>
<tr><td>CITATION CHAINING</td><td></td><td>(n = 55)</td><td></td></tr>
<tr><td>Additional records</td><td></td><td></td><td></td></tr>
<tr><td>identified through</td><td></td><td></td><td></td></tr>
<tr><td>citation chaining</td><td></td><td></td><td></td></tr>
<tr><td>(n = 17)</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Records after removing duplicates</td><td></td></tr>
<tr><td></td><td></td><td>(n = 72)</td><td></td></tr>
<tr><td>Additional records</td><td></td><td></td><td></td></tr>
<tr><td>published recently,</td><td></td><td></td><td></td></tr>
<tr><td>identified manually</td><td></td><td></td><td></td></tr>
<tr><td>(n = 12)</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Records after removing duplicates</td><td></td></tr>
<tr><td></td><td></td><td>(n = 84)</td><td></td></tr>
</table>

Flowchart of our retrieval process based on the PRISMA template for systematic reviews127. We relied on three search strategies (linkhubs, web search and citation chaining) and added the most recent records manually, identifying a total of 84 eligible, non-duplicate documents containing ethical principles for AI.

Based on our inclusion/exclusion criteria, policy documents (including principles, guidelines and institutional reports) included in the final synthesis were (i) written in

![imagem 1 da página 19 do PDF (999x1334 px)](imagens/d186da32f5b2ec4d.jpg)

*[página 20 do PDF](https://arxiv.org/pdf/1906.11668#page=20)*

English, German, French, Italian, Greek; (ii) issued by institutional entities from both the public and the public sectors; (iii) referred explicitly in their title/description to AI or ancillary notions, (iv) expressed a normative ethical stance defined as a moral preference for a defined course of action (cf. SI Table S2). Following full-text screening, 84 sources or parts thereof were included in the final synthesis (cf. SI Table S1).

Content analysis of the 84 sources was independently conducted by two researchers in two cycles of manual coding and one cycle of code mapping within the qualitative data analysis software Nvivo for Mac v.11.4. During the first cycle of coding, one researcher exhaustively tagged all relevant text through inductive coding128 attributing a total of 3457 codes, out of which 1180 were subsequently discovered to pertain to ethical principles. Subsequently, two researchers conducted the code mapping process in order to reduce subjective bias. The process of code mapping, a method for qualitative metasynthesis129, consisted of two iterations of themeing128, whereby categories were first attributed to each code, then categorized in turn (cf. SI Table S3). For the theming of ethical principles, we relied deductively on normative ethical literature. Ethical categories were inspected and assessed for consistency by two researchers with primary expertise in ethics. Thirteen ethical categories emerging from code mapping, two of which were merged with others due to independently assessed semantic and thematic proximity. Finally, we extracted significance and frequency by applying focused coding, a second cycle coding methodology used for interpretive analysis128, to the data categorized in ethical categories. Consistency check was performed both by reference to the relevant ethical literature and a process of deliberative mutual adjustment among the general principles and the particular judgments contained in the policy documents, an analytic strategy known as ‘reflective equilibrium’130.

*[página 21 do PDF](https://arxiv.org/pdf/1906.11668#page=21)*

## REFERENCES

1. Harari, Y. N. Reboot for the AI revolution. Nat. News 550, 324 (2017).  
2. Appenzeller, T. The AI revolution in science. Science (2017). doi:10.1126/science.aan7064  
3. Jordan, M. I. & Mitchell, T. M. Machine learning: Trends, perspectives, and prospects. Science 349, 255–260 (2015).  
4. Stead, W. W. Clinical Implications and Challenges of Artificial Intelligence and Deep Learning. JAMA 320, 1107–1108 (2018).  
5. Vayena, E., Blasimme, A. & Cohen, I. G. Machine learning in medicine: Addressing ethical challenges. PLOS Med. 15, e1002689 (2018).  
6. Awad, E. et al. The Moral Machine experiment. Nature 563, 59 (2018).  
7. Science must examine the future of work. Nat. News 550, 301 (2017).  
8. Brundage, M. et al. The Malicious Use of Artificial Intelligence: Forecasting, Prevention, and Mitigation. (Future of Humanity Institute; University of Oxford; Centre for the Study of Existential Risk; University of Cambridge; Center for a New American Security; Electronic Frontier Foundation; OpenAI, 2018).  
9.  ${ }$  Zou, J.  $\&$  Schiebinger, L. AI can be sexist and racist  $\longrightarrow$  it’s time to make it fair. Nature 559, 324 (2018).  
10. Boddington, P. Towards a Code of Ethics for Artificial Intelligence. (Springer International Publishing, 2017).  
11. Bostrom, N. & Yudkowsky, E. The ethics of artificial intelligence. in The Cambridge Handbook of Artificial Intelligence (eds. Frankish, K. & Ramsey, W. M.) 316–334 (Cambridge University Press, 2014). doi:10.1017/CBO9781139046855.020  
12. Etzioni, A. & Etzioni, O. AI Assisted Ethics. Ethics Inf. Technol. 18, 149–156 (2016).

*[página 22 do PDF](https://arxiv.org/pdf/1906.11668#page=22)*

13. Yuste, R. et al. Four ethical priorities for neurotechnologies and AI. Nat. News 551, 159 (2017).  
14. Cath, C., Wachter, S., Mittelstadt, B., Taddeo, M. & Floridi, L. Artificial Intelligence and the ‘Good Society’: the US, EU, and UK approach. Sci. Eng. Ethics 24, 505–528 (2018).  
15. Zeng, Y., Lu, E. & Huangfu, C. Linking Artificial Intelligence Principles. ArXiv181204814 Cs (2018).  
16. Greene, D., Hoffmann, A. L. & Stark, L. Better, Nicer, Clearer, Fairer: A Critical Assessment of the Movement for Ethical Artificial Intelligence and Machine Learning. in (2019).  
17. Crawford, K. & Calo, R. There is a blind spot in AI research. Nat. News 538, 311 (2016).  
18. Altman, M., Wood, A. & Vayena, E. A Harm-Reduction Framework for Algorithmic Fairness. IEEE Secur. Priv. 16, 34–45 (2018).  
19. Bolukbasi, T., Chang, K.-W., Zou, J., Saligrama, V. & Kalai, A. Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings. ArXiv160706520 Cs Stat (2016).  
20. O’Neil, C. Weapons of Math Destruction: How Big Data Increases Inequality and Threatens Democracy. (Crown, 2016).  
21. Veale, M. & Binns, R. Fairer machine learning in the real world: Mitigating discrimination without collecting sensitive data. Big Data Soc. 4, 205395171774353 (2017).  
22. Wagner, B. Ethics as an escape from regulation. From “ethics-washing” to ethicsshopping? in Being profiled: cogitas ergo sum : 10 years of ‘profiling the European

*[página 23 do PDF](https://arxiv.org/pdf/1906.11668#page=23)*

citizen’ (eds. Bayamlioglu, E., Baraliuc, I., Janssens, L. A. W. & Hildebrandt, M.) 84– 89 (Amsterdam University Press, 2018).  
23. Deutsche Telekom. Deutsche Telekom’s guidelines for artificial intelligence. (2018).  
24. IBM. Transparency and Trust in the Cognitive Era. IBM (2017). Available at: https://www.ibm.com/blogs/think/2017/01/ibm-cognitive-principles/. (Accessed: 21st February 2019)  
25. Initial code of conduct for data-driven health and care technology. GOV.UK Available at: https://www.gov.uk/government/publications/code-of-conduct-for-data-drivenhealth-and-care-technology/initial-code-of-conduct-for-data-driven-health-and-caretechnology. (Accessed: 1st November 2018)  
26.  ${ }$  Diakopoulos, N.  $e t \ a l .$  Principles for Accountable Algorithms.  $F 4 T M L \mid P r i n c i p l e s f o r$  Accountable Algorithms and a Social Impact Statement for Algorithms (2016). Available at: http://www.fatml.org/resources/principles-for-accountable-algorithms. (Accessed: 21st February 2019)  
27. Telefónica. Our Artificial Intelligence Principles. (2018).  
28. Commission Nationale de l’Informatique et des Libertés (CNIL), European Data Protection Supervisor (EDPS) & Garante per la protezione dei dati personali. Declaration on Ethics and Data Protection in Artificial Intelligence. (2018).  
29. IBM. Everyday Ethics for Artificial Intelligence. A practical guide for designers & developers. (2018).  
30. Federal Ministry of Transport and Digital Infrastructure, Ethics Commission. BMVI - Ethics Commission’s complete report on automated and connected driving. (2017).  
31. Green Digital Working Group. Position on Robotics and Artificial Intelligence. (2016).

*[página 24 do PDF](https://arxiv.org/pdf/1906.11668#page=24)*

32. EPSRC. Principles of robotics. Engineering and Physical Sciences Research Council UK (EPSRC) (2011). Available at: https://epsrc.ukri.org/research/ourportfolio/themes/engineering/activities/principlesofr obotics/. (Accessed: 21st February 2019)  
33. High-Level Expert Group on Artificial Intelligence. Ethics Guidelines for Trustworthy AI. (2019).  
34. Dubai. AI Principles & Ethics. Smart Dubai (2019). Available at: http://www.smartdubai.ae/initiatives/ai-principles-ethics. (Accessed: 8th April 2019)  
35. Dawson, D. et al. Artificial Intelligence: Australia’s Ethics Framework. (2019).  
36. Internet Society. Artificial Intelligence & Machine Learning: Policy Paper. Internet Society (2017). Available at: https://www.internetsociety.org/resources/doc/2017/artificial-intelligence-andmachine-learning-policy-paper/. (Accessed: 21st February 2019)  
37. UNI Global. 10 Principles for Ethical AI. (2017).  
38. European Group on Ethics in Science and New Technologies. Statement on Artificial Intelligence, Robotics and ‘Autonomous’ Systems. (2018).  
39. Information Commissioner’s Office UK. Big data, artificial intelligence, machine learning and data protection. (2017).  
40. The Public Voice. Universal Guidelines for Artificial Intelligence. The Public Voice (2018). Available at: https://thepublicvoice.org/ai-universal-guidelines/. (Accessed: 21st February 2019)  
41. The Future Society. Science, Law and Society (SLS) Initiative. The Future Society (2018). Available at: https://web.archive.org/web/20180621203843/http://thefuturesociety.org/science-lawsociety-sls-initiative/. (Accessed: 25th February 2019)

*[página 25 do PDF](https://arxiv.org/pdf/1906.11668#page=25)*

42. Association for Computing Machinery (ACM). Statement on Algorithmic Transparency and Accountability. (2017).  
43. Special Interest Group on Artificial Intelligence. Dutch Artificial Intelligence Manifesto. (2018).  
44. Ethically Aligned Design. A Vision for Prioritizing Human Well-being with Autonomous and Intelligent Systems. Ethically Aligned Design. A Vision for Prioritizing Human Well-being with Autonomous and Intelligent Systems V.2. (2017).  
45. Access Now. The Toronto Declaration: Protecting the right to equality and nondiscrimination in machine learning systems. (2018).  
46. Floridi, L. et al. AI4People—An Ethical Framework for a Good AI Society: Opportunities, Risks, Principles, and Recommendations. (AI4People).  
47. SAP. SAP’s guiding principles for artificial intelligence (AI). SAP (2018). Available at: https://www.sap.com/products/leonardo/machine-learning/ai-ethics.html#guidingprinciples. (Accessed: 19th February 2019)  
48. Software & Information Industry Association (SIIA), Public Policy Division. Ethical Principles for Artificial Intelligence and Data Analytics. (2017).  
49. Koski, O. & Husso, K. Work in the age of artificial intelligence. (2018).  
50. Center for Democracy & Technology. Digital Decisions. Center for Democracy & Technology Available at: https://cdt.org/issue/privacy-data/digital-decisions/. (Accessed: 21st February 2019)  
51. MI Garage. Ethics Framework - Responsible AI. MI Garage Available at: https://www.migarage.ai/ethics-framework/. (Accessed: 22nd February 2019)  
52. Institute of Business Ethics. Business Ethics and Artificial Intelligence. (2018).

*[página 26 do PDF](https://arxiv.org/pdf/1906.11668#page=26)*

53. Asilomar AI Principles. Future of Life Institute (2017). Available at: https://futureoflife.org/ai-principles/. (Accessed: 1st November 2018)  
54. PricewaterhouseCoopers. The responsible AI framework. PwC Available at: https://www.pwc.co.uk/services/audit-assurance/risk-assurance/services/technologyrisk/technology-risk-insights/accelerating-innovation-through-responsibleai/responsible-ai-framework.html. (Accessed: 22nd February 2019)  
55. Whittaker, M. et al. AI Now Report 2018. (2018).  
56. Personal Data Protection Commission Singapore. Discussion Paper on AI and Personal Data -- Fostering Responsible Development and Adoption of AI. (2018).  
57. Royal College of Physicians. Artificial Intelligence (AI) in Health. RCP London (2018). Available at: https://www.rcplondon.ac.uk/projects/outputs/artificialintelligence-ai-health.  
58. Microsoft. Responsible bots: 10 guidelines for developers of conversational AI. (2018).  
59. Villani, C. For a meaningful Artificial Intelligence. Towards a French and European strategy. (Mission assigned by the Prime Minister Édouard Philippe, 2018).  
60. The Japanese Society for Artificial Intelligence. The Japanese Society for Artificial Intelligence Ethical Guidelines. (2017).  
61. Demiaux, V. How can humans keep the upper hand? The ethical matters raised by algorithms and artificial intelligence. (2017).  
62. Council of Europe: CEPEJ. European ethical Charter on the use of Artificial Intelligence in judicial systems and their environment. (2019).  
63. American College of Radiology et al. Ethics of AI in Radiology: European and North American Multisociety Statement. (2019).

*[página 27 do PDF](https://arxiv.org/pdf/1906.11668#page=27)*

64. Leaders of the G7. Charlevoix Common Vision for the Future of Artificial Intelligence. (2018).  
65. DeepMind Ethics&Society. DeepMind Ethics & Society Principles. DeepMind (2017). Available at: https://deepmind.com/applied/deepmind-ethics-society/principles/. (Accessed: 21st February 2019)  
66. Sony. Sony Group AI Ethics Guidelines. (2018).  
67. Datatilsynet. Artificial intelligence and privacy. (The Norwegian Data Protection Authority, 2018).  
68. WEF. White Paper: How to Prevent Discriminatory Outcomes in Machine Learnig. (2018).  
69. Information Technology Industry Council (ITI). ITI AI Policy Principles. (2017).  
70. Sage. The Ethics of Code: Developing AI for Business with Five Core Principles. (2017).  
71.  $\mathrm { ~ O P }$  Group. Commitments and principles.  $O P$  Available at: https://www.op.fi/opfinancial-group/corporate-social-responsibility/commitments-and-principles. (Accessed: 21st February 2019)  
72. Tieto. Tieto’s AI ethics guidelines. (2018).  
73. Unity. Introducing Unity’s Guiding Principles for Ethical AI – Unity Blog. Unity Technologies Blog (2018).  
74. National Institution for Transforming India (Niti Aayog). Discussion Paper: National Strategy for Artificial Intelligence. (2018).  
75. House of Lords. AI in the UK: ready, willing and able. 183 (2018).  
76. The Information Accountability Foundation. Unified Ethical Frame for Big Data Analysis IAF Big Data Ethics Initiative, Part A. (2015).

*[página 28 do PDF](https://arxiv.org/pdf/1906.11668#page=28)*

77. Fenech, M., Nika Strukelj & Olly Buston. Ethical, social, and political challenges of Artificial Intelligence in Health. (Future Advocacy, 2019).  
78. Accenture UK. Responsible AI and robotics. An ethical framework. Available at: https://www.accenture.com/gb-en/company-responsible-ai-robotics. (Accessed: 22nd February 2019)  
79. Google. Our Principles. Google AI (2018). Available at: https://ai.google/principles/. (Accessed: 19th February 2019)  
80. Microsoft. Microsoft AI principles. Our approach (2017). Available at: https://www.microsoft.com/en-us/ai/our-approach-to-ai. (Accessed: 1st November 2018)  
81. CERNA Commission de réflexion sur l’Éthique de la Rechercheen sciences et technologies du Numérique d’Allistene. Éthique de la rechercheen robotique. (Allistene, 2014).  
82. Est, R. van & Gerritsen, J. Human rights in the robot age: Challenges arising from the use of robotics, artificial intelligence, and virtual and augmented reality. (The Rathenau Institute, 2017).  
83. Université de Montréal. Montreal Declaration. The Declaration - Montreal Responsible AI (2017). Available at: https://www.montrealdeclarationresponsibleai.com/the-declaration. (Accessed: 21st February 2019)  
84. Government of the Republic of Korea. Mid- to Long-Term Master Plan in Preparation for the Intelligent Information Society. Managing the Fourth Industrial Revolution. (2017).  
85. Crawford, K. et al. The AI Now Report. The Social and Economic Implications of Artificial Intelligence Technologies in the Near-Term. (2016).

*[página 29 do PDF](https://arxiv.org/pdf/1906.11668#page=29)*

86. Advisory Board on Artificial Intelligence and Human Society. Report on Artificial Intelligence and Human Society Unofficial translation. (Ministry of State for Science and Technology Policy, 2017).  
87. Executive Office of the President; National Science and Technology Council; Committee on Technology. Preparing for the future of Artificial Intelligence. (2016).  
88. Intel. Artificial intelligence. The public policy opportunity. (2017).  
89. Royal Society. Machine learning: the power and promise of computers that learn by example. (Royal Society (Great Britain), 2017).  
90. IEEE Global Initiative on Ethics of Autonomous and Intelligent Systems. Ethically Aligned Design: A Vision for Prioritizing Human Well-being with Autonomous and Intelligent Systems, First Edition (EAD1e). (2019).  
91. European Parliament. Report with recommendations to the Commission on Civil Law Rules on Robotics. (2017).  
92. COMEST/UNESCO. Report of COMEST on robotics ethics. UNESDOC Digital Library (2017). Available at: https://unesdoc.unesco.org/ark:/48223/pf0000253952. (Accessed: 21st February 2019)  
93. Campolo, A., Madelyn Sanfilippo, Meredith Whittaker & Kate Crawford. AI Now 2017 Report. (2017).  
94. American Medical Association (AMA). Policy Recommendations on Augmented Intelligence in Health Care H-480.940. (2018). Available at: https://policysearch.amaassn.org/policyfinder/detail/AI?uri=%2FAMADoc%2FHOD.xml-H-480.940.xml. (Accessed: 21st February 2019)  
95. Avila, R., Ana Brandusescu, Juan Ortiz Freuler & Dhanaraj Thakur. Artificial Intelligence: open questions about gender inclusion. (2018).

*[página 30 do PDF](https://arxiv.org/pdf/1906.11668#page=30)*

96. The Conference toward AI Network Society. Draft AI R&D Guidelines for International Discussions. (2017). Available at: http://www.soumu.go.jp/main\_content/000507517.pdf. (Accessed: 21st February 2019)  
97. National Science and Technology Council; Networking and Information Technology Research and Development Subcommittee. The National Artificial Intelligence Research and Development Strategic Plan. (2016).  
98. Hoffmann, D. & Masucci, R. Intel’s AI Privacy Policy White Paper. Protecting individuals’ privacy and data in the artificial intelligence world. (2018).  
99. Partnership on AI. Tenets. The Partnership on AI (2016). Available at: https://www.partnershiponai.org/tenets/. (Accessed: 21st February 2019) 100.Icelandic Institute for Intelligent Machines (IIIM). Ethics Policy. IIIM (2015). Available at: http://www.iiim.is/2015/08/ethics-policy/. (Accessed: 21st February 2019) 101.Latonero, M. Governing Artificial Intelligence. Upholding Human Rights & Dignity. (Data & Society, 2018).  
102. OpenAI. OpenAI Charter. OpenAI (2018). Available at: https://blog.openai.com/openai-charter/. (Accessed: 21st February 2019)  
103. Agenzia per l’Italia Digitale (AGID). L’intelligenzia artificiale al servizio del cittadino. (2018). 104.Women Leading in AI. 10 Principles of responsible AI. (2019).  
105. Privacy International & Article 19. Privacy and Freedom of Expression In the Age of Artificial Intelligence. (2018).  
106. Shoham, Y. et al. The AI Index 2018 Annual Report. (AI Index Steering Committee, Human-Centered AI Initiative, Stanford University, 2018).

*[página 31 do PDF](https://arxiv.org/pdf/1906.11668#page=31)*

107.Turilli, M. & Floridi, L. The ethics of information transparency. Ethics Inf. Technol. 11, 105–112 (2009). 108.Rozin, P. & Royzman, E. B. Negativity Bias, Negativity Dominance, and Contagion: Personal. Soc. Psychol. Rev. (2016). doi:10.1207/S15327957PSPR0504\_2 109.Bentley, P. J., Brundage, M., Häggström, O. & Metzinger, T. Should we fear artificial intelligence?: in-depth analysis. (European Parliamentary Research Service: Scientific Foresight Unit (STOA), 2018). 110.Taddeo, M. & Floridi, L. How AI can be a force for good. Science 361, 751–752 (2018). 111.Bryson, J. AI & Global Governance: No One Should Trust AI - Centre for Policy Research at United Nations University. United Nations University. Centre for Policy Research (2018). Available at: https://cpr.unu.edu/ai-global-governance-no-oneshould-trust-ai.html. (Accessed: 21st March 2019) 112.Winfield, A. F. T. & Marina, J. Ethical governance is essential to building trust in robotics and artificial intelligence systems. Philos. Trans. R. Soc. Math. Phys. Eng. Sci. 376, 20180085 (2018). 113.WEF. Harnessing Artificial Intelligence for the Earth. (WEF, 2018). 114.Lancaster, C. Can artificial intelligence improve humanitarian responses? UNOPS (2018). Available at: https://www.unops.org/news-and-stories/insights/can-artificialintelligence-improve-humanitarian-responses. (Accessed: 22nd March 2019)  
115. Microsoft. AI for Humanitarian Action. Microsoft | AI Available at: https://www.microsoft.com/en-us/ai/ai-for-humanitarian-action. (Accessed: 22nd March 2019)  
116. Scheffran, J., Brzoska, M., Kominek, J., Link, P. M. & Schilling, J. Climate change and violent conflict. Science 336, 869–871 (2012).

*[página 32 do PDF](https://arxiv.org/pdf/1906.11668#page=32)*

117.IEEE. The IEEE Global Initiative on Ethics of Autonomous and Intelligent Systems. IEEE Standards Association Available at: https://standards.ieee.org/industryconnections/ec/autonomous-systems.html. (Accessed: 22nd March 2019)  
118. Arksey, H. & O’Malley, L. Scoping studies: towards a methodological framework. Int.  
J. Soc. Res. Methodol. 8, 19–32 (2005).  
119. Pham, M. T. et al. A scoping review of scoping reviews: advancing the approach and enhancing the consistency. Res. Synth. Methods 5, 371–385 (2014). 120.Liberati, A. et al. The PRISMA Statement for Reporting Systematic Reviews and Meta-Analyses of Studies That Evaluate Health Care Interventions: Explanation and Elaboration. PLOS Med. 6, e1000100 (2009). 121.Boddington, P. Alphabetical List of Resources. Ethics for Artificial Intelligence (2018). Available at: https://www.cs.ox.ac.uk/efai/resources/alphabetical-list-ofresources/. (Accessed: 4th May 2019) 122.Winfield, A. Alan Winfield’s Web Log: A Round Up of Robotics and AI ethics. Alan Winfield’s Web Log (2017).  
123. Future of Life Institute. National and International AI Strategies. Future of Life Institute (2018). Available at: https://futureoflife.org/national-international-aistrategies/. (Accessed: 4th May 2019)  
124. Future of Life Institute. Summaries of AI Policy Resources. Future of Life Institute (2018). Available at: https://futureoflife.org/ai-policy-resources/. (Accessed: 4th May 2019)  
125. Hagstrom, C., Kendall, S. & Cunningham, H. Googling for grey: using Google and Duckduckgo to find grey literature. in Abstracts of the 23rd Cochrane Colloquium 10 (Suppl): LRO 3.6, 40 (Cochrane Database of Systematic Reviews, 2015).

*[página 33 do PDF](https://arxiv.org/pdf/1906.11668#page=33)*

126. Piasecki, J., Waligora, M. & Dranseika, V. Google Search as an Additional Source in Systematic Reviews. Sci. Eng. Ethics (2017). doi:10.1007/s11948-017-0010-4  
127. Moher, D., Liberati, A., Tetzlaff, J., Altman, D. G. & Group, T. P. Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement. PLOS Med. 6, e1000097 (2009).  
128. Saldaña, J. The coding manual for qualitative researchers. (Sage, 2013).  
129. Noblit, G. W. & Hare, R. D. Meta-Ethnography: Synthesizing Qualitative Studies. (SAGE, 1988).  
130. Daniels, N. Justice and Justification: Reflective Equilibrium in Theory and Practice. (Cambridge University Press, 1996).

*[página 34 do PDF](https://arxiv.org/pdf/1906.11668#page=34)*

## Supplementary Information for

## Artificial Intelligence: the global landscape of ethics guidelines

Anna Jobin a , Marcello Ienca a , Effy Vayena a \*

a Health Ethics & Policy Lab, ETH Zurich, 8092 Zurich, Switzerland

\* Corresponding author: [e-mail omitido]

© The authors 2019

This PDF file includes:

Tables S1 to S3

*[página 35 do PDF](https://arxiv.org/pdf/1906.11668#page=35)*

## Table S1. Ethics guidelines for AI by date of publishing (incl. details)

<table>
<tr><th>Name of Docu-</th><th>Name of guide-</th><th>Issuer</th><th>Country</th><th>Type of issuer</th><th>Date of</th><th>Target audience</th><th>Retrieval</th></tr>
<tr><td>ment/Website</td><td>lines/principles</td><td></td><td>of issuer</td><td></td><td>publish-</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>ing</td><td></td><td></td></tr>
<tr><td>Principles of robotics</td><td>Principles for de-</td><td>Engineering and Phys-</td><td>UK</td><td>Science founda-</td><td>1-Apr-</td><td>multiple (public,</td><td>Linkhubs</td></tr>
<tr><td></td><td>signers, builders</td><td>ical Sciences Research</td><td></td><td>tion</td><td>2011</td><td>developers)</td><td></td></tr>
<tr><td></td><td>and users of robots</td><td>Council UK (EPSRC)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ethique de la re-</td><td>Préconisations</td><td>CERNA (Allistene)</td><td>France</td><td>Research alliance</td><td>xx-Nov-</td><td>researchers</td><td>Citation</td></tr>
<tr><td>cherche en robotique</td><td></td><td></td><td></td><td></td><td>2014</td><td></td><td>chaining</td></tr>
<tr><td>Unified Ethical Frame</td><td>Values for an Ethi-</td><td>The Information Ac-</td><td>$\mathrm { U K }$</td><td>NPO/Charity</td><td>xx-Mar-</td><td>unspecified</td><td>Citation</td></tr>
<tr><td>for Big Data Analysis.</td><td>cal Frame</td><td>countability Founda-</td><td></td><td></td><td>2015</td><td></td><td>chaining</td></tr>
<tr><td>IAF Big Data Ethics</td><td></td><td>tion</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Initiative, Part A</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ethics Policy</td><td>IIIM's Ethics Policy</td><td>Icelandic Institute for</td><td>Iceland</td><td>Academic and</td><td>31-Aug-</td><td>self</td><td>Linkhubs</td></tr>
<tr><td></td><td></td><td>Intelligent Machines</td><td></td><td>research institu-</td><td>2015</td><td></td><td></td></tr>
<tr><td></td><td></td><td>(IIIM)</td><td></td><td>tion</td><td></td><td></td><td></td></tr>
<tr><td>The AI Now Report.</td><td>Key recommenda-</td><td>AI Now Institute</td><td>USA</td><td>Academic and</td><td>22-Sep-</td><td>unspecified</td><td>Citation</td></tr>
<tr><td>The Social and Eco-</td><td>tions</td><td></td><td></td><td>research institu-</td><td>2016</td><td></td><td>chaining</td></tr>
<tr><td>nomic Implications of</td><td></td><td></td><td></td><td>tion</td><td></td><td></td><td></td></tr>
<tr><td>Artificial Intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Technologies in the</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Near-Term</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Tenets</td><td>Tenets</td><td>Partnership on AI</td><td>n.a.</td><td>Private sector al-</td><td>29-Sep-</td><td>self</td><td>Web search</td></tr>
<tr><td></td><td></td><td></td><td></td><td>liance</td><td>2016</td><td></td><td>results 1-30</td></tr>
<tr><td>Preparing for the fu-</td><td>Recommendations</td><td>Executive Office of</td><td>USA</td><td>Governmental</td><td>xx-Oct-</td><td>multiple (stake-</td><td>Linkhubs</td></tr>
<tr><td>ture of Artificial Intel-</td><td>in this Report</td><td>the President; National</td><td></td><td>agencies/organi-</td><td>2016</td><td>holders engaged</td><td></td></tr>
<tr><td>ligence</td><td></td><td>Science and Technol-</td><td></td><td>zations</td><td></td><td>at variouspoints</td><td></td></tr>
<tr><td></td><td></td><td>ogy Council; Commit-</td><td></td><td></td><td></td><td>in the produc-</td><td></td></tr>
<tr><td></td><td></td><td>tee on Technology</td><td></td><td></td><td></td><td>tion, use, govern-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ance, and assess-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ment of AI sys-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>tems)</td><td></td></tr>
<tr><td>The National Artificial</td><td>R&amp;D Strategy</td><td>National Science and</td><td>USA</td><td>Governmental</td><td>xx-Oct-</td><td>self</td><td>Linkhubs</td></tr>
<tr><td>Intelligence Research</td><td></td><td>Technology Council;</td><td></td><td>agencies/organi-</td><td>2016</td><td></td><td></td></tr>
<tr><td>and Development</td><td></td><td>Networking and Infor-</td><td></td><td>zations</td><td></td><td></td><td></td></tr>
<tr><td>Strategic Plan</td><td></td><td>mation Technology</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Research and Devel-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>opment Subcommittee</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Position on Robotics</td><td>3. Principles // 6.</td><td>The Greens (Green</td><td>EU</td><td>Political Party</td><td>22-Nov-</td><td>multiple (EU</td><td>Web search</td></tr>
<tr><td>and Artificial Intelli-</td><td>Recommendations</td><td>Working Group Ro-</td><td></td><td></td><td>2016</td><td>parliament, pu-</td><td>results 31-</td></tr>
<tr><td>gence</td><td>Green position on</td><td>bots)</td><td></td><td></td><td></td><td>blic, self)</td><td>200</td></tr>
<tr><td></td><td>Robotics and Artifi-</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>cial Intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Principles for Ac-</td><td>Principles for Ac-</td><td>Fairness, Accountabil-</td><td>n.a.</td><td>n.a.</td><td>24-Nov-</td><td>multiple (devel-</td><td>Linkhubs</td></tr>
<tr><td>countable Algorithms</td><td>countable Algo-</td><td>ity, and Transparency</td><td></td><td></td><td>2016</td><td>opers and prod-</td><td></td></tr>
<tr><td>and a Social Impact</td><td>rithms</td><td>in Machine Learning</td><td></td><td></td><td></td><td>uct managers)</td><td></td></tr>
<tr><td>Statement for Algo-</td><td></td><td>(FATML)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>rithms</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Statement on Algo-</td><td>Principles for Algo-</td><td>Association for Com-</td><td>USA</td><td>Prof. Associa-</td><td>12-Jan-</td><td>multiple (devel-</td><td>Linkhubs</td></tr>
<tr><td>rithmic Transparency</td><td>rithmic Transpar-</td><td>puting Machinery</td><td></td><td>tion/Society</td><td>2017</td><td>opers, deployers)</td><td></td></tr>
<tr><td>and Accountability</td><td>ency and Accounta-</td><td>(ACM)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>bility</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Report with recom-</td><td>Motion for a Euro-</td><td>European Parliament</td><td>EU</td><td>IGO/supra-na-</td><td>27-Jan-</td><td>public sector</td><td>Linkhubs</td></tr>
<tr><td>mendations to the</td><td>pean Parliament</td><td></td><td></td><td>tional</td><td>2017</td><td>(lawmakers)</td><td></td></tr>
<tr><td>Commission on Civil</td><td>Resolution</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Law Rules on Robot-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ics</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Principles</td><td>AI Principles</td><td>Future of Life Institute</td><td>USA</td><td>Miscellaneous</td><td>30-Jan-</td><td>unspecified</td><td>Linkhubs</td></tr>
<tr><td></td><td></td><td></td><td></td><td>(mixed</td><td>2017</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>crowdsourced,</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>NPO)</td><td></td><td></td><td></td></tr>
<tr><td>The Japanese Society</td><td>The Japanese Soci-</td><td>Japanese Society for</td><td>Japan</td><td>Prof. Associa-</td><td>28-Feb-</td><td>self (incl AI)</td><td>Linkhubs</td></tr>
<tr><td>for Artificial Intelli-</td><td>ety for Artificial In-</td><td>Artificial Intelligence</td><td></td><td>tion/Society</td><td>2017</td><td></td><td></td></tr>
<tr><td>gence Ethical Guide-</td><td>telligence Ethical</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>lines</td><td>Guidelines</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Report on Artificial</td><td>4.1 Ethical issues</td><td>Advisory Board on</td><td>Japan</td><td>Governmental</td><td>24-Mar-</td><td>multiple (re-</td><td>Web search</td></tr>
<tr><td>Intelligence and Hu-</td><td></td><td>Artificial Intelligence</td><td></td><td>agencies/organi-</td><td>2017</td><td>searchers, gov-</td><td>results 31-</td></tr>
<tr><td>man Society (Unoffi-</td><td></td><td>and Human Society</td><td></td><td>zations</td><td></td><td>ernment, busi-</td><td>200</td></tr>
<tr><td>cial translation)</td><td></td><td>(initiative of the Min-</td><td></td><td></td><td></td><td>nesses, public,</td><td></td></tr>
<tr><td></td><td></td><td>ister of State for Sci-</td><td></td><td></td><td></td><td>educators)</td><td></td></tr>
<tr><td></td><td></td><td>ence and Technology</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Policy)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Artificial Intelligence</td><td>Guiding principles</td><td>Internet Society</td><td>interna-</td><td>NPO/charity</td><td>18-Apr-</td><td>multiple (policy-</td><td>Web search</td></tr>
<tr><td>and Machine Learn-</td><td>and recommenda-</td><td></td><td>tional</td><td></td><td>2017</td><td>makers, other</td><td>results 31-</td></tr>
<tr><td>ing: Policy Paper</td><td>tions</td><td></td><td></td><td></td><td></td><td>stakeholders in</td><td>200</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>the wider Inter-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>net ecosystem)</td><td></td></tr>
<tr><td>Machine learning: the</td><td>Chapter six $\mathrm { - A }$</td><td>The Royal Society</td><td>UK</td><td>Prof. Associa-</td><td>xx-Apr-</td><td>unspecified</td><td>Citation</td></tr>
<tr><td>power and promise of</td><td>new wave of ma-</td><td></td><td></td><td>tion/Society</td><td>2017</td><td></td><td>chaining</td></tr>
<tr><td>computers that learn</td><td>chine learning re-</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>by example</td><td>search</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>The Ethics of Code:</td><td>The Ethics of Code:</td><td>Sage</td><td>UK</td><td>Company</td><td>27-Jun-</td><td>self</td><td>Citation</td></tr>
<tr><td>Developing AI for</td><td>Developing AI for</td><td></td><td></td><td></td><td>2017</td><td></td><td>chaining</td></tr>
<tr><td>Business with Five</td><td>Business with Five</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Core Principles</td><td>Core Principles</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Automated and Con-</td><td>Ethical rules for au-</td><td>Federal Ministry of</td><td>Germany</td><td>Governmental</td><td>xx-Jun-</td><td>multiple (auto-</td><td>Linkhubs</td></tr>
<tr><td>nected Driving: Re-</td><td>tomated and con-</td><td>Transport and Digital</td><td></td><td>agencies/organi-</td><td>2017</td><td>mated &amp; con-</td><td></td></tr>
<tr><td>port</td><td>nected vehicular</td><td>Infrastructure, Ethics</td><td></td><td>zations</td><td></td><td>nected vehicular</td><td></td></tr>
<tr><td></td><td>traffic</td><td>Commission</td><td></td><td></td><td></td><td>traffic)</td><td></td></tr>
</table>

*[página 36 do PDF](https://arxiv.org/pdf/1906.11668#page=36)*

<table>
<tr><th>Mid- to Long-Term</th><th>Tasks (8-12)</th><th>Government of the</th><th>South</th><th>Governmental</th><th>20-Jul-</th><th>self (gov)</th><th>Linkhubs</th></tr>
<tr><td>Master Plan in Prepa-</td><td></td><td>Republic of Korea</td><td>Korea</td><td>agencies/organi-</td><td>2017</td><td></td><td></td></tr>
<tr><td>ration for the Intelli-</td><td></td><td></td><td></td><td>zations</td><td></td><td></td><td></td></tr>
<tr><td>gent Information Soci-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ety</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Draft AI R&amp;D Guide-</td><td>AI R&amp;D Principles</td><td>Institute for Infor-</td><td>Japan</td><td>Governmental</td><td>28-Jul-</td><td>multiple (sys-</td><td>Linkhubs</td></tr>
<tr><td>lines for International</td><td></td><td>mation and Communi-</td><td></td><td>agencies/organi-</td><td>2017</td><td>tems and devel-</td><td></td></tr>
<tr><td>Discussions</td><td></td><td>cations Policy (IICP),</td><td></td><td>zations</td><td></td><td>opers)</td><td></td></tr>
<tr><td></td><td></td><td>The Conference to-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>ward AI Network So-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>ciety</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Big data, artificial in-</td><td>Key recommenda-</td><td>Information Commis-</td><td>UK</td><td>Gov</td><td>4-Sep-</td><td>organisations</td><td>Web search</td></tr>
<tr><td>telligence, machine</td><td>tions</td><td>sioner's Office</td><td></td><td></td><td>2017</td><td></td><td>results 1-30</td></tr>
<tr><td>learning and data pro-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>tection</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Report of COMEST</td><td>Relevant ethical</td><td>COMEST/UNESCO</td><td>interna-</td><td>IGO/supra-na-</td><td>14-Sep-</td><td>unspecified</td><td>Citation</td></tr>
<tr><td>on Robotics Ethics</td><td>principles and val-</td><td></td><td>tional</td><td>tional</td><td>2017</td><td></td><td>chaining</td></tr>
<tr><td>(only section "Recom-</td><td>ues</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>mendations" taken</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>into account)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ethical Principles for</td><td>Ethical Principles</td><td>Software &amp; Infor-</td><td>interna-</td><td>Private sector al-</td><td>15-Sep-</td><td>private sector</td><td></td></tr>
<tr><td>Artificial Intelligence</td><td>for Artificial Intelli-</td><td>mation Industry Asso-</td><td>tional</td><td>liance</td><td>2017</td><td>(industry organi-</td><td></td></tr>
<tr><td>and Data Analytics</td><td>gence and Data An-</td><td>ciation (SIIA), Public</td><td></td><td></td><td></td><td>zations)</td><td></td></tr>
<tr><td></td><td>alytics</td><td>Policy Division</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI - Our approach</td><td>AI - Our approach</td><td>Microsoft</td><td>USA</td><td>Company</td><td>7-Oct-</td><td>self</td><td>Web search</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>2017</td><td></td><td>results 1-30</td></tr>
<tr><td>DeepMind Ethics &amp;</td><td>Our Five Core Prin-</td><td>DeepMind Ethics &amp;</td><td>$\mathrm { U K }$</td><td>Company</td><td>10-Oct-</td><td>self</td><td>Citation</td></tr>
<tr><td>Society Principles</td><td>ciples</td><td>Society</td><td></td><td></td><td>2017</td><td></td><td>chaining</td></tr>
<tr><td>Human Rights in the</td><td>Recommendations</td><td>The Rathenau Institute</td><td>Nether-</td><td>Academic and</td><td>11-Oct-</td><td>public sector</td><td>Citation</td></tr>
<tr><td>Robot Age Report</td><td></td><td></td><td>lands</td><td>research institu-</td><td>2017</td><td>(Council of Eu-</td><td>chaining</td></tr>
<tr><td></td><td></td><td></td><td></td><td>tion (Gov)</td><td></td><td>rope)</td><td></td></tr>
<tr><td>Artificial Intelligence.</td><td>Summary of Rec-</td><td>Intel Corporation</td><td>USA</td><td>Company</td><td>18-Oct-</td><td>public sector</td><td>Citation</td></tr>
<tr><td>The Public Policy Op-</td><td>ommendations</td><td></td><td></td><td></td><td>2017</td><td>(policy makers)</td><td>chaining</td></tr>
<tr><td>portunity</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ITI AI Policy Princi-</td><td>ITI AI Policy Prin-</td><td>Information Technol-</td><td>interna-</td><td>Private sector al-</td><td>24-Oct-</td><td>self (members)</td><td>Citation</td></tr>
<tr><td>ples</td><td>ciples</td><td>ogy Industry Council</td><td>tional</td><td>liance</td><td>2017</td><td></td><td>chaining</td></tr>
<tr><td></td><td></td><td>(ITI)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Now 2017 Report</td><td>Recommendations,</td><td>AI Now Institute</td><td>USA</td><td>Academic and</td><td>xx-Oct-</td><td>multiple (core</td><td>Citation</td></tr>
<tr><td></td><td>Executive Summary</td><td></td><td></td><td>research institu-</td><td>2017</td><td>public agencies,</td><td>chaining</td></tr>
<tr><td></td><td></td><td></td><td></td><td>tion</td><td></td><td>companies, in-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>dustry, universi-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ties, conferences,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>other stakehold-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ers)</td><td></td></tr>
<tr><td>Montréal Declaration:</td><td>Montréal Declara-</td><td>Université de Mont-</td><td>Canada</td><td>Academic and</td><td>3-Nov-</td><td>multiple (public,</td><td>Linkhubs</td></tr>
<tr><td>Responsible AI</td><td>tion: Responsible</td><td>réal</td><td></td><td>research institu-</td><td>2017</td><td>developers, pol-</td><td></td></tr>
<tr><td></td><td>AI</td><td></td><td></td><td>tion</td><td></td><td>icy makers)</td><td></td></tr>
<tr><td>Ethically Aligned De-</td><td>Ethically Aligned</td><td>Institute of Electrical</td><td>interna-</td><td>Prof. Associa-</td><td>12-Dec-</td><td>unspecified</td><td>Linkhubs</td></tr>
<tr><td>sign. A Vision for Pri-</td><td>Design. A Vision</td><td>and Electronics Engi-</td><td>tional</td><td>tion/Society</td><td>2017</td><td></td><td></td></tr>
<tr><td>oritizing Human Well-</td><td>for Prioritizing Hu-</td><td>neers (IEEE), The</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>being with Autono-</td><td>man Well-being</td><td>IEEE Global Initiative</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>mous and Intelligent</td><td>with Autonomous</td><td>on Ethics of Autono-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Systems, version 2</td><td>and Intelligent Sys-</td><td>mous and Intelligent</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>tems, version 2</td><td>Systems</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>How can humans keep</td><td>From principles to</td><td>French Data Protec-</td><td>France</td><td>Governmental</td><td>15-Dec-</td><td>unspecified</td><td>Linkhubs</td></tr>
<tr><td>the upper hand? Re-</td><td>policy recommen-</td><td>tion Authority (CNIL)</td><td></td><td>agencies/organi-</td><td>2017</td><td></td><td></td></tr>
<tr><td>port on the ethical</td><td>dations</td><td></td><td></td><td>zations</td><td></td><td></td><td></td></tr>
<tr><td>matters raised by AI</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>algorithms (only sec-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>tion "From principles</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>to policy recommen-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>dations")</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Top 10 Principles for</td><td>Top 10 Principles</td><td>UNI Global Union</td><td>interna-</td><td>Federation/Union</td><td>17-Dec-</td><td>multiple (unions,</td><td>Linkhubs</td></tr>
<tr><td>Ethical Artificial Intel-</td><td>for Ethical Artifi-</td><td></td><td>tional</td><td></td><td>2017</td><td>workers)</td><td></td></tr>
<tr><td>ligence</td><td>cial Intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Business Ethics and</td><td>Fundamental Val-</td><td>Institute of Business</td><td>$\mathrm { U K }$</td><td>Private sector al-</td><td>11-Jan-</td><td>private sector</td><td>Web search</td></tr>
<tr><td>Artificial Intelligence</td><td>ues and Principles</td><td>Ethics</td><td></td><td>liance</td><td>2018</td><td>(users of AI in</td><td>results 31-</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>business)</td><td>200</td></tr>
<tr><td>IBM’s Principles for</td><td>IBM’s Principles</td><td>IBM</td><td>USA</td><td>Company</td><td>17-Jan-</td><td>self</td><td>Web search</td></tr>
<tr><td>Trust and Transpar-</td><td>for Trust and Trans-</td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>ency</td><td>parency</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Artificial intelligence</td><td>Recommendations</td><td>The Norwegian Data</td><td>Norway</td><td>Governmental</td><td>xx-Jan-</td><td>multiple (devel-</td><td>Web search</td></tr>
<tr><td>and privacy</td><td>for privacy friendly</td><td>Protection Authority</td><td></td><td>agencies/organi-</td><td>2018</td><td>opers, system</td><td>results 31-</td></tr>
<tr><td></td><td>development and</td><td></td><td></td><td>zations</td><td></td><td>suppliers, organi-</td><td>200</td></tr>
<tr><td></td><td>use of AI</td><td></td><td></td><td></td><td></td><td>sations, end us-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ers, authorities)</td><td></td></tr>
<tr><td>The Malicious Use of</td><td>Four High-Level</td><td>Future of Humanity</td><td>interna-</td><td>Miscellaneous</td><td>20-Feb-</td><td>unspecified</td><td>Citation</td></tr>
<tr><td>Artificial Intelligence:</td><td>Recommendations</td><td>Institute; University of</td><td>tional</td><td>(mixed aca-</td><td>2018</td><td></td><td>chaining</td></tr>
<tr><td>Forecasting, Preven-</td><td></td><td>Oxford; Centre for the</td><td></td><td>demic, NPO)</td><td></td><td></td><td></td></tr>
<tr><td>tion, and Mitigation</td><td></td><td>Study of Existential</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Risk; University of</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Cambridge; Center for</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>a New American Se-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>curity; Electronic</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Frontier Foundation;</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>OpenAI</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>White Paper: How to</td><td>Executive summary</td><td>WEF, Global Future</td><td>interna-</td><td>NPO/Charity</td><td>12-Mar-</td><td>private sector</td><td>Citation</td></tr>
<tr><td>Prevent Discrimina-</td><td></td><td>Council on Human</td><td>tional</td><td></td><td>2018</td><td>(companies)</td><td>chaining</td></tr>
<tr><td>tory Outcomes in Ma-</td><td></td><td>Rights 2016-2018</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>chine Learning</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

*[página 37 do PDF](https://arxiv.org/pdf/1906.11668#page=37)*

<table>
<tr><th>For a meaningful Arti-</th><th>"Part 5 — What are</th><th>Mission Villani</th><th>France</th><th>Governmental</th><th>29-Mar-</th><th>public sector</th><th>Linkhubs</th></tr>
<tr><td>ficial Intelligence. To-</td><td>the Ethics of AI?;</td><td></td><td></td><td>agencies/organi-</td><td>2018</td><td>(French govern-</td><td></td></tr>
<tr><td>wards a French and</td><td>Part $6 \longrightarrow$ For Inclu-</td><td></td><td></td><td>zations</td><td></td><td>ment/parliament)</td><td></td></tr>
<tr><td>European strategy</td><td>sive and Diverse</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Artificial Intelli-</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>gence"</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Statement on Artificial</td><td>Ethical principles</td><td>European Commis-</td><td>EU</td><td>IGO/supra-na-</td><td>xx-Mar-</td><td>public sector (EU</td><td>Linkhubs</td></tr>
<tr><td>Intelligence, Robotics</td><td>and democratic pre-</td><td>sion, European Group</td><td></td><td>tional</td><td>2018</td><td>Commission)</td><td></td></tr>
<tr><td>and 'Autonomous'</td><td>requisites</td><td>on Ethics in Science</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Systems</td><td></td><td>and New Technologies</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>L'intelligenzia artifi-</td><td>Sfida 1: Etica</td><td>Agenzia per l'Italia</td><td>Italy</td><td>Governmental</td><td>xx-Mar-</td><td>multiple (govern-</td><td>Linkhubs</td></tr>
<tr><td>ciale al servizio del</td><td></td><td>Digitale (AGID)</td><td></td><td>agencies/organi-</td><td>2018</td><td>ment, schools,</td><td></td></tr>
<tr><td>cittadino</td><td></td><td></td><td></td><td>zations</td><td></td><td>healthcare insti-</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>tutions)</td><td></td></tr>
<tr><td>OpenAI Charter</td><td>OpenAI Charter</td><td>OpenAI</td><td>USA</td><td>NPO/charity(*)</td><td>9-Apr-</td><td>self</td><td>Linkhubs</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>2018</td><td></td><td></td></tr>
<tr><td>AI in the UK: ready,</td><td>no title. P. 125: "</td><td>UK House of Lords,</td><td>UK</td><td>Governmental</td><td>16-Apr-</td><td>public sector</td><td>Linkhubs</td></tr>
<tr><td>willing and able? (re-</td><td>we suggest five</td><td>Select Committee on</td><td></td><td>agencies/organi-</td><td>2018</td><td>(UK govern-</td><td></td></tr>
<tr><td>port, only section "An</td><td>overarching princi-</td><td>Artificial Intelligence</td><td></td><td>zations</td><td></td><td>ment)</td><td></td></tr>
<tr><td>AI Code" taken into</td><td>ples for an AI</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>account)</td><td>Code:"</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Privacy and Freedom</td><td>Conclusions and</td><td>Privacy International</td><td>interna-</td><td>NPO/Charity</td><td>25-Apr-</td><td>multiple (states,</td><td>Citation</td></tr>
<tr><td>of Expression In the</td><td>Recommendations</td><td>&amp; Article 19</td><td>tional</td><td></td><td>2018</td><td>companies, civil</td><td>chaining</td></tr>
<tr><td>Age of Artificial Intel-</td><td></td><td></td><td></td><td></td><td></td><td>society)</td><td></td></tr>
<tr><td>ligence</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Guidelines</td><td>AI Guidelines</td><td>Deutsche Telekom</td><td>Germany</td><td>Company</td><td>11-May-</td><td>self</td><td>Web search</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>The Toronto Declara-</td><td>The Toronto Decla-</td><td>Access Now ; Am-</td><td>interna-</td><td>Miscellaneous</td><td>16-May-</td><td>multiple (states,</td><td>Linkhubs</td></tr>
<tr><td>tion: Protecting the</td><td>ration: Protecting</td><td>nesty International</td><td>tional</td><td>(mixed NGO,</td><td>2018</td><td>private sector ac-</td><td></td></tr>
<tr><td>right to equality and</td><td>the right to equality</td><td></td><td></td><td>NPO)</td><td></td><td>tors)</td><td></td></tr>
<tr><td>non-discrimination in</td><td>and non-discrimina-</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>machine learning sys-</td><td>tion in machine</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>tems</td><td>learning systems</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Discussion Paper on</td><td>Principles for re-</td><td>Personal Data Protec-</td><td>Singa-</td><td>Governmental</td><td>5-Jun-</td><td>multiple (busi-</td><td>Linkhubs</td></tr>
<tr><td>Artificial Intelligence</td><td>sponsible AI</td><td>tion Commission Sin-</td><td>pore</td><td>agencies/organi-</td><td>2018</td><td>ness; Trade asso-</td><td></td></tr>
<tr><td>(AI) and Personal</td><td></td><td>gapore</td><td></td><td>zations</td><td></td><td>ciations and</td><td></td></tr>
<tr><td>Data - Fostering Re-</td><td></td><td></td><td></td><td></td><td></td><td>chambers, pro-</td><td></td></tr>
<tr><td>sponsible Develop-</td><td></td><td></td><td></td><td></td><td></td><td>fessional bodies</td><td></td></tr>
<tr><td>ment and Adoption of</td><td></td><td></td><td></td><td></td><td></td><td>and interest</td><td></td></tr>
<tr><td>AI</td><td></td><td></td><td></td><td></td><td></td><td>groups)</td><td></td></tr>
<tr><td>Our principles</td><td>Our principles</td><td>Google</td><td>USA</td><td>Company</td><td>7-Jun-</td><td>self</td><td>Web search</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>Discussion Paper: Na-</td><td>Ethics, Privacy, Se-</td><td>National Institution for</td><td>India</td><td>Governmental</td><td>8-Jun-</td><td>self (Indian gov-</td><td>Linkhubs</td></tr>
<tr><td>tional Strategy for Ar-</td><td>curity and Artificial</td><td>Transforming India</td><td></td><td>agencies/organi-</td><td>2018</td><td>ernment)</td><td></td></tr>
<tr><td>tificial Intelligence</td><td>Intelligence. To-</td><td>(Niti Aayog)</td><td></td><td>zations</td><td></td><td></td><td></td></tr>
<tr><td>(only section "Ethics,</td><td>wards a “Responsi-</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Privacy, Security and</td><td>ble AI”</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Artificial Intelligence.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Towards a “Responsi-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ble AI”")</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Charlevoix Common</td><td>Charlevoix Com-</td><td>Leaders of the G7</td><td>interna-</td><td>IGO/supra-na-</td><td>9-Jun-</td><td>self (gov)</td><td>Linkhubs</td></tr>
<tr><td>Vision for the Future</td><td>mon Vision for the</td><td></td><td>tional</td><td>tional</td><td>2018</td><td></td><td></td></tr>
<tr><td>of Artificial Intelli-</td><td>Future of Artificial</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>gence</td><td>Intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Policy Recommenda-</td><td>Policy Recommen-</td><td>American Medical As-</td><td>USA</td><td>Prof. Associa-</td><td>14-Jun-</td><td>self</td><td>Web search</td></tr>
<tr><td>tions on Augmented</td><td>dations on Aug-</td><td>sociation (AMA)</td><td></td><td>tion/Society</td><td>2018</td><td></td><td>results 31-</td></tr>
<tr><td>Intelligence in Health</td><td>mented Intelligence</td><td></td><td></td><td></td><td></td><td></td><td>200</td></tr>
<tr><td>Care H-480.940</td><td>in Health Care H-</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>480.940</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Artificial Intelligence:</td><td>Proposals</td><td>W20</td><td>interna-</td><td>IGO/supra-na-</td><td>2-Jul-</td><td>public sector</td><td>Web search</td></tr>
<tr><td>open questions about</td><td></td><td></td><td>tional</td><td>tional</td><td>2018</td><td>(states/countries)</td><td>results 31-</td></tr>
<tr><td>gender inclusion</td><td></td><td></td><td></td><td></td><td></td><td></td><td>200</td></tr>
<tr><td>Everyday Ethics for</td><td>Five Areas of Ethi-</td><td>IBM</td><td>USA</td><td>Company</td><td>2-Sep-</td><td>designers</td><td>Web search</td></tr>
<tr><td>Artificial Intelligence.</td><td>cal Focus</td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>A practical guide for</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>designers &amp; develop-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ers</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Artificial Intelligence</td><td>Key recommenda-</td><td>Royal College of Phy-</td><td>UK</td><td>Prof. Associa-</td><td>3-Sep-</td><td>multiple (indus-</td><td>Web search</td></tr>
<tr><td>(AI) in Health</td><td>tions</td><td>sicians</td><td></td><td>tion/Society</td><td>2018</td><td>try, doctors, reg-</td><td>results 31-</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ulators)</td><td>200</td></tr>
<tr><td>Initial code of conduct</td><td>10 Principles</td><td>UK Department of</td><td>UK</td><td>Governmental</td><td>5-Sep-</td><td>developers</td><td>Web search</td></tr>
<tr><td>for data-driven health</td><td></td><td>Health &amp; Social Care</td><td></td><td>agencies/organi-</td><td>2018</td><td></td><td>results 31-</td></tr>
<tr><td>and care technology</td><td></td><td></td><td></td><td>zations</td><td></td><td></td><td>200</td></tr>
<tr><td>Work in the age of ar-</td><td>Values of a good</td><td>Ministry of Economic</td><td>Finland</td><td>Governmental</td><td>10-Sep-</td><td>multiple (Finnish</td><td>Linkhubs</td></tr>
<tr><td>tificial intelligence.</td><td>artificial intelli-</td><td>Affairs and Employ-</td><td></td><td>agencies/organi-</td><td>2018</td><td>world of work)</td><td></td></tr>
<tr><td>Four perspectives on</td><td>gence society</td><td>ment</td><td></td><td>zations</td><td></td><td></td><td></td></tr>
<tr><td>the economy, employ-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ment, skills and ethics</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(only section "Good</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>application of artificial</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>intelligence technol-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ogy and ethics")</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>SAP’s guiding princi-</td><td>SAP’s guiding prin-</td><td>SAP</td><td>Germany</td><td>Company</td><td>18-Sep-</td><td>self</td><td>Web search</td></tr>
<tr><td>ples for artificial intel-</td><td>ciples for artificial</td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>ligence</td><td>intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Sony Group AI Ethics</td><td>Sony Group AI Eth-</td><td>SONY</td><td>Japan</td><td>Company</td><td>25-Sep-</td><td>self (group)</td><td>Web search</td></tr>
<tr><td>Guidelines</td><td>ics Guidelines</td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>Ethics Framework -</td><td>Framework</td><td>Machine Intelligence</td><td>UK</td><td>n.a.</td><td>28-Sep-</td><td>private sector</td><td>Web search</td></tr>
<tr><td>Responsible AI</td><td></td><td>Garage Ethics Com-</td><td></td><td></td><td>2018</td><td>(start-ups)</td><td>results 31-</td></tr>
<tr><td></td><td></td><td>mittee</td><td></td><td></td><td></td><td></td><td>200</td></tr>
</table>

*[página 38 do PDF](https://arxiv.org/pdf/1906.11668#page=38)*

<table>
<tr><th>Dutch Artificial Intel-</th><th>Multidisciplinary</th><th>Special Interest Group</th><th>Nether-</th><th>Academic and</th><th>xx-Sep-</th><th>multiple (Dutch</th><th>Web search</th></tr>
<tr><td>ligence Manifesto</td><td>challenges</td><td>on Artificial Intelli-</td><td>lands</td><td>research institu-</td><td>2018</td><td>government, re-</td><td>results 31-</td></tr>
<tr><td></td><td></td><td>gence (SIGAI), ICT</td><td></td><td>tion</td><td></td><td>searchers)</td><td>200</td></tr>
<tr><td></td><td></td><td>Platform Netherlands</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>(IPN)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Governing Artificial</td><td>Recommendations</td><td>Data &amp; Society</td><td>USA</td><td>Research (NPO)</td><td>10-Oct-</td><td>multiple (compa-</td><td>Citation</td></tr>
<tr><td>Intelligence. Uphold-</td><td></td><td></td><td></td><td></td><td>2018</td><td>nies, researchers,</td><td>chaining</td></tr>
<tr><td>ing Human Rights &amp;</td><td></td><td></td><td></td><td></td><td></td><td>governments,</td><td></td></tr>
<tr><td>Dignity</td><td></td><td></td><td></td><td></td><td></td><td>policy makers,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>UN)</td><td></td></tr>
<tr><td>Tieto’s AI ethics</td><td>Tieto’s AI ethics</td><td>Tieto</td><td>Finland</td><td>Company</td><td>17-Oct-</td><td>self</td><td>Web search</td></tr>
<tr><td>guidelines</td><td>guidelines</td><td></td><td></td><td></td><td>2018</td><td></td><td>results 31-</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>200</td></tr>
<tr><td>Intel’s AI Privacy Pol-</td><td>Six Policy Recom-</td><td>Intel Corporation</td><td>USA</td><td>Company</td><td>22-Oct-</td><td>public sector</td><td>Web search</td></tr>
<tr><td>icy White Paper. Pro-</td><td>mendations</td><td></td><td></td><td></td><td>2018</td><td>(policy makers)</td><td>results 31-</td></tr>
<tr><td>tecting individuals’</td><td></td><td></td><td></td><td></td><td></td><td></td><td>200</td></tr>
<tr><td>privacy and data in the</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>artificial intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>world</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Universal Guidelines</td><td>Universal Guide-</td><td>The Public Voice</td><td>interna-</td><td>Mixed (coalition</td><td>23-Oct-</td><td>multiple (institu-</td><td>Web search</td></tr>
<tr><td>for Artificial Intelli-</td><td>lines for Artificial</td><td></td><td>tional</td><td>of NGOs, ICOs</td><td>2018</td><td>tions, govern-</td><td>results 1-30</td></tr>
<tr><td>gence</td><td>Intelligence</td><td></td><td></td><td>etc.)</td><td></td><td>ments)</td><td></td></tr>
<tr><td>Declaration on ethics</td><td>"… guiding princi-</td><td>ICDPPC</td><td>interna-</td><td>IGO/supra-na-</td><td>23-Oct-</td><td>unspecified</td><td>Web search</td></tr>
<tr><td>and data protection in</td><td>ples …"</td><td></td><td>tional</td><td>tional</td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>Artificial Intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Principles of Tele-</td><td>AI Principles of Te-</td><td>Telefonica</td><td>Spain</td><td>Company</td><td>30-Oct-</td><td>self</td><td>Web search</td></tr>
<tr><td>fónica</td><td>lefónica</td><td></td><td></td><td></td><td>2018</td><td></td><td>results 1-30</td></tr>
<tr><td>Introducing Unity’s</td><td>Unity’s six guiding</td><td>Unity Technologies</td><td>USA</td><td>Company</td><td>28-Nov-</td><td>self</td><td>Manual in-</td></tr>
<tr><td>Guiding Principles for</td><td>AI principles are as</td><td></td><td></td><td></td><td>2018</td><td></td><td>clusion</td></tr>
<tr><td>$\mathrm { E t h i c a l ~ A I - U n i t y }$</td><td>follows</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Blog</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Responsible bots: 10</td><td>Guideline</td><td>Microsoft</td><td>USA</td><td>Company</td><td>xx-Nov-</td><td>developers</td><td>Manual in-</td></tr>
<tr><td>guidelines for devel-</td><td></td><td></td><td></td><td></td><td>2018</td><td></td><td>clusion</td></tr>
<tr><td>opers of conversa-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>tional AI</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Now 2018 Report</td><td>Recommendations</td><td>AI Now Institute</td><td>USA</td><td>Academic and</td><td>xx-Dec-</td><td>multiple</td><td>Manual in-</td></tr>
<tr><td></td><td></td><td></td><td></td><td>research institu-</td><td>2018</td><td></td><td>clusion</td></tr>
<tr><td></td><td></td><td></td><td></td><td>tion</td><td></td><td></td><td></td></tr>
<tr><td>Ethics of AI in Radiol-</td><td>Conclusion</td><td>American College of</td><td>interna-</td><td>Prof. Associa-</td><td>26-Feb-</td><td>self</td><td>Manual in-</td></tr>
<tr><td>ogy: European and</td><td></td><td>Radiology; European</td><td>tional</td><td>tion/Society</td><td>2019</td><td></td><td>clusion</td></tr>
<tr><td>North American Mul-</td><td></td><td>Society of Radiology;</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>tisociety Statement</td><td></td><td>Radiology Society of</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>North America; Soci-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>ety for Imaging Infor-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>matics in Medicine;</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>European Society of</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Medical Imaging In-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>formatics; Canadian</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Association of Radiol-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>ogists; American As-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>sociation of Physicists</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>in Medicine</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>European ethical</td><td>"The five principles</td><td>Concil of Europe: Eu-</td><td>EU</td><td>IGO/supra-na-</td><td>xx-Feb-</td><td>multiple (public</td><td>Manual in-</td></tr>
<tr><td>Charter on the use of</td><td>of the Ethical Char-</td><td>ropean Commission</td><td></td><td>tional</td><td>2019</td><td>and private</td><td>clusion</td></tr>
<tr><td>Artificial Intelligence</td><td>ter on the Use of</td><td>for the efficiency of</td><td></td><td></td><td></td><td>stakeholders)</td><td></td></tr>
<tr><td>in judicial systems and</td><td>Artificial Intelli-</td><td>Justice (CEPEJ)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>their environment</td><td>gence in Judicial</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Systems and their</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>environment"</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ethically Aligned De-</td><td>General Principles</td><td>Institute of Electrical</td><td>interna-</td><td>Prof. Associa-</td><td>25-Mar-</td><td>multiple (tech-</td><td>Manual in-</td></tr>
<tr><td>sign: A Vision for Pri-</td><td></td><td>and Electronics Engi-</td><td>tional</td><td>tion/Society</td><td>2019</td><td>nologists, educa-</td><td>clusion</td></tr>
<tr><td>oritizing Human Well-</td><td></td><td>neers (IEEE), The</td><td></td><td></td><td></td><td>tors, and policy</td><td></td></tr>
<tr><td>being with Autono-</td><td></td><td>IEEE Global Initiative</td><td></td><td></td><td></td><td>maker)</td><td></td></tr>
<tr><td>mous and Intelligent</td><td></td><td>on Ethics of Autono-</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Systems, First Edition</td><td></td><td>mous and Intelligent</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(EAD1e)</td><td></td><td>Systems</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Artificial Intelligence.</td><td>Core principles for</td><td>Department of Indus-</td><td>Australia</td><td>Governmental</td><td>5-Apr-</td><td>unspecified</td><td>Manual in-</td></tr>
<tr><td>Australia's Ethics</td><td>AI; A toolkit for</td><td>try Innovation and</td><td></td><td>agencies/organi-</td><td>2019</td><td></td><td>clusion</td></tr>
<tr><td>Framework. A discus-</td><td>ethical AI</td><td>Science</td><td></td><td>zations</td><td></td><td></td><td></td></tr>
<tr><td>sion Paper</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ethics Guidelines for</td><td>Ethical Principles in</td><td>High-Level Expert</td><td>EU</td><td>IGO/supra-na-</td><td>8-Apr-</td><td>multiple (all</td><td>Manual in-</td></tr>
<tr><td>Trustworthy AI</td><td>the Context of AI</td><td>Group on Artificial In-</td><td></td><td>tional</td><td>2019</td><td>stakeholders)</td><td>clusion</td></tr>
<tr><td></td><td>Systems</td><td>telligence</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ethical, social, and po-</td><td>Conclusion</td><td>Future Advocacy</td><td>$\mathrm { U K }$</td><td>Company</td><td>xx-Apr-</td><td>unspecified</td><td>Manual in-</td></tr>
<tr><td>litical challenges of</td><td></td><td></td><td></td><td></td><td>2019</td><td></td><td>clusion</td></tr>
<tr><td>Artificial Intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>in Health</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>The responsible AI</td><td>Operating AI</td><td>PriceWaterhouse-</td><td>UK</td><td>Company</td><td>n.a.</td><td>multiple (clients)</td><td>Web search</td></tr>
<tr><td>framework</td><td></td><td>Coopers UK</td><td></td><td></td><td></td><td></td><td>results 31-</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>200</td></tr>
<tr><td>Digital Decisions</td><td>VI. Solutions Part</td><td>Center for Democracy</td><td>USA</td><td>NPO/charity</td><td>n.a.</td><td>unspecified</td><td>Citation</td></tr>
<tr><td></td><td>1: Principles</td><td>&amp; Technology</td><td></td><td></td><td></td><td></td><td>chaining</td></tr>
<tr><td>Responsible AI and</td><td>Our view</td><td>Accenture UK</td><td>UK</td><td>Company</td><td>n.a.</td><td>private sector</td><td>Web search</td></tr>
<tr><td>robotics. An ethical</td><td></td><td></td><td></td><td></td><td></td><td></td><td>results 1-30</td></tr>
<tr><td>framework.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Commitments and</td><td>OP Financial</td><td>OP Group</td><td>Finland</td><td>Company</td><td>n.a.</td><td>self</td><td>Web search</td></tr>
<tr><td>principles</td><td>Group’s ethical</td><td></td><td></td><td></td><td></td><td></td><td>results 31-</td></tr>
<tr><td></td><td>guidelines for artifi-</td><td></td><td></td><td></td><td></td><td></td><td>200</td></tr>
<tr><td></td><td>cial intelligence</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Science, Law and So-</td><td>Principles for the</td><td>The Future Society</td><td>USA</td><td>NPO/charity</td><td>n.a.</td><td>public sector</td><td>Linkhubs</td></tr>
<tr><td>ciety (SLS) Initiative</td><td>Governance of AI</td><td></td><td></td><td></td><td></td><td>(policy makers)</td><td></td></tr>
</table>

*[página 39 do PDF](https://arxiv.org/pdf/1906.11668#page=39)*

<table>
<tr><th>10 Principles of re-</th><th>Summary of our</th><th>Women leading in AI</th><th>n.a.</th><th>n.a.</th><th>n.a.</th><th>public sector (na-</th><th>Manual in-</th></tr>
<tr><td>sponsible AI</td><td>proposed Recom-</td><td></td><td></td><td></td><td></td><td>tional and inter-</td><td>clusion</td></tr>
<tr><td></td><td>mendations</td><td></td><td></td><td></td><td></td><td>national policy</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>makers)</td><td></td></tr>
<tr><td>AI4People—An Ethi-</td><td>Action Points</td><td>AI4People</td><td>EU</td><td>n.a.</td><td>n.a.</td><td>unspecified</td><td>Manual in-</td></tr>
<tr><td>cal Framework for a</td><td></td><td></td><td></td><td></td><td></td><td></td><td>clusion</td></tr>
<tr><td>Good AI Society: Op-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>portunities, Risks,</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Principles, and Rec-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ommendations</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Principles &amp; Ethics</td><td>AI Principles; AI</td><td>Smart Dubai</td><td>UAE</td><td>Governmental</td><td>n.a.</td><td>self</td><td>Manual in-</td></tr>
<tr><td></td><td>guidelines</td><td></td><td></td><td>agencies/organi-</td><td>2018?</td><td></td><td>clusion</td></tr>
<tr><td></td><td></td><td></td><td></td><td>zations</td><td></td><td></td><td></td></tr>
</table>

*[página 40 do PDF](https://arxiv.org/pdf/1906.11668#page=40)*

## Table S2. Screening and Eligibility (details)

<table>
<tr><th>Screening</th><th></th></tr>
<tr><td>Sources consid-</td><td>Types: websites and documents published online or parts thereof such as policy documents, principles,</td></tr>
<tr><td>ered:</td><td>guidelines, recommendations, dedicated webpages, institutional reports and declarations;</td></tr>
<tr><td></td><td>Issuers: institutions, associations and organizations such as companies, corporations, NGOs, NPOs, aca-</td></tr>
<tr><td></td><td>demic and professional societies, governmental institutions and affiliated organizations;</td></tr>
<tr><td></td><td>Language: English, German, French, Italian, Greek (the languages spoken by the researchers).</td></tr>
<tr><td>Sources ex-</td><td>Types: videos, images, audio/podcasts, books, blog articles, academic articles, journalistic articles, syl-</td></tr>
<tr><td>cluded:</td><td>labi, legislation, official standards, conference summaries;</td></tr>
<tr><td></td><td>Issuers: individual authors;</td></tr>
<tr><td></td><td>Language: others than those above</td></tr>
<tr><td>Eligibility</td><td></td></tr>
<tr><td>Sources in-</td><td>which refer to “artificial intelligence” and/or “AI”, either explicitly in their title or within their descrip-</td></tr>
<tr><td>cluded:</td><td>tion (example: UK, House of Lords: “AI in the UK: ready, willing and able”); or</td></tr>
<tr><td></td><td>which do not contain the above reference in their title but mention “robot” or “robotics” instead and ref-</td></tr>
<tr><td></td><td>erence AI or artificial intelligence explicitly as being part of robots and/or robotics (example: “Principles</td></tr>
<tr><td></td><td>of robotics”); or</td></tr>
<tr><td></td><td>which do not contain the above reference in their title but are thematically equivalent (by referring to</td></tr>
<tr><td></td><td>“algorithms”, “predictive analytics”, “cognitive computing”, “machine learning”, “deep learning”, “au-</td></tr>
<tr><td></td><td>tonomous” or “automated” instead (example: “Automated and Connected Driving: Report”).</td></tr>
<tr><td></td><td>which self-proclaim to be a principle or guideline (including “ethics/ethical”, “principles”, “tenets”,</td></tr>
<tr><td></td><td>“declaration”, “policy”, “guidelines”, “values” etc.); or</td></tr>
<tr><td></td><td>which is expressed in normative or prescriptive language (i.e. with modal verbs or imperatives); or</td></tr>
<tr><td></td><td>which is principle- or value-based (i.e. indicating a preference and/or a commitment to a certain ethical</td></tr>
<tr><td></td><td>vision or course of action).</td></tr>
<tr><td>Excluded</td><td>websites and documents about robotics that do not mention artificial intelligence as being part of ro-</td></tr>
<tr><td>sources:</td><td>bots/robotics; and</td></tr>
<tr><td></td><td>websites and documents about data or data ethics that do not mention artificial intelligence as being part</td></tr>
<tr><td></td><td>of data;</td></tr>
</table>

*[página 41 do PDF](https://arxiv.org/pdf/1906.11668#page=41)*

## Table S3. Categorization after themeing and code mapping

<table>
<tr><th>Question ad-</th><th>Thematic family</th><th>Themes</th><th></th></tr>
<tr><td>dressed</td><td></td><td></td><td></td></tr>
<tr><td>What?</td><td>Ethical Principles &amp; Values</td><td colspan="2">Ethical Principles</td></tr>
<tr><td></td><td></td><td>I.</td><td>Beneficence</td></tr>
<tr><td></td><td></td><td>II.</td><td>Non-maleficence</td></tr>
<tr><td></td><td></td><td>III.</td><td>Trust</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Transparency &amp; Explainability</td></tr>
<tr><td></td><td></td><td>V.</td><td>Freedom and autonomy (incl. consent)</td></tr>
<tr><td></td><td></td><td>VI.</td><td>Privacy</td></tr>
<tr><td></td><td></td><td>VII.</td><td>Justice, Fairness &amp; Equity</td></tr>
<tr><td></td><td></td><td>VIII.</td><td>Responsibility &amp; Accountability</td></tr>
<tr><td></td><td></td><td>IX.</td><td>Dignity</td></tr>
<tr><td></td><td></td><td>X.</td><td>Sustainability</td></tr>
<tr><td></td><td></td><td>XI.</td><td>Solidarity</td></tr>
<tr><td></td><td>Technical and methodological aspects</td><td colspan="2">Specific functionalities</td></tr>
<tr><td></td><td></td><td>I.</td><td>Feedback &amp; feedback-loop</td></tr>
<tr><td></td><td></td><td>II.</td><td>Decision-making</td></tr>
<tr><td></td><td></td><td colspan="2">Data &amp; datasets</td></tr>
<tr><td></td><td></td><td>I.</td><td>Data origin/input</td></tr>
<tr><td></td><td></td><td>$\mathrm { I I . }$</td><td>Data use</td></tr>
<tr><td></td><td></td><td>III.</td><td>Metadata</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Algorithms</td></tr>
<tr><td></td><td></td><td colspan="2">Methodological challenges</td></tr>
<tr><td></td><td></td><td>I.</td><td>Methodology</td></tr>
<tr><td></td><td></td><td>$\mathrm { I I . }$</td><td>Metris &amp; measurements</td></tr>
<tr><td></td><td></td><td>III.</td><td>Tests, testing</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Ambiguity &amp; uncertainty</td></tr>
<tr><td></td><td></td><td>V.</td><td>Accuracy</td></tr>
<tr><td></td><td></td><td>VI.</td><td>Reliability</td></tr>
<tr><td></td><td></td><td>VII.</td><td>Evidence and validation</td></tr>
<tr><td></td><td></td><td>VIII.</td><td>Black-box (opacity)</td></tr>
<tr><td></td><td></td><td>IX.</td><td>Data security</td></tr>
<tr><td></td><td></td><td>X.</td><td>Quality (of data/system/etc.)</td></tr>
<tr><td></td><td>Impact</td><td>Benefits</td><td></td></tr>
<tr><td></td><td></td><td>I.</td><td>AI strengths, advantages</td></tr>
<tr><td></td><td></td><td>II.</td><td>Knowledge</td></tr>
<tr><td></td><td></td><td>$\mathrm { I I I . }$</td><td>Innovation</td></tr>
<tr><td></td><td></td><td>$\mathrm { I V . }$</td><td>Enhancement</td></tr>
<tr><td></td><td></td><td>Risks</td><td></td></tr>
<tr><td></td><td></td><td>I.</td><td>Risks</td></tr>
<tr><td></td><td></td><td>II.</td><td>Malfunction</td></tr>
<tr><td></td><td></td><td>III.</td><td>Misuse &amp; dual-use</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Deception</td></tr>
<tr><td></td><td></td><td>V.</td><td>Discrimination (duplicate in Justice&amp;Fairness)</td></tr>
<tr><td></td><td></td><td>VI.</td><td>Surveillance</td></tr>
<tr><td></td><td></td><td>VII.</td><td>Manipulation</td></tr>
<tr><td></td><td></td><td>VIII.</td><td>Arms race</td></tr>
<tr><td></td><td></td><td colspan="2">Impact assessment</td></tr>
<tr><td></td><td></td><td>I.</td><td>Impact</td></tr>
<tr><td></td><td></td><td>II.</td><td>Goals/Purposes/Intentions</td></tr>
<tr><td></td><td></td><td>III.</td><td>Public opinion</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Risk evaluation &amp; mitigation (duplicate in Risks)</td></tr>
<tr><td></td><td></td><td>V.</td><td>Monitoring/Precaution</td></tr>
<tr><td></td><td></td><td>VI.</td><td>Future of work</td></tr>
<tr><td>Who?</td><td>Design &amp; development</td><td>I.</td><td>Industry</td></tr>
<tr><td></td><td></td><td>$\mathrm { I I . }$</td><td>AI researchers</td></tr>
<tr><td></td><td></td><td>III.</td><td>Designers</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Developers</td></tr>
<tr><td></td><td>Users</td><td>I.</td><td>End users</td></tr>
<tr><td></td><td></td><td>II.</td><td>Organisations</td></tr>
<tr><td></td><td></td><td>III.</td><td>Public sector actors</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Military</td></tr>
<tr><td></td><td></td><td>V.</td><td>Communities</td></tr>
</table>

*[página 42 do PDF](https://arxiv.org/pdf/1906.11668#page=42)*

<table>
<tr><th></th><th>Specific stakeholders</th><th>I.</th><th>Ethical and/or auditing committees</th></tr>
<tr><td></td><td></td><td>II.</td><td>Government</td></tr>
<tr><td></td><td></td><td>III.</td><td>Policy makers</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Researchers &amp; scientists</td></tr>
<tr><td></td><td></td><td>$\mathrm { V . }$</td><td>Vulnerable groups &amp; minorities</td></tr>
<tr><td>How?</td><td>Social engagement</td><td>I.</td><td>Knowledge commons</td></tr>
<tr><td></td><td></td><td>II.</td><td>Education &amp; training</td></tr>
<tr><td></td><td></td><td>III.</td><td>Public deliberation &amp; democratic processes</td></tr>
<tr><td></td><td></td><td>$\mathrm { I V . }$</td><td>Stakeholder involvement &amp; partnerships</td></tr>
<tr><td></td><td>Soft policy</td><td>I.</td><td>Standards</td></tr>
<tr><td></td><td></td><td>$\mathrm { I I . }$</td><td>Certification</td></tr>
<tr><td></td><td></td><td>III.</td><td>Best practices</td></tr>
<tr><td></td><td></td><td>IV.</td><td>Whistleblowing</td></tr>
<tr><td></td><td>Economic incentives</td><td>V.</td><td>Business model &amp; strategy</td></tr>
<tr><td></td><td></td><td>VI.</td><td>Funding &amp; investments</td></tr>
<tr><td></td><td></td><td>VII.</td><td>Taxes/taxation</td></tr>
<tr><td></td><td>Regulation &amp; audits</td><td>VIII.</td><td>Laws &amp; regulation (general)</td></tr>
<tr><td></td><td></td><td>IX.</td><td>Data protection regulation</td></tr>
<tr><td></td><td></td><td>X.</td><td>$\mathrm { ~ I P ~ l a w }$</td></tr>
<tr><td></td><td></td><td>XI.</td><td>Human rights treaties</td></tr>
<tr><td></td><td></td><td>XII.</td><td>Other rights &amp; laws</td></tr>
<tr><td></td><td></td><td>XIII.</td><td>Audits &amp; auditing</td></tr>
</table>
