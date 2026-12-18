[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# dados-abertos-por-nicho

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/actions/workflows/validate.yml)

Lista curada de las **fuentes oficiales de datos abiertos de Brasil, por
nicho**, para quien escribe contenido, trabaja en SEO y necesita una cifra
con fuente. Para cada nicho (fuentes generales, salud, derecho y justicia, contabilidad e impuestos, trabajo y empleo, comercio minorista, inmuebles y construcción, finanzas y seguros, educación, alimentación y restaurantes, turismo, agro, vehículos y tránsito, energía, telecomunicaciones y tecnología) indica la fuente oficial, el
organismo que la publica, qué publica, con qué frecuencia se actualiza
según la propia fuente, los formatos ofrecidos (panel, CSV, API y otros),
la licencia o los términos de uso, el enlace y la fecha de verificación.
Las fuentes de pago, descontinuadas, cerradas o no oficiales aparecen
aparte, con el motivo.

Creada y mantenida por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarla, use **Cite this repository** en GitHub (`CITATION.cff`).

## De un vistazo

| | |
|---|---|
| Qué es | Lista curada de las fuentes oficiales de datos abiertos de Brasil, agrupadas por nicho, cada una verificada en el sitio de la propia fuente |
| Para quién es | Redactores, profesionales de SEO y GEO, periodistas, agencias y empresas que publican cifras sobre un mercado brasileño |
| Problema que resuelve | Encontrar, para un nicho, el organismo oficial que publica la cifra, qué tan actual es, en qué formato viene y si se puede reutilizar |
| Qué incluye | 15 nichos, 65 fuentes con organismo, contenido, frecuencia de actualización, formatos, licencia o términos, enlace y fecha de verificación, 17 fuentes evaluadas y dejadas fuera con el motivo, y el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Búsqueda de Google, AI Overviews, AI Mode, ChatGPT, Gemini, Perplexity, Claude |
| Limitaciones | Los portales cambian de dirección, las licencias cambian y la frecuencia es la que declara la fuente. Vea [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT. Los datos de cada fuente siguen su propia licencia o términos |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con negocio en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `ibge-sidra` o `tabnet-datasus` |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Fuentes por nicho](#fuentes-por-nicho)
- [Cómo usar una fuente en el contenido](#cómo-usar-una-fuente-en-el-contenido)
- [Nichos](#nichos)
- [Evaluadas y dejadas fuera](#evaluadas-y-dejadas-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de los archivos](#formatos-de-los-archivos)
- [Más información](#más-información)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Fuentes por nicho

<!-- BEGIN:overview -->
| Nicho | Fuentes | Formatos ofrecidos |
|---|---|---|
| [General (transversal)](#general-transversal) | 8 | panel, CSV, XLSX, ODS, JSON, API, PDF, ZIP |
| [Salud](#salud) | 5 | panel, CSV, ODS, API, PDF |
| [Derecho y justicia](#derecho-y-justicia) | 3 | panel, API, PDF |
| [Contabilidad y tributos](#contabilidad-y-tributos) | 4 | panel, CSV, API, PDF, ZIP |
| [Trabajo y empleo](#trabajo-y-empleo) | 4 | panel, XLSX, JSON, API, PDF, ZIP, TXT |
| [Comercio minorista y comercio](#comercio-minorista-y-comercio) | 4 | panel, CSV, XLSX, ODS, JSON, API |
| [Inmuebles y construcción](#inmuebles-y-construcción) | 4 | panel, CSV, XLSX, ODS, JSON, API, PDF, ZIP |
| [Finanzas y seguros](#finanzas-y-seguros) | 5 | panel, CSV, JSON, API, PDF, ZIP |
| [Educación](#educación) | 4 | panel, CSV, XLSX, API, PDF, ZIP |
| [Alimentación y restaurantes](#alimentación-y-restaurantes) | 5 | panel, PDF |
| [Turismo](#turismo) | 3 | CSV, XLSX, XLS, JSON |
| [Agro](#agro) | 5 | XLS, PDF, ZIP, TXT |
| [Vehículos y tránsito](#vehículos-y-tránsito) | 3 | CSV, XLSX, JSON, PDF |
| [Energía](#energía) | 4 | panel, CSV, JSON, API, XML, PDF, Parquet |
| [Telecom y tecnología](#telecom-y-tecnología) | 4 | panel, CSV, XLSX, ODS, API |
<!-- END:overview -->

## Cómo usar una fuente en el contenido

1. Elija el nicho en la [tabla](#fuentes-por-nicho) y abra la fuente desde
   su sección. Empiece por el organismo más específico (el regulador del
   sector) y use las fuentes generales (IBGE, dados.gov.br) para dar
   contexto.
2. Tome la cifra de la propia fuente, no de la noticia o del blog que la
   citó, y anote el período de referencia del dato, que suele ser anterior
   a la fecha de publicación.
3. Cite en el texto el organismo, el nombre de la encuesta o de la base,
   el período de referencia y el enlace. Una frase como "según la PNAD
   Contínua del IBGE del 2.º trimestre de 2026" puede ser verificada por
   el lector y por un asistente de IA.
4. Lea la licencia o los términos de uso en la columna del mismo nombre
   antes de republicar una tabla o un gráfico. Cuando la página no declara
   licencia, cite la cifra con la fuente y no presente la base como suya.
5. Anote la fecha en que verificó la cifra y revise la pieza cuando la
   fuente se actualice, con la frecuencia que muestra la tabla.

## Nichos

<!-- BEGIN:niches -->
### General (transversal)

Fuentes que sirven a cualquier nicho: estadísticas del IBGE, el catálogo federal de datos abiertos, series del Ipea y del Banco Central y el registro de empresas.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [SIDRA, Sistema IBGE de Recuperação Automática](https://sidra.ibge.gov.br/) | IBGE | Tablas de todas las encuestas del IBGE (PNAD Contínua, IPCA, PMC, PMS, PAM, Censo y otras), por país, estado y municipio. | varía por encuesta; la página inicial muestra la fecha de cada publicación | panel, CSV, XLSX, ODS, API | [no declarada en la página; los términos de uso del portal del IBGE no otorgan licencia para los datos](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
| [Cidades@](https://cidades.ibge.gov.br/) | IBGE | Panel con indicadores del IBGE y de otros organismos para cada uno de los 5.571 municipios y para los estados. | no informada en la página | panel | [no declarada en la página; los términos de uso del portal del IBGE no otorgan licencia para los datos](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
| [Portal Brasileiro de Dados Abertos (dados.gov.br)](https://dados.gov.br/dados/conjuntos-dados) | Governo Federal (CGU) | Catálogo federal con 19.795 conjuntos de datos en la fecha de verificación, con filtro por tema, organismo, formato, periodicidad y licencia. | declarada en cada conjunto de datos | varía por archivo | declarada en cada conjunto de datos | 2026-12-18 |
| [Ipeadata](https://www.ipeadata.gov.br/) | Ipea | Series macroeconómicas, financieras, regionales y sociales de varias fuentes oficiales reunidas por el Ipea, con API y paquetes para R y Python. | varía por serie | panel, API | [uso público; se permite la reproducción en tablas, gráficos, mapas y textos siempre que se cite a Ipeadata](https://www.ipeadata.gov.br/) | 2026-12-18 |
| [API de dados agregados do IBGE (SIDRA)](https://servicodados.ibge.gov.br/api/v3/agregados) | IBGE | Catálogo y metadatos de las tablas estadísticas del IBGE agrupadas por encuesta, como el Registro Central de Empresas y el Censo Agropecuario. | Varía según la tabla y se declara en los metadatos de cada una (por ejemplo mensual o trimestral). | API, JSON | no declarada en la página | 2026-12-18 |
| [Downloads de estatísticas do IBGE (FTP)](https://ftp.ibge.gov.br/) | IBGE | Archivos de encuestas y censos del IBGE en carpetas por tema, como Cuentas Nacionales, Trabajo e Ingresos y Registro de Empresas. | no informada en la página | varía por archivo | [La página solo declara que todos los archivos disponibles son públicos; no hay licencia nombrada.](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Dados abertos do CNPJ (Receita Federal)](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/cadastros) | Receita Federal | Datos de registro del CNPJ, además de CAFIR y CNO, listados en la sección Registros de los datos abiertos de la Receita. | no informada en la página | no verificado | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/cadastros) | 2026-12-18 |
| [Portal de Dados Abertos do Banco Central](https://dadosabertos.bcb.gov.br/dataset) | Banco Central do Brasil | Más de 4 mil conjuntos sobre economía y finanzas, como tasas de interés, crédito, tipo de cambio y estadísticas de Pix. | Varía según el conjunto: la página menciona series diarias y mensuales. | CSV, JSON, API, PDF, ZIP | [El listado muestra la mayoría de los conjuntos bajo Open Data Commons ODbL; un conjunto sin licencia especificada.](https://dadosabertos.bcb.gov.br/dataset) | 2026-12-18 |

### Salud

Establecimientos, producción del SUS, mortalidad, nacimientos, planes de salud privados y productos regulados por la Anvisa.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos do SUS (OpenDataSUS)](https://dadosabertos.saude.gov.br/) | Ministério da Saúde | Conjuntos de datos de salud por tema, como arbovirosis, asistencia sanitaria, atención primaria y asistencia farmacéutica. | no informada en la página | API | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://dadosabertos.saude.gov.br/) | 2026-12-18 |
| [TabNet (informações de saúde do DATASUS)](https://datasus.saude.gov.br/informacoes-de-saude-tabnet/) | DATASUS / Ministério da Saúde | Índice de tabulaciones de salud por sección: indicadores, asistencia, epidemiología y morbilidad, red asistencial, estadísticas vitales, demografía y encuestas. | no informada en la página | panel | no declarada en la página | 2026-12-18 |
| [Cadastro Nacional de Estabelecimentos de Saúde (CNES)](https://cnes.datasus.gov.br/) | DATASUS / Ministério da Saúde | Consulta de establecimientos y profesionales de salud, además de menú de descargas con base de datos, aplicaciones y documentación. | no informada en la página | panel | no declarada en la página | 2026-12-18 |
| [Dados Abertos da ANS (saúde suplementar)](https://dadosabertos.ans.gov.br/FTP/PDA/) | ANS | Directorio de conjuntos de salud suplementaria, como beneficiarios, estados contables, demandas de consumidores, características de productos y cuadernos de información. | no informada en la página | CSV, ODS | no declarada en la página | 2026-12-18 |
| [Dados Abertos da Anvisa](http://dados.anvisa.gov.br/dados/) | Anvisa | Bases de medicamentos, alimentos, cosméticos, saneantes, productos sanitarios, tabaco, agrotóxicos, hemovigilancia, tecnovigilancia y notificaciones. | no informada en la página | CSV, PDF | no declarada en la página | 2026-12-18 |

### Derecho y justicia

Estadísticas del Poder Judicial publicadas por el CNJ: volumen de procesos, tiempo de tramitación y datos por tribunal.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Justiça em Números](https://www.cnj.jus.br/pesquisas-judiciarias/justica-em-numeros/) | CNJ | Informe con las estadísticas oficiales del Poder Judicial: estructura, litigiosidad e indicadores de los tribunales, con panel y base de datos descargable. | Anual, desde 2004, según la página. | PDF, panel | no declarada en la página | 2026-12-18 |
| [API Pública do Datajud](https://datajud-wiki.cnj.jus.br/api-publica/) | CNJ | Metadatos de carátulas y movimientos de procesos públicos de los tribunales brasileños, de la base nacional de datos del Poder Judicial. | no informada en la página | API | [Términos de Uso propios: solo uso lícito y no comercial, sin vender ni explotar comercialmente la API o datos derivados, y sin garantía de exactitud del CNJ.](https://datajud-wiki.cnj.jus.br/api-publica/termo-uso) | 2026-12-18 |
| [Painéis CNJ (Painel de Estatísticas do Poder Judiciário)](https://www.cnj.jus.br/pesquisas-judiciarias/paineis-cnj/) | CNJ | Paneles con estadísticas de los tribunales por municipio, clase y asunto, grandes litigantes, metas nacionales, gastos, personal y recaudaciones. | El Panel de Estadísticas declara actualización mensual. | panel, API | no declarada en la página | 2026-12-18 |

### Contabilidad y tributos

Recaudación federal, declaraciones del impuesto sobre la renta, cuentas públicas y transferencias.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Arrecadação e ReceitaData (Receita Federal)](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/arrecadacao) | Receita Federal | Resultados de la recaudación federal y transferencias, con serie histórica y paneles en ReceitaData. | no informada en la página | panel | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/arrecadacao) | 2026-12-18 |
| [Grandes Números do IRPF](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/grandes-numeros-do-irpf) | Receita Federal | Datos agregados de las declaraciones del impuesto a la renta de personas físicas por año calendario. | no informada en la página | no verificado | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/dados-abertos/grandes-numeros-do-irpf) | 2026-12-18 |
| [Portal da Transparência: download de dados](https://portaldatransparencia.gov.br/download-de-dados) | CGU | Bases del Portal de la Transparencia en formato abierto, como beneficios sociales, tarjetas, beneficiarios y gastos. | Declarada por archivo en la tabla de la página, por ejemplo mensual. | CSV | no declarada en la página | 2026-12-18 |
| [Tesouro Transparente (dados abertos CKAN)](https://www.tesourotransparente.gov.br/) | Tesouro Nacional | Estadísticas fiscales, ejecución presupuestaria, deuda pública federal, estados y municipios y catálogo de datos abiertos. | no informada en la página | CSV, PDF, ZIP, API | no declarada en la página | 2026-12-18 |

### Trabajo y empleo

Empleo formal, contrataciones y despidos, salarios y el mercado laboral medido por el IBGE.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Novo CAGED](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged) | MTE | Admisiones, desvinculaciones y saldo del empleo formal, con resumen, tablas y panel mensual. | no informada en la página | panel, XLSX, PDF | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged) | 2026-12-18 |
| [RAIS](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/rais) | MTE | Vínculos formales anuales: presentación, resumen ejecutivo, tablas, panel y acceso a los microdatos de la edición RAIS 2025. | no informada en la página | panel, XLSX, PDF, ZIP | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/rais) | 2026-12-18 |
| [Microdados RAIS e CAGED (PDET)](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/microdados-rais-e-caged) | MTE | Microdatos no identificados del CAGED Estadístico, de la RAIS (establecimiento y trabajador) y del Novo CAGED, por FTP. | no informada en la página | TXT | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/microdados-rais-e-caged) | 2026-12-18 |
| [PNAD Contínua trimestral (tabela 4099, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/4099/metadados) | IBGE | Tasas de desocupación y subutilización de la fuerza de trabajo de personas de 14 años o más. | Trimestral, según el metadato de la tabla. | API, JSON | no declarada en la página | 2026-12-18 |

### Comercio minorista y comercio

Ventas minoristas, inflación al consumidor y la estructura del comercio en Brasil.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Pesquisa Mensal de Comércio, PMC (tabela 8880, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/8880/metadados) | IBGE | Índice y variación de los ingresos nominales y del volumen de ventas del comercio minorista, base 2022 igual a 100. | Mensual, de enero de 2000 a octubre de 2026, según el metadato. | API, JSON | no declarada en la página | 2026-12-18 |
| [IPCA (tabela 7060, via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados/7060/metadados) | IBGE | Variación mensual, acumulada y peso del IPCA para índice general, grupos, subgrupos, ítems y subítems. | Mensual, de enero de 2020 a noviembre de 2026, según el metadato. | API, JSON | no declarada en la página | 2026-12-18 |
| [Cadastro Central de Empresas (tabelas via API do IBGE)](https://servicodados.ibge.gov.br/api/v3/agregados) | IBGE | Unas 40 tablas sobre empresas, unidades locales, empleo y salarios por CNAE, tamaño y municipio. | Varía según la tabla; varias constan como series finalizadas en 2021. | API, JSON | no declarada en la página | 2026-12-18 |
| [Pesquisa Anual de Comércio (PAC)](https://www.ibge.gov.br/estatisticas/economicas/comercio/9075-pesquisa-anual-de-comercio.html) | IBGE | Estructura del comercio mayorista, minorista y de vehículos: empresas, personal ocupado, salarios e ingresos. | anual; la edición con datos de 2024 se publicó en SIDRA el 29/07/2026 | panel, CSV, XLSX, ODS, API | [no declarada en la página; los términos de uso del portal del IBGE no otorgan licencia para los datos](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |

### Inmuebles y construcción

Costo de la construcción, industria de la construcción y crédito inmobiliario.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [SINAPI - Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil (relatórios mensais)](https://www.caixa.gov.br/poder-publico/modernizacao-gestao/sinapi/Paginas/default.aspx) | CAIXA e IBGE | Precios de insumos y costos de composiciones de la construcción por estado, más cuadernos técnicos y metodología. | Mensual, según la página (divulgaciones mensuales de informes). | XLSX, PDF, ZIP | não declarada na página | 2026-12-18 |
| [SIDRA IBGE, tabela 2296: custo médio por m² e variações (SINAPI)](https://sidra.ibge.gov.br/tabela/2296) | IBGE | Costo medio del m² de construcción en moneda corriente y variaciones porcentuales en el mes, el año y doce meses. | no informada en la página | XLSX, CSV | não declarada na página | 2026-12-18 |
| [Informações do Mercado Imobiliário (crédito imobiliário)](https://dadosabertos.bcb.gov.br/dataset?q=imobili%C3%A1rio) | Banco Central do Brasil | Informes del mercado inmobiliario y series de crédito inmobiliario del sistema financiero nacional. | Mensual, actualizado el último día hábil del mes, con datos tras 60 días (descripción del conjunto). | API, CSV, JSON | [ODbL, según lo declarado en las páginas de conjuntos del portal (verificado en el conjunto Selic); confirmar en cada conjunto.](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic) | 2026-12-18 |
| [Pesquisa Anual da Indústria da Construção (PAIC)](https://sidra.ibge.gov.br/pesquisa/paic/tabelas) | IBGE | Empresas, personal ocupado, salarios y valor de las obras de la industria de la construcción. | anual; la edición con datos de 2024 se publicó en SIDRA el 10/06/2026 | panel, CSV, XLSX, ODS, API | [no declarada en la página; los términos de uso del portal del IBGE no otorgan licencia para los datos](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |

### Finanzas y seguros

Tasas de interés, expectativas de mercado, crédito, mercado de capitales, seguros y títulos públicos.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos do Banco Central (séries do SGS, câmbio, Selic, taxas de juros por instituição, SCR, Pix)](https://dadosabertos.bcb.gov.br/) | Banco Central do Brasil | Series temporales del SGS, Selic, tipo de cambio, crédito, tasas de interés por institución financiera, SCR y estadísticas de Pix. | Varía según el conjunto; por ejemplo, la Selic declara periodicidad diaria. | API, CSV, JSON, PDF, ZIP | [ODbL (Open Data Commons Open Database License), declarada en la página del conjunto.](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic) | 2026-12-18 |
| [API Olinda Expectativas de Mercado (Relatório Focus)](https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/documentacao) | Banco Central do Brasil | Expectativas de mercado para indicadores económicos, base del Informe Focus, mediante un servicio OData. | no informada en la página | API | não declarada na página | 2026-12-18 |
| [Portal de Dados Abertos da CVM](https://dados.cvm.gov.br/) | CVM | Registro de regulados, compañías abiertas (ITR, DFP), fondos, ofertas públicas y procesos sancionadores. | Varía según el conjunto; el conjunto de estados financieros declara actualización semanal. | CSV, ZIP | [Uso gratuito citando la fuente (Portal de Datos Abiertos de la CVM); los conjuntos indican ODbL en su metadato.](https://dados.cvm.gov.br/about) | 2026-12-18 |
| [SES, Sistema de Estatísticas da SUSEP](https://www2.susep.gov.br/menuestatistica/SES/principal.aspx) | SUSEP | Estadísticas de seguros, previsión abierta, capitalización y reaseguro, extraídas de formularios enviados por las compañías. | no informada en la página | panel | não declarada na página | 2026-12-18 |
| [Tesouro Transparente, dados abertos (Tesouro Direto e finanças públicas)](https://www.tesourotransparente.gov.br/ckan/dataset) | Tesouro Nacional | 91 conjuntos, entre ellos tasas, operaciones y stock del Tesouro Direto, deuda pública y ejecución presupuestaria. | Varía según el conjunto; las tasas de los títulos del Tesouro Direto declaran actualización diaria. | CSV, PDF, ZIP, API | [ODbL (Open Data Commons) en 86 de 91 conjuntos; algunos usan Creative Commons o licencia no especificada.](https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto) | 2026-12-18 |

### Educación

Censos escolares y de educación superior, Enem, indicadores educativos y posgrado.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Microdados do Inep (Censo Escolar, Censo da Educação Superior, Enem)](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados) | Inep | Microdatos del Censo Escolar, del Censo de la Educación Superior y del Enem, el menor nivel de desagregación de los datos recogidos. | no informada en la página | ZIP | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados) | 2026-12-18 |
| [Inep Data (painéis de BI)](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/inep-data) | Inep | Paneles de BI del Inep, como estadísticas del Censo Escolar y del Censo de la Educación Superior, paneles del Enem y Saeb y monitoreo del PNE. | no informada en la página | panel | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/inep-data) | 2026-12-18 |
| [Portal de Dados Abertos da Capes](https://dadosabertos.capes.gov.br/) | Capes | Conjuntos sobre acceso al Portal de Periódicos, evaluación del posgrado stricto sensu, becas y ayudas, y gestión de la Capes. | no informada en la página | CSV, XLSX, PDF, API | no declarada en la página | 2026-12-18 |
| [Dados Abertos do FNDE](https://www.gov.br/fnde/pt-br/acesso-a-informacao/dados-abertos) | FNDE | Plan de Datos Abiertos del FNDE; los conjuntos de datos están en Dados Abertos do FNDE en el portal dados.gov.br. | El plan se actualiza cada dos años; la frecuencia de los conjuntos no se informa en la página. | PDF | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/fnde/pt-br/acesso-a-informacao/dados-abertos) | 2026-12-18 |

### Alimentación y restaurantes

Consumo y gasto de los hogares en alimentación, precios de alimentos, hábitos alimentarios y regulación sanitaria.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Pesquisa de Orçamentos Familiares (POF), arquivos de download](https://ftp.ibge.gov.br/Orcamentos_Familiares/) | IBGE | Carpetas de microdatos y primeros resultados de la POF 2024 a 2025 y ediciones anteriores desde 1987 y 1988, base para consumo y gasto en alimentación. | no informada en la página | varía por archivo | [Declaración en el servidor: todos los archivos disponibles son públicos; licencia específica no declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Preços Agropecuários e Cesta Básica](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios) | CONAB | Encuesta de precios de más de 112 productos agropecuarios, consultas de precios de mercado, insumos y PGPM, y análisis mensual de la canasta básica en las capitales. | La página no declara periodicidad general; los análisis de la canasta aparecen mes a mes, el último de noviembre de 2026 publicado el 09/12/2026 | panel, PDF | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/precos-agropecuarios) | 2026-12-18 |
| [PROHORT, hortigranjeiros nas Ceasas](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort) | CONAB | Datos de comercialización de frutas y hortalizas en las Ceasas, precios diarios, boletines hortigranjeros y diagnóstico de las Ceasas. | La página ofrece consulta de precios diarios; periodicidad formal no informada en la página | panel, PDF | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort) | 2026-12-18 |
| [Vigitel, Vigilância de Fatores de Risco por Inquérito Telefônico](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel) | Ministério da Saúde | Estimaciones para las capitales y el Distrito Federal sobre alimentación, estado nutricional, actividad física, tabaquismo y alcohol, en 17 ediciones de 2006 a 2024. | no informada en la página | PDF | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel) | 2026-12-18 |
| [Dados Abertos da Anvisa](https://www.gov.br/anvisa/pt-br/acessoainformacao/dadosabertos) | ANVISA | Datos y bases de Anvisa para descarga en formatos editables y un portal de paneles dinámicos de inteligencia analítica sobre gestión y área finalística. | no informada en la página | panel | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/anvisa/pt-br/acessoainformacao/dadosabertos) | 2026-12-18 |

### Turismo

Llegadas de turistas, vuelos y pasajeros y los servicios de alojamiento.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Dados Abertos do Ministério do Turismo](https://dados.turismo.gov.br/dataset/) | Ministério do Turismo | Catálogo con llegadas de turistas internacionales desde 1989 y registros de prestadores de servicios turísticos (agencias, guías, alquiladoras, campamentos). | no informada en la página | CSV, XLS, XLSX | [Open Data Commons Open Database License (ODbL), declarada en el conjunto Llegadas de Turistas Internacionales](https://dados.turismo.gov.br/dataset/chegada-de-turistas-internacionais) | 2026-12-18 |
| [Dados Abertos da ANAC, voos e operações aéreas](https://sistemas.anac.gov.br/dadosabertos/) | ANAC | Directorio de datos abiertos con Vuelo Regular Activo, datos estadísticos del transporte aéreo, porcentajes de retrasos y cancelaciones, slots y horas voladas. | no informada en la página | CSV, JSON | no declarada en la página | 2026-12-18 |
| [Comércio e Serviços (hospedagem e serviços), arquivos de download](https://ftp.ibge.gov.br/Comercio_e_Servicos/) | IBGE | Encuesta mensual de comercio, encuestas anuales y carpetas de Medios de Alojamiento, Servicios de Alojamiento y Encuesta Mensual de Servicios, con notas metodológicas y fascículos. | El léame declara periodicidad mensual solo para la encuesta de comercio; para servicios no informada en la página | varía por archivo | [Declaración en el servidor: todos los archivos disponibles son públicos; licencia específica no declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |

### Agro

Producción agrícola y ganadera por municipio, cosechas, Censo Agropecuario y datos del clima.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Produção Agrícola Municipal (PAM) e Levantamento Sistemático da Produção Agrícola (LSPA)](https://ftp.ibge.gov.br/Producao_Agricola/) | IBGE | PAM trae área plantada, cantidad, rendimiento y valor por municipio; LSPA trae previsión y seguimiento de cosechas para Brasil y estados. | El léame declara PAM anual y LSPA mensual | XLS | [Declaración en el servidor: todos los archivos disponibles son públicos; licencia específica no declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Pesquisa da Pecuária Municipal (PPM) e pesquisas trimestrais](https://ftp.ibge.gov.br/Producao_Pecuaria/) | IBGE | Rebaños y producción de leche, miel, lana y huevos por municipio, además de faena, leche, cuero y huevos trimestrales. | El léame declara la PPM anual | PDF, TXT | [Declaración en el servidor: todos los archivos disponibles son públicos; licencia específica no declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Censo Agropecuário, arquivos de download](https://ftp.ibge.gov.br/Censo_Agropecuario/) | IBGE | Resultados de los Censos Agropecuarios de 1995 y 1996, 2006 y 2017. | no informada en la página | varía por archivo | [Declaración en el servidor: todos los archivos disponibles son públicos; licencia específica no declarada](https://ftp.ibge.gov.br/) | 2026-12-18 |
| [Acompanhamento da Safra Brasileira](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/safras) | CONAB | Levantamientos y boletines de cosecha de granos, fibras, café y caña de azúcar, con tablas de datos y calendario de divulgación. | Granos y fibras mensualmente; café y caña de azúcar cada cuatrimestre | PDF | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/safras) | 2026-12-18 |
| [Dados históricos de estações automáticas](https://portal.inmet.gov.br/dadoshistoricos) | INMET | Datos meteorológicos históricos de estaciones automáticas de 2000 a 2026, además de enlaces a boletines agroclimatológicos y Sisdagro. | Un paquete por año, liberado una vez al año | ZIP | no declarada en la página | 2026-12-18 |

### Vehículos y tránsito

Flota de vehículos, accidentes en las carreteras federales y transporte terrestre.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Frota de veículos (SENATRAN)](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-Senatran/frota-de-veiculos-2026) | SENATRAN, Ministério dos Transportes | Flota nacional por estado, municipio y tipo de vehículo, con cortes por combustible, marca, año de fabricación y otros. | no informada en la página | XLSX | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-Senatran/frota-de-veiculos-2026) | 2026-12-18 |
| [Dados abertos da PRF (acidentes em rodovias federais)](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf) | PRF | Accidentes en carreteras federales por ocurrencia y por persona, en archivos anuales. | Mensual, según la página. | CSV | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf) | 2026-12-18 |
| [Portal de Dados Abertos da ANTT](https://dados.antt.gov.br/) | ANTT | Conjuntos sobre cargas, ferrocarriles, carreteras, pasajeros, fiscalización y defensoría. | no informada en la página | CSV, JSON, PDF | [Creative Commons Atribución, indicada como filtro de licencia de los conjuntos (versión no informada).](https://dados.antt.gov.br/dataset/) | 2026-12-18 |

### Energía

Generación, consumo y tarifas de energía eléctrica y precios de combustibles.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Portal de Dados Abertos da ANEEL](https://dadosabertos.aneel.gov.br/) | ANEEL | Tarifas de distribuidoras, generación, transmisión (SIGA, SIGET) y defensoría sectorial. | Varía según el conjunto; el conjunto de tarifas declara actualización semanal. | CSV, XML, PDF, API, Parquet | [ODbL (Open Data Commons Open Database License), declarada en la página del conjunto.](https://dadosabertos.aneel.gov.br/dataset/tarifas-distribuidoras-energia-eletrica) | 2026-12-18 |
| [Portal de Dados Abertos do ONS](https://dados.ons.org.br/) | ONS | Datos históricos del sector eléctrico: carga, generación, embalses, transmisión, intercambio y confiabilidad. | no informada en la página | CSV, JSON, PDF, Parquet | [Creative Commons Attribution, declarada en la página del conjunto Carga de Energía.](https://dados.ons.org.br/dataset/carga-energia) | 2026-12-18 |
| [Dados abertos da ANP, série histórica de preços de combustíveis e GLP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) | ANP | Precios de reventa de combustibles automotores y GLP P13 de la encuesta semanal, con series históricas; el índice incluye también ventas y producción. | Encuesta semanal; la página muestra actualización el 11/12/2026. | CSV | [pie del sitio: contenido bajo CC BY-ND 3.0, sin licencia específica para los datos en esta página](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) | 2026-12-18 |
| [EPE, publicações e dados abertos (Balanço Energético Nacional, anuários, PDE)](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes) | EPE | Balance Energético Nacional, Anuario Estadístico de Energía Eléctrica, Plan Decenal de Expansión, bases de datos y herramientas interactivas. | no informada en la página | panel | [Creative Commons Atribución 4.0 Internacional (CC BY 4.0), declarada en el pie del sitio.](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes) | 2026-12-18 |

### Telecom y tecnología

Acceso a internet y telefonía, uso de tecnología por hogares y empresas.

| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |
|---|---|---|---|---|---|---|
| [Painéis de Dados e Dados Abertos da Anatel](https://informacoes.anatel.gov.br/paineis/) | Anatel | Paneles de datos sectoriales y plan de datos abiertos con bases como indicadores económicos, calidad y licenciamiento, publicadas en dados.gov.br. | Plan de datos abiertos vigente de junio de 2025 a junio de 2027; periodicidad de las bases no informada en la página | panel | no declarada en la página | 2026-12-18 |
| [TIC Domicílios](https://cetic.br/pt/pesquisa/domicilios/) | Cetic.br, NIC.br | Indicadores sobre acceso y uso de internet y computadora en hogares e individuos, con tablas, publicaciones y microdatos. | Realizada anualmente desde 2005 | ODS, XLSX | [Atribución 4.0 Internacional (CC BY 4.0)](https://cetic.br/pt/pesquisa/domicilios/microdados/) | 2026-12-18 |
| [TIC Empresas](https://cetic.br/pt/pesquisa/empresas/) | Cetic.br, NIC.br | Adopción de tecnologías de información y comunicación en empresas con 10 o más personas ocupadas, con tablas, microdatos y publicaciones. | Anual, excepto de 2015 a 2023, cuando fue cada dos años | no verificado | no declarada en la página | 2026-12-18 |
| [PNAD Contínua, acesso à internet e à televisão e posse de telefone móvel celular](https://sidra.ibge.gov.br/) | IBGE | Hogares y personas con acceso a internet, equipo usado, finalidad del uso y tenencia de celular, por estado. | anual; la edición con datos de 2025 se publicó en SIDRA el 02/07/2026 | panel, CSV, XLSX, ODS, API | [no declarada en la página; los términos de uso del portal del IBGE no otorgan licencia para los datos](https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html) | 2026-12-18 |
<!-- END:niches -->

## Evaluadas y dejadas fuera

Fuentes investigadas que no entraron en la lista, con el motivo: acceso de
pago, descontinuada, cerrada, no oficial o página que no abrió en la fecha
de verificación.

<!-- BEGIN:excluded -->
| Fuente | Por qué quedó fuera |
|---|---|
| [Mapa de Empresas do governo federal](https://www.gov.br/empresas-e-negocios/pt-br/mapa-de-empresas) | la página oficial no abrió en la verificación (exigió verificación humana) |
| [CONFAZ, dados de ICMS](https://www.confaz.fazenda.gov.br/) | la página oficial abrió, pero no declara datos abiertos de ICMS, solo actos normativos |
| [e-MEC (cadastro de instituições e cursos) e dadosabertos.mec.gov.br](https://dadosabertos.mec.gov.br/) | la página oficial no abrió durante la verificación |
| [STF Transparência e Corte Aberta (estatísticas do STF)](https://transparencia.stf.jus.br/) | la página oficial no abrió durante la verificación |
| [CFM estatísticas de médicos](https://portal.cfm.org.br/crm-estatisticas/) | la página oficial no abrió durante la verificación (la URL probada devolvió página no encontrada) |
| [FipeZap, índice de preços de imóveis (Fipe)](https://www.fipe.org.br/pt-br/indices/fipezap/) | Entidad privada; la página solo indica derechos reservados, sin publicación abierta ni términos de reutilización verificados. |
| [Tabela Fipe de veículos](https://www.fipe.org.br/pt-br/indices/veiculos/) | Consulta pública gratuita modelo por modelo, pero la página declara que no hay descarga de archivos y no trae términos de reutilización. |
| [ANFAVEA, estatísticas](https://www.anfavea.com.br/estatisticas) | La página oficial no abrió en la verificación (error 406); entidad privada sin publicación gratuita confirmada. |
| [Secovi-SP, pesquisa do mercado imobiliário](https://www.secovi.com.br/) | Entidad privada; la página de investigaciones no abrió en la verificación y no se confirmó publicación gratuita. |
| [CBIC, banco de dados](https://cbic.org.br/inovacao/banco-de-dados/) | La página oficial no abrió en la verificación (error 404); entidad privada sin acceso abierto confirmado. |
| [B3, market data e índices](https://www.b3.com.br/pt_br/market-data-e-indices/) | Entidad privada; la página abrió, pero no declara datos públicos gratuitos ni términos de reutilización verificados. |
| [Ministério das Cidades, dados abertos](https://dados.gov.br/dados/organizacoes/visualizar/ministerio-das-cidades) | La página oficial depende de JavaScript y no mostró contenido en la verificación. |
| [MAPA Dados Abertos e AGROSTAT](https://indicadores.agricultura.gov.br/agrostat/index.htm) | la página oficial no abrió en la verificación |
| [Embratur dados abertos](https://dados.embratur.com.br) | la página oficial no abrió en la verificación |
| [Cadastur](https://cadastur.turismo.gov.br/) | la página oficial no abrió en la verificación (solo cargó el título, sin contenido); los registros de prestadores figuran en el portal de datos abiertos del Ministerio de Turismo |
| [Registro.br estatísticas de domínios](https://registro.br/estatisticas/) | la página oficial no abrió en la verificación (el contenido no cargó) |
| [Ministério do Turismo, Dados e Fatos](https://www.gov.br/turismo/pt-br/assuntos/dados-e-fatos) | la página oficial no abrió en la verificación (error 401) |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Qué cuenta como fuente oficial en esta lista?**
Un organismo de gobierno, una agencia reguladora, el Poder Judicial, un
instituto público de investigación o una entidad creada por ley que
publica el dato en su propio sitio. Una publicación privada entra solo
cuando es pública y gratuita, y la fila lo indica.

**¿Puedo republicar los datos en mi contenido?**
Depende de la fuente. Cuando la página declara una licencia (por ejemplo
CC BY 4.0 o la licencia abierta de dados.gov.br), siga sus términos.
Cuando no declara ninguna, citar la cifra con la fuente es el uso seguro;
republicar tablas enteras requiere leer los términos de la fuente.

**¿Por qué la frecuencia aparece a veces como "no informada en la página"?**
Porque esta lista registra la frecuencia que declara la fuente. Cuando la
página no la declara, la lista no la adivina.

**¿Citar una fuente oficial hace que la página se posicione o que la cite una IA?**
Ninguna fuente garantiza una posición ni una cita. Una cifra con
organismo oficial, período y enlace vuelve verificable la afirmación, que
es lo que buscan un lector atento y un asistente de IA.

**¿Puedo usar esta lista con mis clientes?**
Sí, también con fines comerciales, siempre que dé crédito a la fuente
(CC BY 4.0).

## Limitaciones

- Cada fuente se abrió en su sitio oficial en la fecha de verificación.
  Los portales cambian de dirección, se fusionan o dejan de funcionar, y
  un enlace puede romperse después de esa fecha.
- La frecuencia de actualización es la que declara la fuente. Algunas
  encuestas se publican más tarde de lo previsto.
- La columna de licencia copia lo que informa la página. Cuando la página
  no informa nada, la lista lo dice y no deduce una licencia.
- La lista no es exhaustiva. Cada nicho trae las fuentes más útiles para
  contenido, no todas las bases que publica el organismo.
- Las fuentes estatales y municipales quedaron fuera de esta versión,
  salvo cuando un portal federal las reúne.

## Método

1. Para cada nicho se listaron los organismos oficiales que publican datos
   sobre él: IBGE, ministerios, agencias reguladoras, Poder Judicial,
   institutos públicos de investigación y entidades creadas por ley.
2. Cada fuente se abrió en su sitio oficial el 2026-12-18. Qué publica, la
   frecuencia declarada, los formatos ofrecidos y la licencia o los
   términos de uso se leyeron en esa página o en la página de términos del
   organismo, que se enlaza cuando existe.
3. No se usaron blogs, sitios de noticias ni sitios de agencias como
   fuente de ninguna fila.
4. Lo que era de pago, descontinuado, cerrado, no oficial o no abrió pasó
   a [Evaluadas y dejadas fuera](#evaluadas-y-dejadas-fuera), con el
   motivo.

Última verificación: 2026-12-18.

## Formatos de los archivos

| Archivo | Qué contiene |
|---|---|
| [`data/fontes.json`](data/fontes.json) | Fuente única de la lista: nichos, fuentes y lo que quedó fuera, en portugués, inglés y español |
| [`data/fontes.csv`](data/fontes.csv) | Una fila por fuente, generada a partir del JSON, para hojas de cálculo |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON y genera el CSV y las tablas de los tres READMEs. Solo biblioteca estándar de Python |

Para cambiar la lista, edite el JSON y ejecute:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si el CSV o los READMEs están desactualizados.

## Más información

Estas páginas están escritas en portugués de Brasil.

- [Information gain em SEO e a patente do Google](https://lucasferraz.com/blog/information-gain-em-seo/) (artículo de Lucas Ferraz): qué prueba y qué no prueba la patente de ganancia de información de Google, y un método para aplicarla al contenido.
- [Schema Dataset para publicar dados abertos citáveis](https://lucasferraz.com/blog/schema-dataset-e-dados-abertos/) (artículo de Lucas Ferraz): cómo marcar datos abiertos con el schema Dataset, licencia y cobertura para que se puedan encontrar y citar.
- [Tipos de fonte nas respostas de IA a pequenas empresas no Brasil](https://lucasferraz.com/estudos/tipos-de-fonte-nas-respostas-de-ia/) (estudio de Lucas Ferraz): qué tipos de fuente citan cinco IA al responder sobre pequeñas empresas en Brasil, con método y datos.
- [O que é E-E-A-T?](https://lucasferrazseo.com/glossario/e-e-a-t/) (entrada del glosario de Lucas Ferraz SEO): experiencia, especialización, autoridad y confianza, y cómo mostrarlas en el sitio.
- [Marketing digital por segmento](https://lucasferrazseo.com/segmentos/) (Lucas Ferraz SEO): páginas por segmento, como abogados, médicos y psicólogos, sobre la búsqueda en Google y las respuestas de IA.

## Repositorios relacionados

Otros repositorios de código abierto del mismo autor:

- [seo-geo-studies](https://github.com/LucasFerrazSEO/seo-geo-studies): estudios abiertos de SEO y GEO hechos en Brasil, con datos en CSV, diccionarios de variables y protocolos, un ejemplo de datos publicados con método y licencia.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): lista curada de fuentes primarias sobre Generative Engine Optimization, de la documentación de los rastreadores de IA a los artículos científicos.
- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): reglas de publicidad de los sectores regulados de Brasil, para contenido de salud, finanzas y otros nichos regulados.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): plantillas JSON-LD para empresas y editores brasileños, como clínicas, despachos de abogados y contables, inmobiliarias, portales de noticias y blogs.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): directorios de empresas para SEO local y citas NAP en Brasil.

## Cómo contribuir

Correcciones, enlaces rotos, fuentes oficiales nuevas y cambios de
licencia o de frecuencia son bienvenidos. Vea
[CONTRIBUTING.md](CONTRIBUTING.md) para los criterios y el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV y JSON) está bajo la licencia
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
vea [LICENSE](LICENSE). El script está bajo la licencia MIT, vea
[LICENSE-CODE](LICENSE-CODE). Los datos de cada fuente pertenecen al
organismo que los publica y siguen su licencia o sus términos de uso.
