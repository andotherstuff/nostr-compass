---
title: "BUD-13 : Téléversements Blossom basés sur le chemin"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 est une spécification Blossom optionnelle permettant de téléverser un blob avec `PUT /<sha256>`, où le chemin contient le hachage hexadécimal en minuscules du corps. Le serveur hache les octets exacts qu'il reçoit. Si le hachage ne correspond pas, il renvoie `409 Conflict` et doit écarter le blob. Les clients sondent `OPTIONS /<sha256>`, et la prise en charge est indiquée lorsque `Allow` et `Access-Control-Allow-Methods` incluent tous deux `PUT`. La spécification définit également une mise en miroir optionnelle via `POST /<sha256>` depuis des sources distantes. Dans sa PR #101, Route96 a fusionné une implémentation qui hache chaque téléversement dans un fichier temporaire propre à la requête avant enregistrement définitif et conserve les points de terminaison historiques. Le 22 novembre 2026, la pull request de la [spécification fusionnée](https://github.com/hzrd149/blossom/pull/100) a ajouté [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) au dépôt Blossom pour les téléversements adressés par hachage et la mise en miroir optionnelle, ainsi que la [découverte de méthodes](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) afin que les clients puissent vérifier quelles opérations un serveur prend en charge.

## Sources primaires

- [hzrd149/blossom PR #100 : proposition de BUD-13](https://github.com/hzrd149/blossom/pull/100)
- [Spécification fusionnée de BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101 : téléversements basés sur le chemin](https://github.com/v0l/route96/pull/101)

## Mentionné dans

- [Bulletin #55](/fr/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Bulletin #45](/en/newsletters/2026-10-21-newsletter/#route96)
