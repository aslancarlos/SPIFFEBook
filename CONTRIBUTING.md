# Contribuindo

Obrigado pelo interesse em melhorar as traduções! Este é um projeto de
**tradução** de uma obra CC BY 4.0, disponível em dois idiomas:

- 🇧🇷 **Português brasileiro (pt-BR)** — idioma padrão;
- 🌎 **Espanhol latino-americano (es)** — *español latinoamericano*.

## O que é bem-vindo

- Correções de tradução, gramática e ortografia (em qualquer um dos idiomas)
- Padronização de terminologia (ver [GLOSSARIO.md](./GLOSSARIO.md) para pt-BR e
  [GLOSSARIO_ES.md](./GLOSSARIO_ES.md) para es)
- Clareza e fidelidade ao texto original
- Ajustes de formatação/diagramação
- Novas traduções de idioma (fale conosco em uma issue antes de começar)

## Estrutura dos arquivos (um site por idioma)

Cada idioma é um site MkDocs independente, com sua própria árvore de conteúdo,
config e navegação (ligados como traduções nativas no ReadTheDocs):

| Idioma | Conteúdo | Config | URL |
|---|---|---|---|
| pt-BR | `docs/pt/livro/01-historia-e-motivacao.md` | `mkdocs.yml` | `/pt-br/livro/01-...` |
| es | `docs/es/livro/01-historia-e-motivacao.md` | `mkdocs.es.yml` | `/es/livro/01-...` |

- Os capítulos têm o **mesmo nome de arquivo** nas duas árvores (`docs/pt/…` e
  `docs/es/…`) — só muda o conteúdo/idioma.
- As **imagens** ficam apenas em `docs/pt/livro/media/`; o build do espanhol as
  copia automaticamente. **Não** versione `docs/es/livro/media/`.
- Ao corrigir um trecho, verifique se a **mesma correção** se aplica ao arquivo
  correspondente do outro idioma.
- A **navegação** de cada idioma é definida no seu respectivo `mkdocs*.yml`.

## Como contribuir

1. Abra uma **issue** descrevendo o problema (idioma, capítulo, seção, trecho).
2. Para correções, envie um **pull request** com a mudança objetiva.
3. Ao traduzir termos técnicos, **siga o glossário do idioma correspondente**
   ([pt-BR](./GLOSSARIO.md) · [es](./GLOSSARIO_ES.md)). Se um termo não estiver
   lá, proponha a entrada no mesmo PR.
4. Antes de abrir o PR, valide o build localmente:

   ```bash
   pip install -r docs_requirements.txt
   mkdocs build --strict -f mkdocs.yml       # pt-BR
   cp -r docs/pt/livro/media docs/es/livro/media
   mkdocs build --strict -f mkdocs.es.yml    # es
   ```

## Regras importantes

- **Mantenha a atribuição.** Não remova nem altere [`NOTICE.md`](./NOTICE.md),
  [`LICENSE`](./LICENSE) ou os créditos aos autores originais.
- **Fidelidade:** corrija a tradução; não reescreva o conteúdo nem altere o
  sentido do original. Notas do tradutor devem ser claramente marcadas
  (ex.: "*N.T.: …*" em pt-BR, "*N. del T.: …*" em es).
- **Licença das contribuições:** ao contribuir, você concorda que sua
  contribuição seja licenciada sob **CC BY 4.0**, igual ao restante da obra.

## Mensagens de commit

Use mensagens curtas e descritivas, no imperativo, e indique o idioma quando a
mudança for específica de um deles. Exemplos:

```
docs(pt): corrige tradução de "trust domain" no cap. 3
docs(es): estandariza el uso de "atestación" según el glosario
docs: atualiza notas de tradução em ambos os idiomas
```

## Dúvidas

Abra uma issue. 🙂
