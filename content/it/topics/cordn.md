---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn è un protocollo di messaggistica [MLS](/it/topics/mls/) assistito da coordinatori che opera su [ContextVM](/it/topics/contextvm/) e Nostr, sviluppato nel [repository di Cordn](https://github.com/Cordn-msg/cordn). È un progetto distinto da Concord nonostante il nome simile. Gli utenti possono pubblicare un KeyPackage di ultima risorsa su uno o più coordinatori in modo che altri possano invitarli.

## Dichiarazioni sui coordinatori tra dispositivi

I dispositivi di un utente condividono un meta-documento cifrato che contiene il KeyPackage di ultima risorsa e l'insieme dei coordinatori su cui è attualmente pubblicato. La [PR #12](https://github.com/Cordn-msg/cordn/pull/12), integrata il 30 ottobre, trasforma quell'insieme da unione cumulativa a dichiarazione di pubblicazione attuale. Adottare l'insieme di un peer sostituisce le dichiarazioni locali, incluse le revoche, in modo che i dispositivi collegati smettano di riportare in vita relazioni rimosse con i coordinatori.

Un campo `coordinators` assente indica una voce legacy o sconosciuta e NON DEVE essere interpretato come una revoca. Un array vuoto esplicito significa che il pacchetto non è pubblicato da nessuna parte. Per annullare completamente la pubblicazione, il dispositivo mantiene la stessa voce KeyPackage con un insieme di dichiarazioni vuoto. Quando una voce più recente contiene dichiarazioni, costituisce una rotazione esplicita e sostituisce quella precedente, mentre un semplice KeyPackage appena generato e non pubblicato non soppianta l'attuale superficie di invito.

Finché la propria pubblicazione non va a buon fine, un dispositivo con una revoca o rotazione locale non pubblicata rimanda l'adozione di un insieme di dichiarazioni meno recente proveniente da un peer. Ogni revoca corrisponde al precedente insieme esplicito di dichiarazioni meno quello nuovo, non a un marcatore locale mutabile.

I coordinatori irraggiungibili potrebbero ancora conservare una copia remota orfana. La revoca non dimostra che quella copia sia stata eliminata e la risoluzione automatica NON DEVE riadottarla. Una nuova aggiunta esplicita può riconciliarla in seguito. I client POSSONO abbinare una revoca adottata alla dismissione della copertura automatica, il che costituisce una politica locale.

La modifica consiste in testo di protocollo integrato e non corrisponde a una release di un client.

---

**Fonti primarie:**
- [Bozza sui segnali di gruppo live](https://github.com/Cordn-msg/cordn/pull/19)
- [Repository di Cordn](https://github.com/Cordn-msg/cordn)
- [PR #12 di Cordn](https://github.com/Cordn-msg/cordn/pull/12) - Insiemi di dichiarazioni sui coordinatori che convergono tra dispositivi

**Menzionato in:**

- [Newsletter #55](/it/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [Newsletter #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [Newsletter #52: Coordinatore Cordn e CVM ad hoc](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [Newsletter #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [Newsletter #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**Vedi anche:**
- [MLS (Message Layer Security)](/it/topics/mls/)
- [ContextVM](/it/topics/contextvm/)
