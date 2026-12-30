---
title: "NIP-88: Umfragen"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88 ist ein optionales NIP im Entwurfsstatus, das in das Repository nostr-protocol/nips übernommen wurde. Eine Umfrage vom Typ kind 1068 legt ihre Bezeichnung in `content` ab und listet Auswahlmöglichkeiten als `option`-Tags auf, die jeweils eine alphanumerische ID mit einer Bezeichnung verknüpfen. `relay`-Tags geben an, wohin Antworten gesendet werden. `polltype` wählt `singlechoice` (Standard) oder `multiplechoice` aus, und `endsAt` legt den Endzeitpunkt fest.

Eine Antwort vom Typ kind 1018 verweist mit einem `e`-Tag auf die Umfrage und führt die gewählten IDs in `response`-Tags auf. Clients veröffentlichen die Antwort auf den Relays der Umfrage. Die Auszählung wertet eine Stimme pro Pubkey und nutzt jeweils die neueste innerhalb der Grenzen der Umfrage. Für den Nachweis einer Stimme pro Person oder für eine geheime Abstimmung sind separate Mechanismen erforderlich.

Primärquelle: der [NIP-88-Text](https://github.com/nostr-protocol/nips/blob/master/88.md). Newsletter 45 behandelt die Feather-Implementierung. Newsletter 48 vergleicht, wie Amethyst, noStrudel, Coracle und Wisp für iOS Antworten auszählen.

## Primärquellen

- [NIP-88: Umfragen](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Erwähnt in

- [Newsletter #55](/de/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Newsletter #53: iris-kit teilt Umfragen, Meldungen, Artikel und eine Cashu-Wallet-Bridge](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Newsletter 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Newsletter 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
