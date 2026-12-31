---
title: "BUD-13: Blossom-uploads op basis van het pad"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 is een optionele Blossom-specificatie voor het uploaden van een blob met `PUT /<sha256>`, waarbij het pad de hexadecimale hash van de body in kleine letters bevat. De server berekent de hash van de exacte bytes die hij ontvangt. Bij een afwijkende hash retourneert hij `409 Conflict` en moet hij de blob verwerpen. Clients bevragen `OPTIONS /<sha256>`. Een server geeft ondersteuning aan wanneer zowel `Allow` als `Access-Control-Allow-Methods` de waarde `PUT` bevatten. Daarnaast definieert de specificatie optionele mirroring via `POST /<sha256>` vanaf externe bronnen. Route96 integreerde in zijn PR #101 een implementatie die de hash van elke upload vóór het vastleggen berekent in een door het verzoek beheerd tijdelijk bestand en legacy-endpoints behoudt. Op 22 november 2026 breidde het pull request met de [samengevoegde specificatie](https://github.com/hzrd149/blossom/pull/100) de Blossom-repository uit met [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) voor op hash geadresseerde uploads en optionele mirroring, en met [methodeontdekking](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery), zodat clients kunnen controleren welke bewerkingen een server ondersteunt.

## Primaire bronnen

- [hzrd149/blossom PR #100: BUD-13-voorstel](https://github.com/hzrd149/blossom/pull/100)
- [Samengevoegde BUD-13-specificatie](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: uploads op basis van het pad](https://github.com/v0l/route96/pull/101)

## Vermeld in

- [Nieuwsbrief #55](/nl/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Nieuwsbrief #45](/en/newsletters/2026-10-21-newsletter/#route96)
