---
title: "NIP-88 : Sondages"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88 est un NIP optionnel à l'état de brouillon, fusionné dans le dépôt nostr-protocol/nips. Un sondage de kind 1068 place son intitulé dans `content` et énumère les choix sous forme de tags `option`, chacun associant un identifiant alphanumérique à un libellé. Les tags `relay` indiquent où envoyer les réponses. `polltype` sélectionne `singlechoice` (par défaut) ou `multiplechoice`, et `endsAt` fixe l'échéance.

Une réponse de kind 1018 référence le sondage avec un tag `e` et indique les identifiants choisis dans des tags `response`. Les clients la publient sur les relais du sondage. Le dépouillement compte un vote par clé publique, en retenant le plus récent dans les limites du sondage. La preuve d'un vote par personne ou le scrutin secret nécessite des mécanismes distincts.

Source principale : le [texte du NIP-88](https://github.com/nostr-protocol/nips/blob/master/88.md). Le bulletin 45 traite de l'implémentation dans Feather. Le bulletin 48 compare la manière dont Amethyst, noStrudel, Coracle et Wisp pour iOS comptabilisent les réponses.

## Sources principales

- [NIP-88 : Sondages](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Mentionné dans

- [Bulletin n° 55](/fr/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Bulletin n° 54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Bulletin n° 53 : iris-kit partage sondages, signalements, articles et un pont vers un portefeuille Cashu](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Bulletin n° 49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Bulletin 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Bulletin 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
