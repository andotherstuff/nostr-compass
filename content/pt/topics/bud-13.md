---
title: "BUD-13: Uploads baseados em caminho no Blossom"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 é uma especificação opcional do Blossom para fazer upload de um blob com `PUT /<sha256>`, em que o caminho traz o hash hexadecimal em minúsculas do corpo. O servidor calcula o hash dos bytes exatos que recebe. Se houver divergência de hash, retorna `409 Conflict` e deve descartar o blob. Os clientes sondam `OPTIONS /<sha256>`, e o suporte é indicado quando tanto `Allow` quanto `Access-Control-Allow-Methods` incluem `PUT`. A especificação também define espelhamento opcional via `POST /<sha256>` a partir de fontes remotas. O Route96 mesclou em seu PR #101 uma implementação que calcula o hash de cada upload em um arquivo temporário próprio da requisição antes do commit e mantém os endpoints legados. Em 22 de novembro de 2026, o pull request da [especificação mesclada](https://github.com/hzrd149/blossom/pull/100) adicionou ao repositório do Blossom o [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) para uploads endereçados por hash e espelhamento opcional, junto com a [descoberta de métodos](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) para que os clientes possam verificar quais operações um servidor suporta.

## Fontes primárias

- [hzrd149/blossom PR #100: proposta do BUD-13](https://github.com/hzrd149/blossom/pull/100)
- [Especificação mesclada do BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: uploads baseados em caminho](https://github.com/v0l/route96/pull/101)

## Mencionado em

- [Newsletter #55](/pt/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#route96)
