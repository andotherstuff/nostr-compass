---
title: "BUD-13: Caricamenti Blossom basati su percorso"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 è una specifica opzionale di Blossom per caricare un blob con `PUT /<sha256>`, in cui il percorso contiene l'hash esadecimale in minuscolo del corpo. Il server calcola l'hash dei byte esatti che riceve. Se l'hash non corrisponde, restituisce `409 Conflict` e deve scartare il blob. I client interrogano `OPTIONS /<sha256>` e il supporto è indicato quando sia `Allow` sia `Access-Control-Allow-Methods` includono `PUT`. La specifica definisce anche il mirroring opzionale tramite `POST /<sha256>` da fonti remote. Route96 ha integrato nella propria PR #101 un'implementazione che calcola l'hash di ogni caricamento in un file temporaneo di proprietà della richiesta prima del commit e mantiene gli endpoint legacy. Il 22 novembre 2026, la pull request della [specifica integrata](https://github.com/hzrd149/blossom/pull/100) ha aggiunto al repository Blossom [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) per i caricamenti indirizzati tramite hash e il mirroring opzionale, insieme al [rilevamento dei metodi](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) per consentire ai client di verificare quali operazioni supporta un server.

## Fonti primarie

- [hzrd149/blossom PR #100: proposta BUD-13](https://github.com/hzrd149/blossom/pull/100)
- [Specifica integrata di BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: caricamenti basati su percorso](https://github.com/v0l/route96/pull/101)

## Menzionato in

- [Newsletter #55](/it/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#route96)
