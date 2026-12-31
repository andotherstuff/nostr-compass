---
title: "NIP-88: Sondaggi"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88 è un NIP opzionale in bozza, integrato nel repository nostr-protocol/nips. Un sondaggio di kind 1068 inserisce la propria etichetta in `content` ed elenca le scelte come tag `option`, ciascuno dei quali abbina un ID alfanumerico a un'etichetta. I tag `relay` indicano dove inviare le risposte. `polltype` seleziona `singlechoice` (valore predefinito) o `multiplechoice`, mentre `endsAt` imposta il termine di chiusura.

Una risposta di kind 1018 fa riferimento al sondaggio con un tag `e` ed elenca gli ID scelti nei tag `response`. I client la pubblicano sui relay del sondaggio. I conteggi considerano un voto per chiave pubblica, usando il più recente entro i limiti del sondaggio. La prova di un voto per persona o il voto segreto richiedono meccanismi separati.

Fonte principale: il [testo di NIP-88](https://github.com/nostr-protocol/nips/blob/master/88.md). La Newsletter 45 tratta l'implementazione di Feather. La Newsletter 48 confronta il modo in cui Amethyst, noStrudel, Coracle e Wisp per iOS conteggiano le risposte.

## Fonti principali

- [NIP-88: Sondaggi](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Menzionato in

- [Newsletter #55](/it/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Newsletter #53: iris-kit condivide sondaggi, segnalazioni, articoli e un bridge per wallet Cashu](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Newsletter 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Newsletter 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
