# SPIFFEBook — Traduções de *Solving the Bottom Turtle*

Traduções do livro ***Solving the Bottom Turtle — a SPIFFE Way to Establish
Trust in Your Infrastructure via Universal Identity***, a principal obra de
referência sobre **SPIFFE** e **SPIRE**, em:

- 🇧🇷 **Português brasileiro (pt-BR)** — idioma padrão do site;
- 🌎 **Espanhol latino-americano (es)** — *español latinoamericano*.

Cada idioma é um site independente, ligados como **traduções nativas do
ReadTheDocs** — use o seletor de idioma do RTD para alternar entre eles.

> ⚠️ **Projeto de tradução não oficial.** Esta é uma obra derivada, traduzida
> de forma independente. Não é endossada nem revisada pelos autores originais,
> pela SPIFFE/SPIRE, pela CNCF ou pela HPE.

## 📖 Ler online

As traduções estão publicadas para **leitura online**, capítulo a capítulo, via
**ReadTheDocs**:

**➡️ <https://spiffebook.readthedocs.io/pt-br/>** (pt-BR) ·
**<https://spiffebook.readthedocs.io/es/>** (español)

Capítulos (fonte em português — `docs/pt/livro/`):

1. [História e Motivação para o SPIFFE](docs/pt/livro/01-historia-e-motivacao.md)
2. [Benefícios](docs/pt/livro/02-beneficios.md)
3. [Conceitos Gerais de Identidade](docs/pt/livro/03-conceitos-de-identidade.md)
4. [Introdução aos Conceitos SPIFFE e SPIRE](docs/pt/livro/04-introducao-spiffe-spire.md)
5. [Antes de Começar](docs/pt/livro/05-antes-de-comecar.md)
6. [Projetando uma Implantação SPIRE](docs/pt/livro/06-projetando-implantacao-spire.md)
7. [Integrando com Outros](docs/pt/livro/07-integrando-com-outros.md)
8. [Usando Identidades SPIFFE para Informar a Autorização](docs/pt/livro/08-informar-autorizacao.md)
9. [Comparando SPIFFE com Outras Tecnologias](docs/pt/livro/09-comparando-tecnologias.md)
10. [Histórias de Profissionais](docs/pt/livro/10-historias-de-profissionais.md)

Complementos: [Notas de Tradução](docs/pt/livro/notas-traducao.md) ·
[Sobre Zero, a Tartaruga](docs/pt/livro/sobre-zero.md) ·
[Glossário do livro](docs/pt/livro/glossario.md) · [Epílogo](docs/pt/livro/epilogo.md)

> 🌎 **Versão em espanhol (es):** os mesmos capítulos estão em
> `docs/es/livro/` e publicados em <https://spiffebook.readthedocs.io/es/>.

## 📖 Sobre a obra

| | |
|---|---|
| **Obra original** | *Solving the Bottom Turtle* (2020), ISBN 978-0-578-77737-5 |
| **Autores originais** | Daniel Feldman, Emily Fox, Evan Gilman, Ian Haken, Frederick Kautz, Umair Khan, Max Lambrecht, Agustín Martínez Fayó, Eli Nesterov, Andrés Vega, Michael Wardrop, Brandon Lum |
| **Original em** | <https://spiffe.io/book/> |
| **Licença** | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| **Idiomas desta tradução** | Português (pt-BR, padrão) · Español latino-americano (es) |
| **Tradução** | Aslan Carlos M. Ramos |
| **Status** | 🚧 Em andamento |

## 🛠️ Como é construído o site

A documentação é gerada com **[MkDocs](https://www.mkdocs.org/)** (tema
*Material*) e publicada pelo **ReadTheDocs** usando **traduções nativas**: cada
idioma é um **site independente**, com sua própria árvore de conteúdo e config.

**Estrutura por idioma:**

| Idioma | Conteúdo | Config MkDocs | Config RTD | URL |
|---|---|---|---|---|
| 🇧🇷 pt-BR | [`docs/pt/`](./docs/pt) | [`mkdocs.yml`](./mkdocs.yml) | [`.readthedocs.yml`](./.readthedocs.yml) | `/pt-br/` |
| 🌎 es | [`docs/es/`](./docs/es) | [`mkdocs.es.yml`](./mkdocs.es.yml) | [`.readthedocs-es.yaml`](./.readthedocs-es.yaml) | `/es/` |

- No ReadTheDocs há **dois projetos ligados**: o principal (pt-br) e a tradução
  (es). O RTD adiciona o seletor de idioma nativo entre eles.
- O projeto `es` aponta para `.readthedocs-es.yaml` no campo *"Path for
  .readthedocs.yaml file"* das configurações do RTD.
- As **imagens** ficam versionadas apenas em [`docs/pt/livro/media/`](./docs/pt/livro/media);
  o build do espanhol as **copia** (via `pre_build` no `.readthedocs-es.yaml`),
  evitando duplicá-las no Git.

Para visualizar localmente:

```bash
pip install -r docs_requirements.txt

# pt-BR
mkdocs serve -f mkdocs.yml            # http://127.0.0.1:8000

# es (copie as imagens uma vez, como faz o build do RTD)
cp -r docs/pt/livro/media docs/es/livro/media
mkdocs serve -f mkdocs.es.yml         # http://127.0.0.1:8000
```

> A fonte editável original (texto/diagramação) **não é distribuída** neste
> repositório; o conteúdo publicado é o de [`docs/`](./docs).

## ⚖️ Licença e atribuição

Tanto a obra original quanto esta tradução estão sob **[CC BY 4.0](./LICENSE)**.
Você pode compartilhar e adaptar, inclusive comercialmente, **desde que dê o
crédito apropriado** e **indique se fez alterações**.

Os detalhes de atribuição e a declaração de modificações (esta é uma tradução)
estão em **[NOTICE.md](./NOTICE.md)** — leitura obrigatória ao reutilizar.

## 🤝 Contribuindo

Correções de tradução, revisão e padronização de terminologia são bem-vindas.
Veja **[CONTRIBUTING.md](./CONTRIBUTING.md)** e os glossários de terminologia:
**[GLOSSARIO.md](./GLOSSARIO.md)** (EN → pt-BR) e
**[GLOSSARIO_ES.md](./GLOSSARIO_ES.md)** (EN → es).

## 📚 Recursos sobre SPIFFE/SPIRE

- Site oficial: <https://spiffe.io>
- SPIFFE no GitHub: <https://github.com/spiffe>
- CNCF (SPIFFE/SPIRE são projetos graduados): <https://www.cncf.io>
