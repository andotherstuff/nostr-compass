---
title: "NIP-88: Enquetes"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

O NIP-88 é um NIP em rascunho e opcional, incorporado ao repositório nostr-protocol/nips. Uma enquete kind 1068 coloca seu rótulo em `content` e lista as alternativas como tags `option`, cada uma associando um ID alfanumérico a um rótulo. As tags `relay` indicam para onde vão as respostas. `polltype` seleciona `singlechoice` (o padrão) ou `multiplechoice`, e `endsAt` define o prazo limite.

Uma resposta kind 1018 referencia a enquete com uma tag `e` e lista os IDs escolhidos em tags `response`. Os clientes publicam a resposta nos relays da enquete. A apuração conta um voto por chave pública, usando o mais recente dentro dos limites da enquete. Comprovar um voto por pessoa ou garantir o voto secreto exige mecanismos separados.

Fonte primária: o [texto do NIP-88](https://github.com/nostr-protocol/nips/blob/master/88.md). O Boletim 45 aborda a implementação do Feather. Já o Boletim 48 compara como Amethyst, noStrudel, Coracle e Wisp para iOS apuram as respostas.

## Fontes primárias

- [NIP-88: Enquetes](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Mencionado em

- [Boletim #55](/pt/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Boletim #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Boletim #53: iris-kit compartilha enquetes, denúncias, artigos e uma ponte para carteira Cashu](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Boletim #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Boletim 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Boletim 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
