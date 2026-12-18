[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# dados-abertos-por-nicho

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/actions/workflows/validate.yml)

Lista curada das **fontes oficiais de dados abertos no Brasil, por
nicho**, para quem escreve conteúdo, trabalha com SEO e precisa de um
número com fonte. Para cada nicho (fontes gerais, saúde, direito e justiça, contabilidade e tributos, trabalho e emprego, varejo e comércio, imóveis e construção, finanças e seguros, educação, alimentação e restaurantes, turismo, agro, veículos e trânsito, energia, telecom e tecnologia) ela traz a fonte oficial,
o órgão que publica, o que publica, a frequência de atualização que a
própria fonte declara, os formatos oferecidos (painel, CSV, API e
outros), a licença ou os termos de uso, o link e a data da conferência.
Fontes pagas, descontinuadas, fechadas ou não oficiais aparecem à parte,
com o motivo.

Criada e mantida por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo rápido

| | |
|---|---|
| O que é | Lista curada das fontes oficiais de dados abertos no Brasil, agrupadas por nicho, cada uma conferida no site da própria fonte |
| Para quem é | Redatores, profissionais de SEO e GEO, jornalistas, agências e empresas que publicam números sobre um mercado brasileiro |
| Problema que resolve | Achar, para um nicho, o órgão oficial que publica o número, se ele está atualizado, em que formato vem e se pode ser reutilizado |
| O que inclui | 15 nichos, 65 fontes com órgão, conteúdo, frequência de atualização, formatos, licença ou termos, link e data da conferência, 17 fontes avaliadas e deixadas de fora com o motivo, e o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | Busca do Google, AI Overviews, AI Mode, ChatGPT, Gemini, Perplexity, Claude |
| Limitações | Portais mudam de endereço, licenças mudam e a frequência é a que a fonte declara. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT. O dado de cada fonte segue a licença ou os termos dela |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO com sede em Belo Horizonte, que atende empresas em todo o Brasil e brasileiros com negócio em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `ibge-sidra` ou `tabnet-datasus` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Fontes por nicho](#fontes-por-nicho)
- [Como usar uma fonte no conteúdo](#como-usar-uma-fonte-no-conteúdo)
- [Nichos](#nichos)
- [Avaliadas e deixadas de fora](#avaliadas-e-deixadas-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos dos arquivos](#formatos-dos-arquivos)
- [Saiba mais](#saiba-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Fontes por nicho

<!-- BEGIN:overview -->
| Nicho | Fontes | Formatos oferecidos |
|---|---|---|
| [Geral (transversal)](#geral-transversal) | 8 | painel, CSV, XLSX, ODS, JSON, API, PDF, ZIP |
| [Saúde](#saúde) | 5 | painel, CSV, ODS, API, PDF |
| [Direito e justiça](#direito-e-justiça) | 3 | painel, API, PDF |
| [Contabilidade e tributos](#contabilidade-e-tributos) | 4 | painel, CSV, API, PDF, ZIP |
| [Trabalho e emprego](#trabalho-e-emprego) | 4 | painel, XLSX, JSON, API, PDF, ZIP, TXT |
| [Varejo e comércio](#varejo-e-comércio) | 4 | painel, CSV, XLSX, ODS, JSON, API |
| [Imóveis e construção](#imóveis-e-construção) | 4 | painel, CSV, XLSX, ODS, JSON, API, PDF, ZIP |
| [Finanças e seguros](#finanças-e-seguros) | 5 | painel, CSV, JSON, API, PDF, ZIP |
| [Educação](#educação) | 4 | painel, CSV, XLSX, API, PDF, ZIP |
| [Alimentação e restaurantes](#alimentação-e-restaurantes) | 5 | painel, PDF |
| [Turismo](#turismo) | 3 | CSV, XLSX, XLS, JSON |
| [Agro](#agro) | 5 | XLS, PDF, ZIP, TXT |
| [Veículos e trânsito](#veículos-e-trânsito) | 3 | CSV, XLSX, JSON, PDF |
| [Energia](#energia) | 4 | painel, CSV, JSON, API, XML, PDF, Parquet |
| [Telecom e tecnologia](#telecom-e-tecnologia) | 4 | painel, CSV, XLSX, ODS, API |
<!-- END:overview -->

## Como usar uma fonte no conteúdo

1. Escolha o nicho na [tabela](#fontes-por-nicho) e abra a fonte pela
   seção dele. Comece pelo órgão mais específico (o regulador do setor) e
   use as fontes gerais (IBGE, dados.gov.br) para dar contexto.
2. Tire o número da própria fonte, não da notícia ou do blog que o citou,
   e anote o período de referência do dado, que costuma ser anterior à
   data de publicação.
3. Cite no texto o órgão, o nome da pesquisa ou da base, o período de
   referência e o link. Uma frase como "segundo a PNAD Contínua do IBGE
   do 2º trimestre de 2026" pode ser conferida pelo leitor e por um
   assistente de IA.
4. Leia a licença ou os termos de uso na coluna de mesmo nome antes de
   republicar uma tabela ou um gráfico. Quando a página não declara
   licença, cite o número com a fonte e não apresente a base como sua.
5. Anote a data em que conferiu o número e revise a peça quando a fonte
   atualizar, na frequência que a tabela mostra.

## Nichos

<!-- BEGIN:niches -->
### Geral (transversal)

Fontes que servem a qualquer nicho: estatísticas do IBGE, o catálogo federal de dados abertos, séries do Ipea e do Banco Central e o cadastro de empresas.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [SIDRA, Sistema IBGE de Recuperação Automática](https://sidra.ibge.gov.br/) | IBGE | Tabelas de todas as pesquisas do IBGE (PNAD Contínua, IPCA, PMC, PMS, PAM, Censo e outras), por Brasil, estado e município. | varia por pesquisa; a página inicial mostra a data de cada divulgação | painel, CSV, XLSX, ODS, API | [não declarada na página; o Termo de Uso do portal do IBGE não traz licença para os dados](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
| [Cidades@](https://cidades.ibge.gov.br/) | IBGE | Painel com indicadores do IBGE e de outros órgãos para cada um dos 5.571 municípios e para os estados. | não informada na página | painel | [não declarada na página; o Termo de Uso do portal do IBGE não traz licença para os dados](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
| [Portal Brasileiro de Dados Abertos (dados.gov.br)](https://dados.gov.br/dados/conjuntos-dados) | Governo Federal (CGU) | Catálogo federal com 19.795 conjuntos de dados na conferência, com filtro por tema, órgão, formato, periodicidade e licença. | declarada em cada conjunto de dados | varia por arquivo | declarada em cada conjunto de dados | 2026-12-18 |
| [Ipeadata](https://www.ipeadata.gov.br/) | Ipea | Séries macroeconômicas, financeiras, regionais e sociais de várias fontes oficiais reunidas pelo Ipea, com API e pacotes para R e Python. | varia por série | painel, API | [uso público; reprodução permitida em tabelas, gráficos, mapas e textos desde que o Ipeadata seja citado](https://www.ipeadata.gov.br/) | 2026-12-18 |
| [API de dados agregados do IBGE (SIDRA)](https://servicodados.ibge.gov.br/api/v3/agregados) | IBGE | Catálogo e metadados das tabelas estatísticas do IBGE agrupadas por pesquisa, como Cadastro Central de Empresas e Censo Agropecuário. | Varia por tabela e é declarada nos metadados de cada uma (por exemplo mensal ou trimestral). | API, JSON | não declarada na página | 2026-12-18 |
| [Downloads de estatísticas do IBGE (FTP)](https://ftp.ibge.gov.br/) | IBGE | Arquivos de pesquisas e censos do IBGE em pastas por tema, como Contas Nacionais, Trabalho e Rendimento e Cadastro de Empresas. | não informada na página | varia por arquivo | [A página declara apenas que todos os arquivos disponíveis são públicos; não há licença nomeada.](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Dados abertos do CNPJ (Receita Federal)](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/cadastros) | Receita Federal | Dados cadastrais do CNPJ, além de CAFIR e CNO, listados na seção Cadastros dos dados abertos da Receita. | não informada na página | não conferido | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/cadastros) | 2026-12-18 |
| [Portal de Dados Abertos do Banco Central](https://dadosabertos.bcb.gov.br/dataset) | Banco Central do Brasil | Mais de 4 mil conjuntos sobre economia e finanças, como juros, crédito, câmbio e estatísticas do Pix. | Varia por conjunto: a página cita séries diárias e mensais. | CSV, JSON, API, PDF, ZIP | [A listagem mostra a maioria dos conjuntos sob Open Data Commons ODbL; um conjunto sem licença especificada.](https://dadosabertos.bcb.gov.br/dataset) | 2026-12-18 |

### Saúde

Estabelecimentos, produção do SUS, mortalidade, nascimentos, saúde suplementar e produtos regulados pela Anvisa.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos do SUS (OpenDataSUS)](https://dadosabertos.saude.gov.br/) | Ministério da Saúde | Conjuntos de dados de saúde por tema, como arboviroses, assistência à saúde, atenção primária e assistência farmacêutica. | não informada na página | API | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://dadosabertos.saude.gov.br/) | 2026-12-18 |
| [TabNet (informações de saúde do DATASUS)](https://datasus.saude.gov.br/informacoes-de-saude-tabnet/) | DATASUS / Ministério da Saúde | Índice de tabulações de saúde por seção: indicadores, assistência, epidemiologia e morbidade, rede assistencial, estatísticas vitais, demografia e inquéritos. | não informada na página | painel | não declarada na página | 2026-12-18 |
| [Cadastro Nacional de Estabelecimentos de Saúde (CNES)](https://cnes.datasus.gov.br/) | DATASUS / Ministério da Saúde | Consulta de estabelecimentos e profissionais de saúde, além de menu de downloads com base de dados, aplicativos e documentação. | não informada na página | painel | não declarada na página | 2026-12-18 |
| [Dados Abertos da ANS (saúde suplementar)](https://dadosabertos.ans.gov.br/FTP/PDA/) | ANS | Diretório de conjuntos da saúde suplementar, como beneficiários, demonstrações contábeis, demandas dos consumidores, características de produtos e cadernos de informação. | não informada na página | CSV, ODS | não declarada na página | 2026-12-18 |
| [Dados Abertos da Anvisa](http://dados.anvisa.gov.br/dados/) | Anvisa | Bases de medicamentos, alimentos, cosméticos, saneantes, produtos para saúde, tabaco, agrotóxicos, hemovigilância, tecnovigilância e notificações. | não informada na página | CSV, PDF | não declarada na página | 2026-12-18 |

### Direito e justiça

Estatísticas do Judiciário publicadas pelo CNJ: volume de processos, tempo de tramitação e dados por tribunal.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Justiça em Números](https://www.cnj.jus.br/pesquisas-judiciarias/justica-em-numeros/) | CNJ | Relatório com as estatísticas oficiais do Poder Judiciário: estrutura, litigiosidade e indicadores dos tribunais, com painel e base de dados para download. | Anual, desde 2004, segundo a página. | PDF, painel | não declarada na página | 2026-12-18 |
| [API Pública do Datajud](https://datajud-wiki.cnj.jus.br/api-publica/) | CNJ | Metadados de capas e movimentações de processos públicos dos tribunais brasileiros, vindos da Base Nacional de Dados do Poder Judiciário. | não informada na página | API | [Termo de Uso próprio: uso apenas legal e não comercial, sem vender nem explorar comercialmente a API ou dados derivados, e sem garantia de precisão do CNJ.](https://datajud-wiki.cnj.jus.br/api-publica/termo-uso) | 2026-12-18 |
| [Painéis CNJ (Painel de Estatísticas do Poder Judiciário)](https://www.cnj.jus.br/pesquisas-judiciarias/paineis-cnj/) | CNJ | Painéis com estatísticas dos tribunais por município, classe e assunto, grandes litigantes, metas nacionais, despesas, pessoal e arrecadações. | O Painel de Estatísticas declara atualização mensal. | painel, API | não declarada na página | 2026-12-18 |

### Contabilidade e tributos

Arrecadação federal, declarações de imposto de renda, contas públicas e transferências.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Arrecadação e ReceitaData (Receita Federal)](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/arrecadacao) | Receita Federal | Resultados da arrecadação federal e repasses, com série histórica e painéis no ReceitaData. | não informada na página | painel | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/arrecadacao) | 2026-12-18 |
| [Grandes Números do IRPF](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/grandes-numeros-do-irpf) | Receita Federal | Dados agregados das declarações do Imposto de Renda da Pessoa Física por ano-calendário. | não informada na página | não conferido | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/grandes-numeros-do-irpf) | 2026-12-18 |
| [Portal da Transparência: download de dados](https://portaldatransparencia.gov.br/download-de-dados) | CGU | Bases do Portal da Transparência em formato aberto, como benefícios sociais, cartões, favorecidos e despesas. | Declarada por arquivo na própria tabela da página, por exemplo mensal. | CSV | não declarada na página | 2026-12-18 |
| [Tesouro Transparente (dados abertos CKAN)](https://www.tesourotransparente.gov.br/) | Tesouro Nacional | Estatísticas fiscais, execução orçamentária, dívida pública federal, estados e municípios e catálogo de dados abertos. | não informada na página | CSV, PDF, ZIP, API | não declarada na página | 2026-12-18 |

### Trabalho e emprego

Emprego formal, admissões e desligamentos, salários e o mercado de trabalho medido pelo IBGE.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Novo CAGED](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged) | MTE | Admissões, desligamentos e saldo do emprego formal, com resumo, tabelas e painel mensal. | não informada na página | painel, XLSX, PDF | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged) | 2026-12-18 |
| [RAIS](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/rais) | MTE | Vínculos formais anuais: apresentação, sumário executivo, tabelas, painel e acesso aos microdados da edição RAIS 2025. | não informada na página | painel, XLSX, PDF, ZIP | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/rais) | 2026-12-18 |
| [Microdados RAIS e CAGED (PDET)](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/microdados-rais-e-caged) | MTE | Microdados não identificados do CAGED Estatístico, da RAIS (estabelecimento e trabalhador) e do Novo CAGED, por FTP. | não informada na página | TXT | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/microdados-rais-e-caged) | 2026-12-18 |
| [PNAD Contínua trimestral (tabela 4099, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/4099/metadados) | IBGE | Taxas de desocupação e de subutilização da força de trabalho de pessoas de 14 anos ou mais. | Trimestral, conforme o metadado da tabela. | API, JSON | não declarada na página | 2026-12-18 |

### Varejo e comércio

Vendas do varejo, inflação ao consumidor e a estrutura do comércio no Brasil.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Pesquisa Mensal de Comércio, PMC (tabela 8880, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/8880/metadados) | IBGE | Índice e variação da receita nominal e do volume de vendas no comércio varejista, base 2022 igual a 100. | Mensal, de janeiro de 2000 a outubro de 2026, conforme o metadado. | API, JSON | não declarada na página | 2026-12-18 |
| [IPCA (tabela 7060, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/7060/metadados) | IBGE | Variação mensal, acumulada e peso do IPCA para índice geral, grupos, subgrupos, itens e subitens. | Mensal, de janeiro de 2020 a novembro de 2026, conforme o metadado. | API, JSON | não declarada na página | 2026-12-18 |
| [Cadastro Central de Empresas (tabelas via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados) | IBGE | Cerca de 40 tabelas de empresas, unidades locais, ocupação e salários por CNAE, porte e município. | Varia por tabela; várias constam como séries encerradas em 2021. | API, JSON | não declarada na página | 2026-12-18 |
| [Pesquisa Anual de Comércio (PAC)](https://www.ibge.gov.br/estatisticas/economicas/comercio/9075-pesquisa-anual-de-comercio.html) | IBGE | Estrutura do comércio atacadista, varejista e de veículos: empresas, pessoal ocupado, salários e receita. | anual; a edição com dados de 2024 saiu no SIDRA em 29/07/2026 | painel, CSV, XLSX, ODS, API | [não declarada na página; o Termo de Uso do portal do IBGE não traz licença para os dados](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |

### Imóveis e construção

Custo da construção, indústria da construção e crédito imobiliário.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [SINAPI - Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil (relatórios mensais)](https://www.caixa.gov.br/poder-publico/modernizacao-gestao/sinapi/Paginas/default.aspx) | CAIXA e IBGE | Preços de insumos e custos de composições da construção civil por UF, mais cadernos técnicos e metodologia. | Mensal, conforme a página (divulgações mensais de relatórios). | XLSX, PDF, ZIP | não declarada na página | 2026-12-18 |
| [SIDRA IBGE, tabela 2296: custo médio por m² e variações (SINAPI)](https://sidra.ibge.gov.br/tabela/2296) | IBGE | Custo médio do m² da construção em moeda corrente e variações percentuais no mês, no ano e em doze meses. | não informada na página | XLSX, CSV | não declarada na página | 2026-12-18 |
| [Informações do Mercado Imobiliário (crédito imobiliário)](https://dadosabertos.bcb.gov.br/dataset?q=imobili%C3%A1rio) | Banco Central do Brasil | Relatórios do mercado imobiliário e séries de crédito imobiliário do Sistema Financeiro Nacional. | Mensal, atualizado no último dia útil do mês, com dados após 60 dias (descrição do conjunto). | API, CSV, JSON | [ODbL, conforme declarado nas páginas de conjuntos do portal (conferido no conjunto Selic); confirmar em cada conjunto.](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic) | 2026-12-18 |
| [Pesquisa Anual da Indústria da Construção (PAIC)](https://sidra.ibge.gov.br/pesquisa/paic/tabelas) | IBGE | Empresas, pessoal ocupado, salários e valor das obras da indústria da construção. | anual; a edição com dados de 2024 saiu no SIDRA em 10/06/2026 | painel, CSV, XLSX, ODS, API | [não declarada na página; o Termo de Uso do portal do IBGE não traz licença para os dados](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |

### Finanças e seguros

Juros, expectativas de mercado, crédito, mercado de capitais, seguros e títulos públicos.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos do Banco Central (séries do SGS, câmbio, Selic, taxas de juros por instituição, SCR, Pix)](https://dadosabertos.bcb.gov.br/) | Banco Central do Brasil | Séries temporais do SGS, Selic, câmbio, crédito, taxas de juros por instituição financeira, SCR e estatísticas do Pix. | Varia por conjunto; por exemplo, a Selic declara periodicidade diária. | API, CSV, JSON, PDF, ZIP | [ODbL (Open Data Commons Open Database License), declarada na página do conjunto.](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic) | 2026-12-18 |
| [API Olinda Expectativas de Mercado (Relatório Focus)](https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/documentacao) | Banco Central do Brasil | Expectativas de mercado para indicadores econômicos, base do Relatório Focus, por serviço OData. | não informada na página | API | não declarada na página | 2026-12-18 |
| [Portal de Dados Abertos da CVM](https://dados.cvm.gov.br/) | CVM | Cadastro de regulados, companhias abertas (ITR, DFP), fundos, ofertas públicas e processos sancionadores. | Varia por conjunto; o conjunto de demonstrações financeiras declara atualização semanal. | CSV, ZIP | [Uso gratuito citando a fonte (Portal de Dados Abertos da CVM); conjuntos trazem ODbL no metadado.](https://dados.cvm.gov.br/about) | 2026-12-18 |
| [SES, Sistema de Estatísticas da SUSEP](https://www2.susep.gov.br/menuestatistica/SES/principal.aspx) | SUSEP | Estatísticas de seguros, previdência aberta, capitalização e resseguro, extraídas dos formulários enviados pelas companhias. | não informada na página | painel | não declarada na página | 2026-12-18 |
| [Tesouro Transparente, dados abertos (Tesouro Direto e finanças públicas)](https://www.tesourotransparente.gov.br/ckan/dataset) | Tesouro Nacional | 91 conjuntos, entre eles taxas, operações e estoque do Tesouro Direto, dívida pública e execução orçamentária. | Varia por conjunto; Taxas dos Títulos do Tesouro Direto declara atualização diária. | CSV, PDF, ZIP, API | [ODbL (Open Data Commons) em 86 dos 91 conjuntos; alguns têm Creative Commons ou licença não especificada.](https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto) | 2026-12-18 |

### Educação

Censos escolares e do ensino superior, Enem, indicadores educacionais e pós-graduação.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Microdados do Inep (Censo Escolar, Censo da Educação Superior, Enem)](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados) | Inep | Microdados do Censo Escolar, do Censo da Educação Superior e do Enem, o menor nível de desagregação dos dados coletados. | não informada na página | ZIP | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados) | 2026-12-18 |
| [Inep Data (painéis de BI)](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/inep-data) | Inep | Painéis de BI do Inep, como estatísticas do Censo Escolar e do Censo da Educação Superior, painéis do Enem, Saeb e monitoramento do PNE. | não informada na página | painel | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/inep-data) | 2026-12-18 |
| [Portal de Dados Abertos da Capes](https://dadosabertos.capes.gov.br/) | Capes | Conjuntos sobre acesso ao Portal de Periódicos, avaliação da pós-graduação stricto sensu, bolsas e auxílios e gestão da Capes. | não informada na página | CSV, XLSX, PDF, API | não declarada na página | 2026-12-18 |
| [Dados Abertos do FNDE](https://www.gov.br/fnde/pt-br/acesso-a-informacao/dados-abertos) | FNDE | Plano de Dados Abertos do FNDE; os conjuntos de dados ficam em Dados Abertos do FNDE no portal dados.gov.br. | O plano é atualizado a cada biênio; a frequência dos conjuntos não é informada na página. | PDF | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/fnde/pt-br/acesso-a-informacao/dados-abertos) | 2026-12-18 |

### Alimentação e restaurantes

Consumo e gastos das famílias com alimentação, preços de alimentos, hábitos alimentares e regulação sanitária.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Pesquisa de Orçamentos Familiares (POF), arquivos de download](https://ftp.ibge.gov.br/Orcamentos_Familiares/) | IBGE | Pastas de microdados e primeiros resultados da POF 2024 a 2025 e das edições anteriores desde 1987 e 1988, base para consumo e gasto com alimentação. | não informada na página | varia por arquivo | [Declaração no servidor: todos os arquivos disponíveis são públicos; licença específica não declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Preços Agropecuários e Cesta Básica](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios) | CONAB | Pesquisa de preços de mais de 112 produtos agropecuários, consultas de preços de mercado, insumos e PGPM, e análise mensal da cesta básica nas capitais. | A página não declara periodicidade geral; as análises da cesta básica aparecem mês a mês, a última de novembro de 2026 publicada em 09/12/2026 | painel, PDF | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios) | 2026-12-18 |
| [PROHORT, hortigranjeiros nas Ceasas](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort) | CONAB | Dados de comercialização de frutas e hortaliças nas Ceasas, preços diários, boletins hortigranjeiros e diagnóstico das Ceasas. | A página oferece consulta de preços diários; periodicidade formal não informada na página | painel, PDF | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort) | 2026-12-18 |
| [Vigitel, Vigilância de Fatores de Risco por Inquérito Telefônico](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel) | Ministério da Saúde | Estimativas para as capitais e o Distrito Federal sobre alimentação, estado nutricional, atividade física, tabagismo e álcool, em 17 edições de 2006 a 2024. | não informada na página | PDF | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel) | 2026-12-18 |
| [Dados Abertos da Anvisa](https://www.gov.br/anvisa/pt-br/acessoainformacao/dadosabertos) | ANVISA | Dados e bases da Anvisa para download em formatos editáveis e um portal de painéis dinâmicos de inteligência analítica sobre a área de gestão e a área finalística. | não informada na página | painel | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/anvisa/pt-br/acessoainformacao/dadosabertos) | 2026-12-18 |

### Turismo

Chegadas de turistas, voos e passageiros e os serviços de hospedagem.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Dados Abertos do Ministério do Turismo](https://dados.turismo.gov.br/dataset/) | Ministério do Turismo | Catálogo com chegadas de turistas internacionais desde 1989 e cadastros de prestadores de serviços turísticos (agências, guias, locadoras, acampamentos). | não informada na página | CSV, XLS, XLSX | [Open Data Commons Open Database License (ODbL), declarada no conjunto Chegadas de Turistas Internacionais](https://dados.turismo.gov.br/dataset/chegada-de-turistas-internacionais) | 2026-12-18 |
| [Dados Abertos da ANAC, voos e operações aéreas](https://sistemas.anac.gov.br/dadosabertos/) | ANAC | Diretório de dados abertos com Voo Regular Ativo, dados estatísticos do transporte aéreo, percentuais de atrasos e cancelamentos, slots e horas voadas. | não informada na página | CSV, JSON | não declarada na página | 2026-12-18 |
| [Comércio e Serviços (hospedagem e serviços), arquivos de download](https://ftp.ibge.gov.br/Comercio_e_Servicos/) | IBGE | Pesquisa mensal de comércio, pesquisas anuais e pastas de Meios de Hospedagem, Serviços de Hospedagem e Pesquisa Mensal de Serviços, com notas metodológicas e fascículos. | O leia-me declara periodicidade mensal só para a pesquisa de comércio; para serviços não informada na página | varia por arquivo | [Declaração no servidor: todos os arquivos disponíveis são públicos; licença específica não declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |

### Agro

Produção agrícola e pecuária por município, safras, Censo Agropecuário e dados do clima.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Produção Agrícola Municipal (PAM) e Levantamento Sistemático da Produção Agrícola (LSPA)](https://ftp.ibge.gov.br/Producao_Agricola/) | IBGE | PAM traz área plantada, quantidade, rendimento e valor por município; LSPA traz previsão e acompanhamento de safras para Brasil e UFs. | Leia-me declara PAM anual e LSPA mensal | XLS | [Declaração no servidor: todos os arquivos disponíveis são públicos; licença específica não declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Pesquisa da Pecuária Municipal (PPM) e pesquisas trimestrais](https://ftp.ibge.gov.br/Producao_Pecuaria/) | IBGE | Efetivos de rebanhos e produção de leite, mel, lã e ovos por município, além de abate, leite, couro e ovos trimestrais. | Leia-me declara a PPM anual | PDF, TXT | [Declaração no servidor: todos os arquivos disponíveis são públicos; licença específica não declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Censo Agropecuário, arquivos de download](https://ftp.ibge.gov.br/Censo_Agropecuario/) | IBGE | Resultados dos Censos Agropecuários de 1995 e 1996, 2006 e 2017. | não informada na página | varia por arquivo | [Declaração no servidor: todos os arquivos disponíveis são públicos; licença específica não declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Acompanhamento da Safra Brasileira](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/safras) | CONAB | Levantamentos e boletins de safra de grãos, fibras, café e cana-de-açúcar, com tabelas de dados e calendário de divulgação. | Grãos e fibras mensalmente; café e cana-de-açúcar a cada quadrimestre | PDF | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/safras) | 2026-12-18 |
| [Dados históricos de estações automáticas](https://portal.inmet.gov.br/dadoshistoricos) | INMET | Dados meteorológicos históricos de estações automáticas de 2000 a 2026, além de links para boletins agroclimatológicos e Sisdagro. | Um pacote por ano, liberado uma vez por ano | ZIP | não declarada na página | 2026-12-18 |

### Veículos e trânsito

Frota de veículos, acidentes nas rodovias federais e transporte terrestre.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Frota de veículos (SENATRAN)](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-Senatran/frota-de-veiculos-2026) | SENATRAN, Ministério dos Transportes | Frota nacional por UF, município e tipo de veículo, com cortes por combustível, marca, ano de fabricação e outros. | não informada na página | XLSX | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-Senatran/frota-de-veiculos-2026) | 2026-12-18 |
| [Dados abertos da PRF (acidentes em rodovias federais)](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf) | PRF | Acidentes em rodovias federais por ocorrência e por pessoa, com arquivos anuais. | Mensal, conforme a página. | CSV | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf) | 2026-12-18 |
| [Portal de Dados Abertos da ANTT](https://dados.antt.gov.br/) | ANTT | Conjuntos sobre cargas, ferrovias, rodovias, passageiros, fiscalização e ouvidoria. | não informada na página | CSV, JSON, PDF | [Creative Commons Atribuição, declarada como filtro de licença dos conjuntos (versão não informada).](https://dados.antt.gov.br/dataset/) | 2026-12-18 |

### Energia

Geração, consumo e tarifas de energia elétrica e preços de combustíveis.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos da ANEEL](https://dadosabertos.aneel.gov.br/) | ANEEL | Tarifas das distribuidoras, geração, transmissão (SIGA, SIGET) e ouvidoria setorial. | Varia por conjunto; o conjunto de tarifas declara atualização semanal. | CSV, XML, PDF, API, Parquet | [ODbL (Open Data Commons Open Database License), declarada na página do conjunto.](https://dadosabertos.aneel.gov.br/dataset/tarifas-distribuidoras-energia-eletrica) | 2026-12-18 |
| [Portal de Dados Abertos do ONS](https://dados.ons.org.br/) | ONS | Dados históricos do setor elétrico: carga, geração, reservatórios, transmissão, intercâmbio e confiabilidade. | não informada na página | CSV, JSON, PDF, Parquet | [Creative Commons Attribution, declarada na página do conjunto Carga de Energia.](https://dados.ons.org.br/dataset/carga-energia) | 2026-12-18 |
| [Dados abertos da ANP, série histórica de preços de combustíveis e GLP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) | ANP | Preços de revenda de combustíveis automotivos e GLP P13 da pesquisa semanal, com séries históricas; o índice traz também vendas e produção. | Pesquisa semanal; a página mostra atualização em 11/12/2026. | CSV | [rodapé do site: conteúdo sob CC BY-ND 3.0, sem licença específica para os dados nesta página](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) | 2026-12-18 |
| [EPE, publicações e dados abertos (Balanço Energético Nacional, anuários, PDE)](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes) | EPE | Balanço Energético Nacional, Anuário Estatístico de Energia Elétrica, Plano Decenal de Expansão, bases de dados e ferramentas interativas. | não informada na página | painel | [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), declarada no rodapé do site.](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes) | 2026-12-18 |

### Telecom e tecnologia

Acesso a internet e telefonia, uso de tecnologia por domicílios e empresas.

| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |
|---|---|---|---|---|---|---|
| [Painéis de Dados e Dados Abertos da Anatel](https://informacoes.anatel.gov.br/paineis/) | Anatel | Painéis de dados setoriais, plano de dados abertos com bases como indicadores econômicos, qualidade e licenciamento, publicadas em dados.gov.br. | Plano de dados abertos vigente de junho de 2025 a junho de 2027; periodicidade das bases não informada na página | painel | não declarada na página | 2026-12-18 |
| [TIC Domicílios](https://cetic.br/pt/pesquisa/domicilios/) | Cetic.br, NIC.br | Indicadores sobre acesso e uso de internet e computador por domicílios e indivíduos, com tabelas, publicações e microdados. | Realizada anualmente desde 2005 | ODS, XLSX | [Atribuição 4.0 Internacional (CC BY 4.0)](https://cetic.br/pt/pesquisa/domicilios/microdados/) | 2026-12-18 |
| [TIC Empresas](https://cetic.br/pt/pesquisa/empresas/) | Cetic.br, NIC.br | Adoção de tecnologias de informação e comunicação em empresas com 10 ou mais pessoas ocupadas, com tabelas, microdados e publicações. | Anual, exceto de 2015 a 2023, quando foi a cada dois anos | não conferido | não declarada na página | 2026-12-18 |
| [PNAD Contínua, acesso à internet e à televisão e posse de telefone móvel celular](https://sidra.ibge.gov.br/) | IBGE | Domicílios e pessoas com acesso a internet, equipamento usado, finalidade do uso e posse de celular, por estado. | anual; a edição com dados de 2025 saiu no SIDRA em 02/07/2026 | painel, CSV, XLSX, ODS, API | [não declarada na página; o Termo de Uso do portal do IBGE não traz licença para os dados](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
<!-- END:niches -->

## Avaliadas e deixadas de fora

Fontes pesquisadas que não entraram na lista, com o motivo: acesso pago,
descontinuada, fechada, não oficial ou página que não abriu na data da
conferência.

<!-- BEGIN:excluded -->
| Fonte | Por que ficou de fora |
|---|---|
| [Mapa de Empresas do governo federal](https://www.gov.br/empresas-e-negocios/pt-br/mapa-de-empresas) | página oficial não abriu na conferência (exigiu verificação humana) |
| [CONFAZ, dados de ICMS](https://www.confaz.fazenda.gov.br/) | a página oficial abriu, mas não declara dados abertos de ICMS, só atos normativos |
| [e-MEC (cadastro de instituições e cursos) e dadosabertos.mec.gov.br](https://dadosabertos.mec.gov.br/) | página oficial não abriu na conferência |
| [STF Transparência e Corte Aberta (estatísticas do STF)](https://transparencia.stf.jus.br/) | página oficial não abriu na conferência |
| [CFM estatísticas de médicos](https://portal.cfm.org.br/crm-estatisticas/) | página oficial não abriu na conferência (a URL testada retornou página não encontrada) |
| [FipeZap, índice de preços de imóveis (Fipe)](https://www.fipe.org.br/pt-br/indices/fipezap/) | Entidade privada; a página só traz direitos reservados, sem publicação aberta nem termos de reuso conferidos. |
| [Tabela Fipe de veículos](https://www.fipe.org.br/pt-br/indices/veiculos/) | Consulta pública gratuita modelo a modelo, mas a página declara que não há download de arquivos e não traz termos de reuso. |
| [ANFAVEA, estatísticas](https://www.anfavea.com.br/estatisticas) | Página oficial não abriu na conferência (erro 406); entidade privada sem confirmação de publicação gratuita. |
| [Secovi-SP, pesquisa do mercado imobiliário](https://www.secovi.com.br/) | Entidade privada; a página de pesquisas não abriu na conferência e a publicação gratuita não foi confirmada. |
| [CBIC, banco de dados](https://cbic.org.br/inovacao/banco-de-dados/) | Página oficial não abriu na conferência (erro 404); entidade privada sem confirmação de acesso aberto. |
| [B3, market data e índices](https://www.b3.com.br/pt_br/market-data-e-indices/) | Entidade privada; a página abriu, mas não declara dado público gratuito nem termos de reuso conferidos. |
| [Ministério das Cidades, dados abertos](https://dados.gov.br/dados/organizacoes/visualizar/ministerio-das-cidades) | Página oficial depende de JavaScript e não mostrou conteúdo na conferência. |
| [MAPA Dados Abertos e AGROSTAT](https://indicadores.agricultura.gov.br/agrostat/index.htm) | página oficial não abriu na conferência |
| [Embratur dados abertos](https://dados.embratur.com.br) | página oficial não abriu na conferência |
| [Cadastur](https://cadastur.turismo.gov.br/) | página oficial não abriu na conferência (só carregou o título, sem conteúdo); os cadastros de prestadores constam no portal de dados abertos do Ministério do Turismo |
| [Registro.br estatísticas de domínios](https://registro.br/estatisticas/) | página oficial não abriu na conferência (conteúdo não carregou) |
| [Ministério do Turismo, Dados e Fatos](https://www.gov.br/turismo/pt-br/assuntos/dados-e-fatos) | página oficial não abriu na conferência (erro 401) |
<!-- END:excluded -->

## Perguntas frequentes

**O que conta como fonte oficial nesta lista?**
Órgão de governo, agência reguladora, Judiciário, instituto público de
pesquisa ou entidade criada por lei que publica o dado no próprio site.
Publicação privada entra só quando é pública e gratuita, e a linha diz
isso.

**Posso republicar o dado no meu conteúdo?**
Depende da fonte. Quando a página declara licença (por exemplo CC BY 4.0
ou a licença aberta do dados.gov.br), siga os termos dela. Quando não
declara nenhuma, citar o número com a fonte é o uso seguro; republicar
tabelas inteiras pede a leitura dos termos da fonte.

**Por que a frequência às vezes aparece como "não informada na página"?**
Porque esta lista registra a frequência que a fonte declara. Quando a
página não declara, a lista não adivinha.

**Citar fonte oficial faz a página ranquear ou ser citada por IA?**
Nenhuma fonte garante posição nem citação. Um número com órgão oficial,
período e link torna a afirmação verificável, que é o que um leitor
atento e um assistente de IA procuram.

**Posso usar esta lista com meus clientes?**
Sim, inclusive comercialmente, desde que dê o crédito da fonte (CC BY
4.0).

## Limitações

- Cada fonte foi aberta no site oficial na data da conferência. Portais
  mudam de endereço, se fundem ou saem do ar, e um link pode quebrar
  depois dessa data.
- A frequência de atualização é a que a fonte declara. Algumas pesquisas
  saem depois do previsto.
- A coluna de licença copia o que a página informa. Quando a página não
  informa nada, a lista diz isso e não deduz uma licença.
- A lista não é exaustiva. Cada nicho traz as fontes mais úteis para
  conteúdo, não toda base que o órgão publica.
- Fontes estaduais e municipais ficaram fora desta versão, salvo quando
  um portal federal as reúne.

## Método

1. Para cada nicho, foram listados os órgãos oficiais que publicam dados
   sobre ele: IBGE, ministérios, agências reguladoras, Judiciário,
   institutos públicos de pesquisa e entidades criadas por lei.
2. Cada fonte foi aberta no site oficial em 2026-12-18. O que publica, a
   frequência declarada, os formatos oferecidos e a licença ou os termos
   de uso foram lidos nessa página ou na página de termos do órgão, que
   vai linkada quando existe.
3. Blogs, sites de notícia e sites de agência não foram usados como fonte
   de nenhuma linha.
4. O que era pago, descontinuado, fechado, não oficial ou não abriu foi
   para [Avaliadas e deixadas de fora](#avaliadas-e-deixadas-de-fora),
   com o motivo.

Última conferência: 2026-12-18.

## Formatos dos arquivos

| Arquivo | O que contém |
|---|---|
| [`data/fontes.json`](data/fontes.json) | Fonte única da lista: nichos, fontes e o que ficou de fora, em português, inglês e espanhol |
| [`data/fontes.csv`](data/fontes.csv) | Uma linha por fonte, gerada do JSON, para planilhas |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON e gera o CSV e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e
pull request, e falha se o CSV ou os READMEs estiverem desatualizados.

## Saiba mais

- [Information gain em SEO e a patente do Google](https://lucasferraz.com/blog/information-gain-em-seo/) (artigo de Lucas Ferraz): o que a patente de ganho de informação do Google prova e não prova, e um método para aplicar no conteúdo.
- [Schema Dataset para publicar dados abertos citáveis](https://lucasferraz.com/blog/schema-dataset-e-dados-abertos/) (artigo de Lucas Ferraz): como marcar dados abertos com o schema Dataset, licença e cobertura para que possam ser encontrados e citados.
- [Tipos de fonte nas respostas de IA a pequenas empresas no Brasil](https://lucasferraz.com/estudos/tipos-de-fonte-nas-respostas-de-ia/) (estudo de Lucas Ferraz): que tipos de fonte cinco IAs citam ao responder sobre pequenas empresas no Brasil, com método e dados.
- [O que é E-E-A-T?](https://lucasferrazseo.com/glossario/e-e-a-t/) (verbete do glossário da Lucas Ferraz SEO): experiência, especialização, autoridade e confiança, e como mostrar cada uma no site.
- [Marketing digital por segmento](https://lucasferrazseo.com/segmentos/) (Lucas Ferraz SEO): páginas por segmento, como advogados, médicos e psicólogos, sobre a busca no Google e as respostas de IA.

## Repositórios relacionados

Outros repositórios de código aberto do mesmo autor:

- [seo-geo-studies](https://github.com/LucasFerrazSEO/seo-geo-studies): estudos abertos de SEO e GEO feitos no Brasil, com dados em CSV, dicionários de variáveis e protocolos, um exemplo de dado publicado com método e licença.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): lista curada de fontes primárias sobre Generative Engine Optimization, da documentação dos crawlers de IA aos artigos científicos.
- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): regras de publicidade dos setores regulados no Brasil, para conteúdo de saúde, finanças e outros nichos regulados.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): modelos de JSON-LD para empresas e publicadores brasileiros, como clínicas, escritórios de advocacia e contabilidade, imobiliárias, portais de notícia e blogs.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): diretórios de empresas para SEO local e citações NAP no Brasil.

## Como contribuir

Correções, links quebrados, fontes oficiais novas e mudanças de licença
ou de frequência são bem-vindas. Veja o
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) para os critérios e o
formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV e JSON) está sob a licença
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). O dado de cada fonte pertence ao órgão que
o publica e segue a licença ou os termos de uso dele.
