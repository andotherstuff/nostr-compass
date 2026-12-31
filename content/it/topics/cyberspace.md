---
title: "Protocollo Cyberspace"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace è un protocollo Nostr per uno spazio 3D condiviso, specificato nel [repository arkin0x/cyberspace](https://github.com/arkin0x/cyberspace) e associato al client ONOSENDAI. Gli eventi Nostr firmati posizionano oggetti nello spazio e registrano il movimento degli avatar come una catena di hop, ciascuno con una prova che i verificatori controllano.

## Oggetti e porte

Il [merge sugli oggetti trasportati](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e) rende parte del payload padre gli oggetti trasportati da un oggetto SNO. Una tabella radice risolve i posizionamenti con indirizzo `a` prima di qualsiasi recupero dai relay, con ciascuna voce indicizzata sotto la chiave dell'autore dell'oggetto portante. In questo modo la copia radice prevale su un riferimento recuperato. Una voce presente ma non valida produce un segnaposto e non avvia alcun recupero. Gli oggetti trasportati sono sigillati nella sacca e ripubblicare un oggetto da una sacca ne omette la tabella, a meno che l'utente non scelga diversamente.

Il [merge su porte e aspetti dei forzieri](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f) aggiunge le porte di kind `3341`. Ogni porta identifica una stanza a un'altezza specifica e la chiave della stanza deriva dalla chiave di posizione insieme a un segreto della porta. La sacca della stanza è sigillata e sono supportate porte multiple o annidate. La rotazione di una serratura DOVREBBE ruotare il segreto e risigillare la stanza. Un forziere usa il primo tag look ben formato per la sua forma chiusa o aperta, e un payload non valido lascia il forziere senza aspetto. I vettori di test per le porte attendono una prima implementazione.

Entrambe le modifiche erano proposte aperte a ottobre e ora sono testo normativo della specifica.

## Prove di movimento

La [revisione sui residui campionati](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879) modifica il commitment della prova di hop passando a residui modulari sigillati in un albero di Merkle con 16 aperture campionate. Un verificatore controlla residui della dimensione di una word senza ricostruire le radici di grandi dimensioni. Gli alberi e le chiavi di posizione restano invariati, e i nuovi tag `proof`, `mn` e `mp` sono obbligatori.

L'unica esenzione è un [elenco per ID esatto di hop legacy](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6) con 2658 ID di hop versione 1 che hanno superato l'audit pubblicato dal progetto, mentre 8 hop con esito negativo sono stati omessi. Non esiste alcun periodo di grazia basato sulla data. Il censimento di quell'audit ha letto un solo relay e non ha incluso un relay di feed, quindi l'elenco non dimostra una copertura storica completa.

I [vettori normativi di catene firmate](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1) fissano il verdetto, la posizione e il punto di fallimento per 158 catene di movimento sintetiche, di cui 140 da porting e 18 nuove. Un insieme separato di [vettori di riferimento non normativi per le prove di hop](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd) copre 7 hop del prover e 26 casi del verificatore, in modo che i porting in altri linguaggi possano confrontare le codifiche esatte. In caso di discrepanza, prevale il testo della specifica.

Questi merge modificano la specifica. Non mostrano quali client verifichino le nuove prove o renderizzino le porte, e non contengono alcuna affermazione sulle prestazioni hardware.

---

**Fonti primarie:**
- [Bozza sui marcatori di regione](https://github.com/arkin0x/cyberspace/pull/159)
- [Regole di ingresso nei dati firmati del mondo](https://github.com/arkin0x/cyberspace/pull/104)
- [Regole obbligatorie e opzionali del mondo](https://github.com/arkin0x/cyberspace/pull/105)
- [Servizi di chiavi e anteprime di oggetti cifrati](https://github.com/arkin0x/cyberspace/pull/70)
- [Repository della specifica Cyberspace](https://github.com/arkin0x/cyberspace)
- [Oggetti SNO trasportati nel payload padre](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [Porte e aspetti dei forzieri](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [Prove di hop con residui campionati](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [Elenco sottoposto ad audit degli ID di hop legacy](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [Vettori normativi di catene firmate](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [Vettori di riferimento portabili per le prove di hop](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**Menzionato in:**

- [Newsletter #55](/it/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [Newsletter #53: Cyberspace indicizza il movimento e i nomi dei costruttori](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [Newsletter #46](/en/newsletters/2026-10-28-newsletter/)
