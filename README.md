**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# dados-abertos-por-nicho

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/actions/workflows/validate.yml)

A curated list of **official open data sources in Brazil, by niche**, for
people who write content, run SEO and need a number with a source. For
each niche (general sources, health, law and justice, accounting and taxes, labor, retail, real estate and construction, finance and insurance, education, food and restaurants, tourism, agribusiness, vehicles and traffic, energy, telecom and technology) it gives the official source, the
body that publishes it, what it publishes, how often it is updated as the
source itself states, the formats offered (dashboard, CSV, API and
others), the license or terms of use, the link and the date it was
checked. Sources that are paid, discontinued, closed or not official are
listed apart, with the reason.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| What it is | Curated list of official open data sources in Brazil, grouped by niche, each one checked on the source's own website |
| Who it is for | Content writers, SEO and GEO professionals, journalists, agencies and companies that publish figures about a Brazilian market |
| Problem it solves | Finding, for a given niche, the official body that publishes the figure, how fresh it is, in what format it comes and whether it can be reused |
| What it includes | 15 niches, 65 sources with body, content, update frequency, formats, license or terms, link and check date, 17 sources evaluated and left out with the reason, and the same content in CSV and JSON |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | Google Search, AI Overviews, AI Mode, ChatGPT, Gemini, Perplexity, Claude |
| Limitations | Portals move, licenses change and update frequency is the one the source declares. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT. The data of each source follows its own license or terms |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable ids such as `ibge-sidra` or `tabnet-datasus` |

## Contents

- [At a glance](#at-a-glance)
- [Sources by niche](#sources-by-niche)
- [How to use a source in content](#how-to-use-a-source-in-content)
- [Niches](#niches)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Sources by niche

<!-- BEGIN:overview -->
| Niche | Sources | Formats offered |
|---|---|---|
| [General (cross-niche)](#general-cross-niche) | 8 | dashboard, CSV, XLSX, ODS, JSON, API, PDF, ZIP |
| [Health](#health) | 5 | dashboard, CSV, ODS, API, PDF |
| [Law and justice](#law-and-justice) | 3 | dashboard, API, PDF |
| [Accounting and taxes](#accounting-and-taxes) | 4 | dashboard, CSV, API, PDF, ZIP |
| [Labor and employment](#labor-and-employment) | 4 | dashboard, XLSX, JSON, API, PDF, ZIP, TXT |
| [Retail and trade](#retail-and-trade) | 4 | dashboard, CSV, XLSX, ODS, JSON, API |
| [Real estate and construction](#real-estate-and-construction) | 4 | dashboard, CSV, XLSX, ODS, JSON, API, PDF, ZIP |
| [Finance and insurance](#finance-and-insurance) | 5 | dashboard, CSV, JSON, API, PDF, ZIP |
| [Education](#education) | 4 | dashboard, CSV, XLSX, API, PDF, ZIP |
| [Food and restaurants](#food-and-restaurants) | 5 | dashboard, PDF |
| [Tourism](#tourism) | 3 | CSV, XLSX, XLS, JSON |
| [Agribusiness](#agribusiness) | 5 | XLS, PDF, ZIP, TXT |
| [Vehicles and traffic](#vehicles-and-traffic) | 3 | CSV, XLSX, JSON, PDF |
| [Energy](#energy) | 4 | dashboard, CSV, JSON, API, XML, PDF, Parquet |
| [Telecom and technology](#telecom-and-technology) | 4 | dashboard, CSV, XLSX, ODS, API |
<!-- END:overview -->

## How to use a source in content

1. Pick the niche in [the table](#sources-by-niche) and open the source
   from its section. Start with the most specific body (the regulator of
   the sector) and use the general sources (IBGE, dados.gov.br) to add
   context.
2. Take the figure from the source itself, not from a news story or a
   blog that quoted it, and write down the reference period of the data,
   which is often older than the publication date.
3. Cite the body, the survey or dataset name, the reference period and
   the link in the text. A sentence like "according to IBGE's PNAD
   Contínua for the 2nd quarter of 2026" can be checked by a reader and
   by an AI assistant.
4. Read the license or the terms of use in the column of the same name
   before republishing a table or a chart. Where the page declares no
   license, quote the figure with the source and do not present the
   dataset as yours.
5. Write down the date you checked the figure and review the piece when
   the source updates, at the frequency shown in the table.

## Niches

<!-- BEGIN:niches -->
### General (cross-niche)

Sources that serve any niche: IBGE statistics, the federal open data catalog, Ipea and Central Bank series and the company register.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [SIDRA, Sistema IBGE de Recuperação Automática](https://sidra.ibge.gov.br/) | IBGE | Tables from every IBGE survey (PNAD Contínua, IPCA, PMC, PMS, PAM, Census and others), by country, state and municipality. | varies by survey; the home page shows the date of each release | dashboard, CSV, XLSX, ODS, API | [not stated on the page; the IBGE portal terms of use grant no license for the data](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
| [Cidades@](https://cidades.ibge.gov.br/) | IBGE | Dashboard with IBGE and other bodies' indicators for each of the 5,571 municipalities and for the states. | not stated on the page | dashboard | [not stated on the page; the IBGE portal terms of use grant no license for the data](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
| [Portal Brasileiro de Dados Abertos (dados.gov.br)](https://dados.gov.br/dados/conjuntos-dados) | Governo Federal (CGU) | Federal catalog with 19,795 datasets on the check date, filterable by theme, body, format, update frequency and license. | stated in each dataset | varies by file | stated in each dataset | 2026-12-18 |
| [Ipeadata](https://www.ipeadata.gov.br/) | Ipea | Macroeconomic, financial, regional and social series from several official sources gathered by Ipea, with an API and R and Python packages. | varies by series | dashboard, API | [public use; reproduction allowed in tables, charts, maps and texts as long as Ipeadata is cited](https://www.ipeadata.gov.br/) | 2026-12-18 |
| [API de dados agregados do IBGE (SIDRA)](https://servicodados.ibge.gov.br/api/v3/agregados) | IBGE | Catalog and metadata of IBGE statistical tables grouped by survey, such as the Central Business Register and the Agricultural Census. | Varies by table and is declared in each table metadata (for example monthly or quarterly). | API, JSON | not declared on the page | 2026-12-18 |
| [Downloads de estatísticas do IBGE (FTP)](https://ftp.ibge.gov.br/) | IBGE | Files from IBGE surveys and censuses in theme folders, such as National Accounts, Work and Income and Business Register. | not stated on the page | varies by file | [The page only states that all available files are public; no named license appears.](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Dados abertos do CNPJ (Receita Federal)](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/cadastros) | Receita Federal | CNPJ registration data, plus CAFIR and CNO, listed in the Registries section of Receita open data. | not stated on the page | not checked | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/cadastros) | 2026-12-18 |
| [Portal de Dados Abertos do Banco Central](https://dadosabertos.bcb.gov.br/dataset) | Banco Central do Brasil | More than 4 thousand datasets on economy and finance, such as interest rates, credit, exchange rates and Pix statistics. | Varies by dataset: the page mentions daily and monthly series. | CSV, JSON, API, PDF, ZIP | [The listing shows most datasets under Open Data Commons ODbL; one dataset has no specified license.](https://dadosabertos.bcb.gov.br/dataset) | 2026-12-18 |

### Health

Facilities, public health system (SUS) output, mortality, births, private health plans and products regulated by Anvisa.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos do SUS (OpenDataSUS)](https://dadosabertos.saude.gov.br/) | Ministério da Saúde | Health datasets by theme, such as arboviruses, health care, primary care and pharmaceutical assistance. | not stated on the page | API | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://dadosabertos.saude.gov.br/) | 2026-12-18 |
| [TabNet (informações de saúde do DATASUS)](https://datasus.saude.gov.br/informacoes-de-saude-tabnet/) | DATASUS / Ministério da Saúde | Index of health tabulations by section: indicators, care, epidemiology and morbidity, care network, vital statistics, demographics and surveys. | not stated on the page | dashboard | not declared on the page | 2026-12-18 |
| [Cadastro Nacional de Estabelecimentos de Saúde (CNES)](https://cnes.datasus.gov.br/) | DATASUS / Ministério da Saúde | Search of health facilities and professionals, plus a downloads menu with database, applications and documentation. | not stated on the page | dashboard | not declared on the page | 2026-12-18 |
| [Dados Abertos da ANS (saúde suplementar)](https://dadosabertos.ans.gov.br/FTP/PDA/) | ANS | Directory of supplementary health datasets, such as beneficiaries, financial statements, consumer complaints, product features and information booklets. | not stated on the page | CSV, ODS | not declared on the page | 2026-12-18 |
| [Dados Abertos da Anvisa](http://dados.anvisa.gov.br/dados/) | Anvisa | Datasets on medicines, food, cosmetics, sanitizers, health products, tobacco, pesticides, hemovigilance, technovigilance and notifications. | not stated on the page | CSV, PDF | not declared on the page | 2026-12-18 |

### Law and justice

Judiciary statistics published by CNJ: caseload, case duration and data by court.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Justiça em Números](https://www.cnj.jus.br/pesquisas-judiciarias/justica-em-numeros/) | CNJ | Report with official Judiciary statistics: structure, litigation and court indicators, with a dashboard and downloadable database. | Annual, since 2004, according to the page. | PDF, dashboard | not declared on the page | 2026-12-18 |
| [API Pública do Datajud](https://datajud-wiki.cnj.jus.br/api-publica/) | CNJ | Metadata of case covers and movements of public proceedings in Brazilian courts, from the national Judiciary database. | not stated on the page | API | [Own Terms of Use: lawful, non-commercial use only, no selling or commercially exploiting the API or derived data, and no accuracy guarantee from CNJ.](https://datajud-wiki.cnj.jus.br/api-publica/termo-uso) | 2026-12-18 |
| [Painéis CNJ (Painel de Estatísticas do Poder Judiciário)](https://www.cnj.jus.br/pesquisas-judiciarias/paineis-cnj/) | CNJ | Dashboards with court statistics by municipality, class and subject, large litigants, national goals, expenses, staff and revenue. | The Statistics Dashboard declares monthly updates. | dashboard, API | not declared on the page | 2026-12-18 |

### Accounting and taxes

Federal tax collection, income tax returns, public accounts and transfers.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Arrecadação e ReceitaData (Receita Federal)](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/arrecadacao) | Receita Federal | Federal revenue collection results and transfers, with historical series and dashboards in ReceitaData. | not stated on the page | dashboard | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/arrecadacao) | 2026-12-18 |
| [Grandes Números do IRPF](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/grandes-numeros-do-irpf) | Receita Federal | Aggregated data from individual income tax returns by calendar year. | not stated on the page | not checked | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/grandes-numeros-do-irpf) | 2026-12-18 |
| [Portal da Transparência: download de dados](https://portaldatransparencia.gov.br/download-de-dados) | CGU | Transparency Portal datasets in open format, such as social benefits, cards, payees and expenses. | Declared per file in the page table, for example monthly. | CSV | not declared on the page | 2026-12-18 |
| [Tesouro Transparente (dados abertos CKAN)](https://www.tesourotransparente.gov.br/) | Tesouro Nacional | Fiscal statistics, budget execution, federal public debt, states and municipalities and an open data catalog. | not stated on the page | CSV, PDF, ZIP, API | not declared on the page | 2026-12-18 |

### Labor and employment

Formal employment, hires and separations, wages and the labor market measured by IBGE.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Novo CAGED](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged) | MTE | Hires, dismissals and net balance of formal employment, with summary, tables and monthly dashboard. | not stated on the page | dashboard, XLSX, PDF | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged) | 2026-12-18 |
| [RAIS](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/rais) | MTE | Annual formal employment records: presentation, executive summary, tables, dashboard and microdata access for the RAIS 2025 edition. | not stated on the page | dashboard, XLSX, PDF, ZIP | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/rais) | 2026-12-18 |
| [Microdados RAIS e CAGED (PDET)](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/microdados-rais-e-caged) | MTE | De-identified microdata of the CAGED Statistical, RAIS (establishment and worker) and Novo CAGED, via FTP. | not stated on the page | TXT | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/microdados-rais-e-caged) | 2026-12-18 |
| [PNAD Contínua trimestral (tabela 4099, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/4099/metadados) | IBGE | Unemployment and labor underutilization rates for people aged 14 or older. | Quarterly, according to the table metadata. | API, JSON | not declared on the page | 2026-12-18 |

### Retail and trade

Retail sales, consumer inflation and the structure of trade in Brazil.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Pesquisa Mensal de Comércio, PMC (tabela 8880, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/8880/metadados) | IBGE | Index and change of nominal revenue and sales volume in retail trade, 2022 base equal to 100. | Monthly, from January 2000 to October 2026, according to the metadata. | API, JSON | not declared on the page | 2026-12-18 |
| [IPCA (tabela 7060, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/7060/metadados) | IBGE | Monthly and cumulative change and weight of the IPCA for the general index, groups, subgroups, items and subitems. | Monthly, from January 2020 to November 2026, according to the metadata. | API, JSON | not declared on the page | 2026-12-18 |
| [Cadastro Central de Empresas (tabelas via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados) | IBGE | About 40 tables on companies, local units, employment and wages by CNAE, size and municipality. | Varies by table; several are marked as series ended in 2021. | API, JSON | not declared on the page | 2026-12-18 |
| [Pesquisa Anual de Comércio (PAC)](https://www.ibge.gov.br/estatisticas/economicas/comercio/9075-pesquisa-anual-de-comercio.html) | IBGE | Structure of wholesale, retail and vehicle trade: companies, employees, wages and revenue. | annual; the edition with 2024 data was released on SIDRA on 2026-07-29 | dashboard, CSV, XLSX, ODS, API | [not stated on the page; the IBGE portal terms of use grant no license for the data](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |

### Real estate and construction

Construction costs, the construction industry and housing credit.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [SINAPI - Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil (relatórios mensais)](https://www.caixa.gov.br/poder-publico/modernizacao-gestao/sinapi/Paginas/default.aspx) | CAIXA e IBGE | Construction input prices and service composition costs by state, plus technical notebooks and methodology. | Monthly, as stated on the page (monthly report releases). | XLSX, PDF, ZIP | não declarada na página | 2026-12-18 |
| [SIDRA IBGE, tabela 2296: custo médio por m² e variações (SINAPI)](https://sidra.ibge.gov.br/tabela/2296) | IBGE | Average construction cost per square meter in current currency and percentage changes in the month, the year and twelve months. | not stated on the page | XLSX, CSV | não declarada na página | 2026-12-18 |
| [Informações do Mercado Imobiliário (crédito imobiliário)](https://dadosabertos.bcb.gov.br/dataset?q=imobili%C3%A1rio) | Banco Central do Brasil | Real estate market reports and housing credit series of the national financial system. | Monthly, updated on the last business day of the month, with data after 60 days (dataset description). | API, CSV, JSON | [ODbL, as declared on dataset pages of the portal (checked on the Selic dataset); confirm on each dataset.](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic) | 2026-12-18 |
| [Pesquisa Anual da Indústria da Construção (PAIC)](https://sidra.ibge.gov.br/pesquisa/paic/tabelas) | IBGE | Companies, employees, wages and value of works in the construction industry. | annual; the edition with 2024 data was released on SIDRA on 2026-06-10 | dashboard, CSV, XLSX, ODS, API | [not stated on the page; the IBGE portal terms of use grant no license for the data](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |

### Finance and insurance

Interest rates, market expectations, credit, capital markets, insurance and government bonds.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos do Banco Central (séries do SGS, câmbio, Selic, taxas de juros por instituição, SCR, Pix)](https://dadosabertos.bcb.gov.br/) | Banco Central do Brasil | SGS time series, Selic, exchange rate, credit, interest rates by financial institution, SCR and Pix statistics. | Varies by dataset; for example, Selic declares daily periodicity. | API, CSV, JSON, PDF, ZIP | [ODbL (Open Data Commons Open Database License), declared on the dataset page.](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic) | 2026-12-18 |
| [API Olinda Expectativas de Mercado (Relatório Focus)](https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/documentacao) | Banco Central do Brasil | Market expectations for economic indicators, basis of the Focus Report, through an OData service. | not stated on the page | API | não declarada na página | 2026-12-18 |
| [Portal de Dados Abertos da CVM](https://dados.cvm.gov.br/) | CVM | Register of regulated entities, listed companies (ITR, DFP), funds, public offerings and sanctioning proceedings. | Varies by dataset; the financial statements dataset declares weekly updates. | CSV, ZIP | [Free use citing the source (CVM Open Data Portal); datasets show ODbL in their metadata.](https://dados.cvm.gov.br/about) | 2026-12-18 |
| [SES, Sistema de Estatísticas da SUSEP](https://www2.susep.gov.br/menuestatistica/SES/principal.aspx) | SUSEP | Statistics on insurance, open pension plans, capitalization and reinsurance, taken from forms sent by companies. | not stated on the page | dashboard | não declarada na página | 2026-12-18 |
| [Tesouro Transparente, dados abertos (Tesouro Direto e finanças públicas)](https://www.tesourotransparente.gov.br/ckan/dataset) | Tesouro Nacional | 91 datasets, including Tesouro Direto rates, operations and stock, public debt and budget execution. | Varies by dataset; Tesouro Direto bond rates declare daily updates. | CSV, PDF, ZIP, API | [ODbL (Open Data Commons) on 86 of 91 datasets; some use Creative Commons or an unspecified license.](https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto) | 2026-12-18 |

### Education

School and higher education censuses, Enem, education indicators and graduate studies.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Microdados do Inep (Censo Escolar, Censo da Educação Superior, Enem)](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados) | Inep | Microdata from the School Census, the Higher Education Census and Enem, the lowest level of disaggregation of collected data. | not stated on the page | ZIP | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados) | 2026-12-18 |
| [Inep Data (painéis de BI)](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/inep-data) | Inep | Inep BI dashboards, such as School Census and Higher Education Census statistics, Enem and Saeb dashboards and PNE monitoring. | not stated on the page | dashboard | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/inep-data) | 2026-12-18 |
| [Portal de Dados Abertos da Capes](https://dadosabertos.capes.gov.br/) | Capes | Datasets on access to the Periodicals Portal, stricto sensu graduate evaluation, scholarships and grants, and Capes management. | not stated on the page | CSV, XLSX, PDF, API | not declared on the page | 2026-12-18 |
| [Dados Abertos do FNDE](https://www.gov.br/fnde/pt-br/acesso-a-informacao/dados-abertos) | FNDE | FNDE Open Data Plan; the datasets are in Dados Abertos do FNDE on the dados.gov.br portal. | The plan is updated every two years; dataset frequency is not stated on the page. | PDF | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/fnde/pt-br/acesso-a-informacao/dados-abertos) | 2026-12-18 |

### Food and restaurants

Household food consumption and spending, food prices, eating habits and health regulation.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Pesquisa de Orçamentos Familiares (POF), arquivos de download](https://ftp.ibge.gov.br/Orcamentos_Familiares/) | IBGE | Microdata and first-results folders for POF 2024 to 2025 and earlier editions since 1987 and 1988, a base for food spending and consumption. | not stated on the page | varies by file | [Server statement: all files available here are public; no specific license declared](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Preços Agropecuários e Cesta Básica](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios) | CONAB | Price survey of more than 112 agricultural products, market, input and PGPM price queries, and a monthly basket-of-staples analysis for the capitals. | The page states no general update cycle; basket analyses appear month by month, the latest for November 2026 published on 09/12/2026 | dashboard, PDF | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios) | 2026-12-18 |
| [PROHORT, hortigranjeiros nas Ceasas](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort) | CONAB | Wholesale data for fruit and vegetables in the Ceasas, daily prices, horticultural bulletins and a diagnosis of the Ceasas. | The page offers daily price queries; no formal update cycle stated on the page | dashboard, PDF | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort) | 2026-12-18 |
| [Vigitel, Vigilância de Fatores de Risco por Inquérito Telefônico](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel) | Ministério da Saúde | Estimates for the capitals and the Federal District on diet, nutritional status, physical activity, smoking and alcohol, in 17 editions from 2006 to 2024. | not stated on the page | PDF | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel) | 2026-12-18 |
| [Dados Abertos da Anvisa](https://www.gov.br/anvisa/pt-br/acessoainformacao/dadosabertos) | ANVISA | Anvisa data and databases for download in editable formats and a portal of dynamic analytic dashboards on management and core regulatory areas. | not stated on the page | dashboard | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/anvisa/pt-br/acessoainformacao/dadosabertos) | 2026-12-18 |

### Tourism

Tourist arrivals, flights and passengers and accommodation services.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Dados Abertos do Ministério do Turismo](https://dados.turismo.gov.br/dataset/) | Ministério do Turismo | Catalog with international tourist arrivals since 1989 and registers of tourism service providers (agencies, guides, rental firms, campsites). | not stated on the page | CSV, XLS, XLSX | [Open Data Commons Open Database License (ODbL), declared on the International Tourist Arrivals dataset](https://dados.turismo.gov.br/dataset/chegada-de-turistas-internacionais) | 2026-12-18 |
| [Dados Abertos da ANAC, voos e operações aéreas](https://sistemas.anac.gov.br/dadosabertos/) | ANAC | Open data directory with Active Regular Flights, air transport statistics, delay and cancellation percentages, slots and flight hours. | not stated on the page | CSV, JSON | not declared on the page | 2026-12-18 |
| [Comércio e Serviços (hospedagem e serviços), arquivos de download](https://ftp.ibge.gov.br/Comercio_e_Servicos/) | IBGE | Monthly trade survey, annual surveys and folders for Accommodation Means, Accommodation Services and the Monthly Services Survey, with methodological notes and fascicles. | The readme states a monthly cycle only for the trade survey; for services not stated on the page | varies by file | [Server statement: all files available here are public; no specific license declared](https://ftp.ibge.gov.br/) | 2026-12-18 |

### Agribusiness

Crop and livestock output by municipality, harvests, the Agricultural Census and weather data.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Produção Agrícola Municipal (PAM) e Levantamento Sistemático da Produção Agrícola (LSPA)](https://ftp.ibge.gov.br/Producao_Agricola/) | IBGE | PAM gives planted area, quantity, yield and value by municipality; LSPA gives crop forecasts and monitoring for Brazil and states. | Readme states PAM is annual and LSPA is monthly | XLS | [Server statement: all files available here are public; no specific license declared](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Pesquisa da Pecuária Municipal (PPM) e pesquisas trimestrais](https://ftp.ibge.gov.br/Producao_Pecuaria/) | IBGE | Herd sizes and production of milk, honey, wool and eggs by municipality, plus quarterly slaughter, milk, leather and egg surveys. | Readme states the PPM is annual | PDF, TXT | [Server statement: all files available here are public; no specific license declared](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Censo Agropecuário, arquivos de download](https://ftp.ibge.gov.br/Censo_Agropecuario/) | IBGE | Results of the 1995 and 1996, 2006 and 2017 Agricultural Censuses. | not stated on the page | varies by file | [Server statement: all files available here are public; no specific license declared](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Acompanhamento da Safra Brasileira](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/safras) | CONAB | Crop surveys and bulletins for grains, fibers, coffee and sugarcane, with data tables and a release calendar. | Grains and fibers monthly; coffee and sugarcane every four months | PDF | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/safras) | 2026-12-18 |
| [Dados históricos de estações automáticas](https://portal.inmet.gov.br/dadoshistoricos) | INMET | Historical weather data from automatic stations from 2000 to 2026, plus links to agroclimatological bulletins and Sisdagro. | One package per year, released once a year | ZIP | not declared on the page | 2026-12-18 |

### Vehicles and traffic

Vehicle fleet, accidents on federal highways and land transport.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Frota de veículos (SENATRAN)](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-Senatran/frota-de-veiculos-2026) | SENATRAN, Ministério dos Transportes | National fleet by state, municipality and vehicle type, with cuts by fuel, brand, year of manufacture and others. | not stated on the page | XLSX | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-Senatran/frota-de-veiculos-2026) | 2026-12-18 |
| [Dados abertos da PRF (acidentes em rodovias federais)](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf) | PRF | Federal highway crashes by occurrence and by person, in yearly files. | Monthly, as stated on the page. | CSV | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf) | 2026-12-18 |
| [Portal de Dados Abertos da ANTT](https://dados.antt.gov.br/) | ANTT | Datasets on cargo, railways, highways, passengers, inspection and ombudsman. | not stated on the page | CSV, JSON, PDF | [Creative Commons Attribution, shown as the license filter of the datasets (version not stated).](https://dados.antt.gov.br/dataset/) | 2026-12-18 |

### Energy

Electricity generation, consumption and tariffs and fuel prices.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos da ANEEL](https://dadosabertos.aneel.gov.br/) | ANEEL | Distributor tariffs, generation, transmission (SIGA, SIGET) and sector ombudsman data. | Varies by dataset; the tariffs dataset declares weekly updates. | CSV, XML, PDF, API, Parquet | [ODbL (Open Data Commons Open Database License), declared on the dataset page.](https://dadosabertos.aneel.gov.br/dataset/tarifas-distribuidoras-energia-eletrica) | 2026-12-18 |
| [Portal de Dados Abertos do ONS](https://dados.ons.org.br/) | ONS | Historical electricity sector data: load, generation, reservoirs, transmission, interchange and reliability. | not stated on the page | CSV, JSON, PDF, Parquet | [Creative Commons Attribution, declared on the Energy Load dataset page.](https://dados.ons.org.br/dataset/carga-energia) | 2026-12-18 |
| [Dados abertos da ANP, série histórica de preços de combustíveis e GLP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) | ANP | Retail prices of automotive fuels and LPG P13 from the weekly survey, with historical series; the index also lists sales and production. | Weekly survey; the page shows an update on 11/12/2026. | CSV | [site footer: content under CC BY-ND 3.0, with no specific license for the data on this page](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) | 2026-12-18 |
| [EPE, publicações e dados abertos (Balanço Energético Nacional, anuários, PDE)](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes) | EPE | National Energy Balance, Electric Energy Statistical Yearbook, Ten-Year Expansion Plan, databases and interactive tools. | not stated on the page | dashboard | [Creative Commons Attribution 4.0 International (CC BY 4.0), declared in the site footer.](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes) | 2026-12-18 |

### Telecom and technology

Internet and phone access, technology use by households and companies.

| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |
|---|---|---|---|---|---|---|
| [Painéis de Dados e Dados Abertos da Anatel](https://informacoes.anatel.gov.br/paineis/) | Anatel | Sector data dashboards and an open data plan with bases such as economic indicators, quality and licensing, published on dados.gov.br. | Open data plan in force from June 2025 to June 2027; update cycle of the bases not stated on the page | dashboard | not declared on the page | 2026-12-18 |
| [TIC Domicílios](https://cetic.br/pt/pesquisa/domicilios/) | Cetic.br, NIC.br | Indicators on household and individual access to and use of the internet and computers, with tables, publications and microdata. | Conducted annually since 2005 | ODS, XLSX | [Attribution 4.0 International (CC BY 4.0)](https://cetic.br/pt/pesquisa/domicilios/microdados/) | 2026-12-18 |
| [TIC Empresas](https://cetic.br/pt/pesquisa/empresas/) | Cetic.br, NIC.br | Adoption of information and communication technologies in firms with 10 or more employees, with tables, microdata and publications. | Annual, except from 2015 to 2023, when it ran every two years | not checked | not declared on the page | 2026-12-18 |
| [PNAD Contínua, acesso à internet e à televisão e posse de telefone móvel celular](https://sidra.ibge.gov.br/) | IBGE | Households and people with internet access, device used, purpose of use and mobile phone ownership, by state. | annual; the edition with 2025 data was released on SIDRA on 2026-07-02 | dashboard, CSV, XLSX, ODS, API | [not stated on the page; the IBGE portal terms of use grant no license for the data](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
<!-- END:niches -->

## Evaluated and left out

Sources that were researched but did not make the list, with the reason:
paid access, discontinued, closed, not official, or a page that did not
open on the check date.

<!-- BEGIN:excluded -->
| Source | Why it is not in the list |
|---|---|
| [Mapa de Empresas do governo federal](https://www.gov.br/empresas-e-negocios/pt-br/mapa-de-empresas) | official page did not open during the check (required human verification) |
| [CONFAZ, dados de ICMS](https://www.confaz.fazenda.gov.br/) | the official page opened but declares no ICMS open data, only legal acts |
| [e-MEC (cadastro de instituições e cursos) e dadosabertos.mec.gov.br](https://dadosabertos.mec.gov.br/) | official page did not open during verification |
| [STF Transparência e Corte Aberta (estatísticas do STF)](https://transparencia.stf.jus.br/) | official page did not open during verification |
| [CFM estatísticas de médicos](https://portal.cfm.org.br/crm-estatisticas/) | official page did not open during verification (the tested URL returned page not found) |
| [FipeZap, índice de preços de imóveis (Fipe)](https://www.fipe.org.br/pt-br/indices/fipezap/) | Private entity; the page only shows all rights reserved, with no open publication or reuse terms found. |
| [Tabela Fipe de veículos](https://www.fipe.org.br/pt-br/indices/veiculos/) | Free public lookup model by model, but the page states there is no file download and shows no reuse terms. |
| [ANFAVEA, estatísticas](https://www.anfavea.com.br/estatisticas) | Official page did not open during the check (error 406); private entity with no confirmed free publication. |
| [Secovi-SP, pesquisa do mercado imobiliário](https://www.secovi.com.br/) | Private entity; the research page did not open during the check and free publication was not confirmed. |
| [CBIC, banco de dados](https://cbic.org.br/inovacao/banco-de-dados/) | Official page did not open during the check (error 404); private entity with no confirmed open access. |
| [B3, market data e índices](https://www.b3.com.br/pt_br/market-data-e-indices/) | Private entity; the page opened but does not declare free public data or reuse terms. |
| [Ministério das Cidades, dados abertos](https://dados.gov.br/dados/organizacoes/visualizar/ministerio-das-cidades) | Official page depends on JavaScript and showed no content during the check. |
| [MAPA Dados Abertos e AGROSTAT](https://indicadores.agricultura.gov.br/agrostat/index.htm) | official page did not open during the check |
| [Embratur dados abertos](https://dados.embratur.com.br) | official page did not open during the check |
| [Cadastur](https://cadastur.turismo.gov.br/) | official page did not open during the check (only the title loaded, no content); provider registers appear on the Ministry of Tourism open data portal |
| [Registro.br estatísticas de domínios](https://registro.br/estatisticas/) | official page did not open during the check (content did not load) |
| [Ministério do Turismo, Dados e Fatos](https://www.gov.br/turismo/pt-br/assuntos/dados-e-fatos) | official page did not open during the check (401 error) |
<!-- END:excluded -->

## FAQ

**What counts as an official source in this list?**
A government body, a regulator, the judiciary, a public research
institute or a body created by law that publishes the data on its own
website. Private publishers enter only when the publication is public
and free, and the row says so.

**Can I republish the data in my own content?**
It depends on the source. Where the page declares a license (for
example CC BY 4.0 or the open license of dados.gov.br), follow its terms.
Where it declares none, quoting a figure with the source is the safe use;
republishing whole tables needs a reading of the source's terms.

**Why is the update frequency sometimes "not stated on the page"?**
Because this list records the frequency the source declares. Where the
page does not declare it, the list does not guess it.

**Does citing an official source make a page rank or get cited by AI?**
No source guarantees a ranking or a citation. A figure with a named
official source, period and link makes the claim verifiable, which is
what a careful reader and an AI assistant look for.

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- Each source was opened on its official website on the check date.
  Portals change address, merge or go offline, and a link may break
  after that date.
- The update frequency is the one the source declares. Some surveys are
  published later than announced.
- The license column copies what the page states. Where the page states
  nothing, the list says so and does not infer a license.
- The list is not exhaustive. Each niche has the sources most useful for
  content, not every dataset the body publishes.
- State and municipal sources are out of this version, except where a
  federal portal gathers them.

## Method

1. For each niche, the official bodies that publish data on it were
   listed: IBGE, ministries, regulators, the judiciary, public research
   institutes and bodies created by law.
2. Each source was opened on its official website on 2026-12-18. What it
   publishes, the declared update frequency, the formats offered and the
   license or terms of use were read on that page or on the body's terms
   page, which is linked when it exists.
3. Blogs, news sites and agency sites were not used as the source of any
   row.
4. Anything that was paid, discontinued, closed, not official or did not
   open was moved to [Evaluated and left out](#evaluated-and-left-out)
   with the reason.

Last check: 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/fontes.json`](data/fontes.json) | Single source of the list: niches, sources and what was left out, in Portuguese, English and Spanish |
| [`data/fontes.csv`](data/fontes.csv) | One row per source, generated from the JSON, for spreadsheets |
| [`scripts/build.py`](scripts/build.py) | Validates the JSON and generates the CSV and the tables of the three READMEs. Python standard library only |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the CSV or the READMEs are out of date.

## Learn more

These pages are written in Brazilian Portuguese.

- [Information gain em SEO e a patente do Google](https://lucasferraz.com/blog/information-gain-em-seo/) (article, Lucas Ferraz): what Google's information gain patent proves and does not prove, and a method to apply it to content.
- [Schema Dataset para publicar dados abertos citáveis](https://lucasferraz.com/blog/schema-dataset-e-dados-abertos/) (article, Lucas Ferraz): how to mark up open data with schema.org Dataset, license and coverage so it can be found and cited.
- [Tipos de fonte nas respostas de IA a pequenas empresas no Brasil](https://lucasferraz.com/estudos/tipos-de-fonte-nas-respostas-de-ia/) (study, Lucas Ferraz): which types of sources five AI systems cite when answering about small businesses in Brazil, with method and data.
- [O que é E-E-A-T?](https://lucasferrazseo.com/glossario/e-e-a-t/) (glossary entry, Lucas Ferraz SEO): experience, expertise, authoritativeness and trust, and how to show them on a website.
- [Marketing digital por segmento](https://lucasferrazseo.com/segmentos/) (Lucas Ferraz SEO): pages by business segment, such as lawyers, doctors and psychologists, on Google search and AI answers.

## Related repositories

Other open source repositories by the same author:

- [seo-geo-studies](https://github.com/LucasFerrazSEO/seo-geo-studies): open SEO and GEO studies from Brazil with CSV data, variable dictionaries and protocols, an example of publishing data with method and license.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): curated list of primary sources on Generative Engine Optimization, from AI crawler documentation to papers.
- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): advertising rules of Brazilian regulated sectors, for content in health, finance and other regulated niches.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian businesses and publishers: clinics, law and accounting firms, real estate, news portals and blogs.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Brazilian business directories for local SEO and NAP citations.

## Contributing

Corrections, broken links, new official sources and changes of license
or frequency are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the
criteria and the format.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV and JSON) is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). The data of each source belongs to the body
that publishes it and follows its own license or terms of use.
