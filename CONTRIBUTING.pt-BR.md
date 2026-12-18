[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, links
quebrados, fontes oficiais novas e mudanças de licença ou de frequência
de atualização são bem-vindas pelas [Issues do GitHub](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/issues)
ou por pull request.

## Critérios de inclusão

Uma fonte entra na lista só se tudo isto for verdade:

1. É publicada por um **órgão oficial brasileiro**: órgão de governo,
   agência reguladora, Judiciário, instituto público de pesquisa ou
   entidade criada por lei. Publicação privada entra só quando é pública e
   gratuita, e a linha diz isso.
2. Pode ser **aberta no site do próprio órgão**, sem pagamento e sem
   cadastro restritivo.
3. O que ela publica, a frequência de atualização e a licença ou os termos
   vêm **da página da própria fonte**. Quando a página não informa a
   frequência ou a licença, a linha diz isso.

Post de blog, notícia, site de agência e material de curso não são aceitos
como fonte de nenhuma linha.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- o nicho e a fonte;
- o link da página oficial;
- o que mudou (endereço novo, licença, frequência, formato ou fonte
  descontinuada) e desde quando.

## Pull requests

1. Edite só o `data/fontes.json`. As tabelas dos READMEs e o CSV são
   gerados.
2. Use um `id` novo em kebab-case para uma fonte nova. Ids existentes não
   mudam.
3. Escreva todo texto nas três línguas (`pt`, `en`, `es`), sem o
   caractere `|`.
4. Atualize `checked` com a data em que você abriu a página.
5. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   alterar.

## Regras para as notas

- Diga o que a fonte publica, sem opinião sobre a qualidade dela.
- Não prometa posição no Google, citação por IA nem outro resultado.
- Sem link de afiliado, de agência ou de consultor.
