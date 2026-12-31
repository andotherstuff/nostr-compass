---
title: "NIP-88: Peilingen"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88 is een optionele concept-NIP die is samengevoegd in de repository nostr-protocol/nips. Een peiling van kind 1068 plaatst het label in `content` en somt de keuzes op als `option`-tags, die elk een alfanumeriek ID aan een label koppelen. `relay`-tags geven aan waar reacties naartoe gaan. `polltype` selecteert `singlechoice` (de standaardwaarde) of `multiplechoice`, en `endsAt` stelt de sluitingstijd in.

Een reactie van kind 1018 verwijst met een `e`-tag naar de peiling en vermeldt de gekozen ID's in `response`-tags. Clients publiceren deze op de relays van de peiling. Bij tellingen geldt één stem per pubkey: de meest recente binnen de grenzen van de peiling. Bewijs van één stem per persoon of een geheime stemming vereist aparte mechanismen.

Primaire bron: de [NIP-88-tekst](https://github.com/nostr-protocol/nips/blob/master/88.md). Nieuwsbrief 45 behandelt de implementatie in Feather. Nieuwsbrief 48 vergelijkt hoe Amethyst, noStrudel, Coracle en Wisp for iOS reacties tellen.

## Primaire bronnen

- [NIP-88: Peilingen](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Genoemd in

- [Nieuwsbrief #55](/nl/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Nieuwsbrief #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Nieuwsbrief #53: iris-kit deelt peilingen, rapportages, artikelen en een Cashu-walletbrug](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Nieuwsbrief #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Nieuwsbrief 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Nieuwsbrief 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
