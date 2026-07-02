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

## Estrutura dos arquivos (i18n)

O site é bilíngue via plugin `mkdocs-static-i18n` no modo *suffix*:

| Idioma | Arquivo | URL |
|---|---|---|
| pt-BR (padrão) | `docs/livro/01-historia-e-motivacao.md` | `/livro/01-...` |
| es | `docs/livro/01-historia-e-motivacao.es.md` | `/es/livro/01-...` |

- Cada página em espanhol é o **arquivo irmão com sufixo `.es.md`**.
- As **imagens** em `docs/livro/media/` são compartilhadas — não duplique.
- Ao corrigir um trecho, verifique se a **mesma correção** se aplica ao arquivo
  do outro idioma.
- Os **rótulos de navegação** em espanhol ficam em `nav_translations`, no
  [`mkdocs.yml`](./mkdocs.yml).

## Como contribuir

1. Abra uma **issue** descrevendo o problema (idioma, capítulo, seção, trecho).
2. Para correções, envie um **pull request** com a mudança objetiva.
3. Ao traduzir termos técnicos, **siga o glossário do idioma correspondente**
   ([pt-BR](./GLOSSARIO.md) · [es](./GLOSSARIO_ES.md)). Se um termo não estiver
   lá, proponha a entrada no mesmo PR.
4. Antes de abrir o PR, valide o build localmente:

   ```bash
   pip install -r docs_requirements.txt
   mkdocs build --strict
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
