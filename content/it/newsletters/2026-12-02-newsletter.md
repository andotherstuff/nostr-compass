---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**Questa settimana:** [Satori Desktop](#letdown2491-satori-desktop) sincronizza ogni bozza come event cifrato a sé stante. [GRAIN](#0ceanslim-grain) assegna a ciascun filtro di una richiesta multi-filtro a un relay un proprio limite. [White Noise](#marmot-protocol-mdk) aggiunge la firma remota alla sua CLI e al suo daemon.

## Notizie principali

### Satori Desktop 0.15.0 sincronizza le bozze come event NIP-37 cifrati {#letdown2491-satori-desktop}

Satori Desktop 0.15.0, rilasciato il 29 novembre, sincronizza le bozze come singoli event [NIP-37](/it/topics/nip-37/) cifrati. In caso di modifiche simultanee conserva entrambe le versioni e apre in sola lettura le bozze che non può modificare in sicurezza. Se un account ha una lista di relay privati `kind 10013`, Satori invia le bozze solo a quei relay. La release sostituisce inoltre un percorso di salvataggio a composer vuoto che poteva cancellare le bozze prima che venissero caricate. [Release di Satori Desktop](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 assegna a ogni filtro REQ un proprio limite {#0ceanslim-grain}

La release di GRAIN del 30 novembre, la 0.8.4, applica separatamente il [NIP-01](/it/topics/nip-01/) `limit` a ciascun filtro di un `REQ` multi-filtro, fino a `max_limit`; ciò corregge il limite di ricerca condiviso della 0.8.3, che lasciava a secco i filtri successivi. Quando un event sostituibile o indirizzabile è stato superato da uno più recente, il relay ora risponde `OK` `false` con un motivo `duplicate:`, e gli event eliminati restano bloccati. GRAIN inoltre raggruppa in batch le scritture sulle connessioni e indicizza le sottoscrizioni attive per autore, kind e tag ([release di GRAIN 0.8.4](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat aggiunge i DM NIP-17 e corregge l'handoff dalla mesh {#permissionlesstech-bitchat}

[Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) per le piattaforme Apple, rilasciato il 30 novembre, invia messaggi diretti [NIP-17](/it/topics/nip-17/) standard e conserva le copie per il mittente stesso destinate ai dispositivi collegati. [La versione 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) è seguita il 1° dicembre con correzioni per l'handoff dei DM da Bluetooth Low Energy a Nostr e per il fan-out verso i relay. Una [correzione nel codice sorgente](https://github.com/permissionlesstech/bitchat/pull/2149) del 2 dicembre ripiega sui server [Blossom](/it/topics/blossom/) predefiniti che accettano gli upload cifrati rifiutati dal server di Primal. Un server personalizzato configurato resta comunque esclusivo.

### Rust Nostr Dev Kit rilascia quattro correzioni di sicurezza {#nostrdevkit-nostr}

Il 28 novembre il Rust Nostr Dev Kit ha pubblicato crate con patch, e le applicazioni che si aggiornano ricevono quattro correzioni di sicurezza. `nostr` 0.45.8 rende più rigorosa la validazione di nome e dominio NIP-05 ([advisory sulla validazione NIP-05](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)), e `nostr-sdk` 0.45.7 applica il controllo di accesso NIP-42 ai DM gift-wrapped sul suo relay integrato ([advisory sull'accesso al relay integrato](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4 vincola le risposte NIP-46 al signer associato ([advisory sul vincolo delle risposte NIP-46](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Dopo la release 0.45.2 trattata in Compass #50, `nostr-browser-signer-proxy` 0.45.3 corregge la gestione dei token e aggiunge la validazione di host e origin ([advisory sul proxy del signer per browser](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### La CLI e il daemon di White Noise aggiungono la firma remota NIP-46 {#marmot-protocol-mdk}

La [release sorgente stabile di MDK 0.20.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0) del 1° dicembre aggiunge gli account remoti [NIP-46](/it/topics/nip-46/) al client a riga di comando `wn` e al daemon `wnd` ([implementazione già integrata](https://github.com/marmot-protocol/mdk/pull/3816)). `wn` può usare un signer remoto approvato senza importare la chiave privata dell'utente, e `wnd`, dopo un riavvio, riprende in modo indipendente ciascun account remoto salvato. Gli XCFramework Apple ora includono slice di librerie statiche. Le app Apple che aggiornano [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) hanno bisogno del wrapper Swift corrispondente e del relativo file privacy per mantenere nelle proprie build la dichiarazione sulla privacy dell'SDK.

## Release taggate

### Nostream 3.17 pubblica una lista dei membri NIP-43 opzionale {#cameri-nostream}

Nostream 3.17.0, rilasciato il 28 novembre, aggiunge una lista dei membri [NIP-43](/it/topics/nip-43/) attivabile su richiesta (opt-in). L'event firmato `kind 13534` si aggiorna dopo ingressi, uscite e richieste di scomparsa (vanish) accettate, fino a 10.000 voci. Il tag di protezione [NIP-70](/it/topics/nip-70/) limita l'invio dell'event, e i lettori possono vedere le chiavi elencate. La versione 3.17.1 conserva lo stato di ammissione e di vanish quando viene creata una fattura di rinnovo. [Implementazione della lista dei membri](https://github.com/cameri/nostream/pull/1199), [release 3.17.1](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### La prerelease Amber 7.0.0-pre6 raggruppa per app le approvazioni su desktop {#greenart7c3-amber}

Amber, un signer per Android e desktop, ha pubblicato la prerelease 7.0.0-pre6 il 27 novembre. È la prima build pubblicata che include la [correzione della sottoscrizione condivisa per relay](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). Su desktop, le richieste di approvazione ora arrivano in blocchi raggruppati per app e metodo, e gli utenti possono decidere per singola richiesta o per un'intera sezione. Il comando `amber switch-relays` salva i relay restituiti dal signer nel profilo CLI associato. La prerelease corregge inoltre le riconnessioni eccessive e i client Tor rimasti attivi su Android e desktop. [Note della prerelease di Amber](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 ritenta le richieste NIP-46 dopo la riconnessione {#mptfire-wisp}

Fire Wisp, un fork Android di Wisp, ha rilasciato la versione 1.3.7 il 1° dicembre. Dopo una riconnessione, ritenta le richieste [NIP-46](/it/topics/nip-46/) ancora in corso e corregge alcune race condition nelle sottoscrizioni. Adatta inoltre i timeout per Tor e mostra gli errori del signer all'interno del flusso dell'app. Le anteprime dei link sono ora disattivate per impostazione predefinita nei feed e nei DM, e chi le attiva in modalità Tor ottiene un recupero dei contenuti compatibile con Tor. Il fallback automatico a un server [Blossom](/it/topics/blossom/) pubblico è stato rimosso, quindi gli upload mostrano gli errori del server configurato, secondo le [note di rilascio di Fire Wisp 1.3.7](https://github.com/mptfire/wisp/releases/tag/v1.3.7).

### Sidecar 1.19.4 risponde alle note aperte nelle schede del browser {#dmnyc-sidecar}

Con la [versione 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3) del 30 novembre, l'estensione per browser di Sidecar ha aggiunto nella scheda Profilo gli elenchi dei silenziamenti pubblici e privati. [La versione 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4), rilasciata il 2 dicembre, può rispondere a una nota aperta nella scheda di un client web, con i tag root e reply [NIP-10](/it/topics/nip-10/) già compilati. I composer cambiano account senza perdere il testo già scritto, e **Check my note** mostra quali relay di scrittura hanno la nota pubblicata. I riferimenti agli event in uscita possono includere hint dei relay e la pubkey dell'autore a cui si riferiscono.

### Flotilla 1.16.0 amplia il feed social {#coracle-social-flotilla}

Flotilla è un client per gli spazi e la chat di Nostr, e la versione 1.16.0 è stata rilasciata il 26 novembre. Il suo feed social ora può mostrare i post a cui gli account che segui hanno messo like, che hanno ripostato o a cui hanno inviato uno zap. Le pagine profilo ora includono i post di un utente provenienti dagli spazi, e i link alle note possono aprire l'intero thread. La cronologia delle stanze non viene più scartata sulle pagine brevi, secondo le [note di rilascio di Flotilla 1.16.0](https://github.com/coracle-social/flotilla/releases/tag/1.16.0).

### Citrine 3.3.5 riduce l'attività in background su Android {#greenart7c3-citrine}

Citrine, un relay personale per Android, ha rilasciato la versione 3.3.5 il 27 novembre. L'intervallo di keepalive WebSocket passa da 5 a 60 secondi. Il client Tor integrato non prepara più in anticipo circuiti inattivi, usa meno padding e si arresta insieme al relay. La release inoltre raggruppa i log ed esegue la manutenzione programmata con minore frequenza. [Note di rilascio di Citrine 3.3.5](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 conserva statistiche e snapshot della directory tra un riavvio e l'altro {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0, rilasciato il 27 novembre, memorizza le statistiche di siti e autori in SQLite, separatamente dalla cache dei relay, che è sacrificabile. Salva inoltre l'ultimo snapshot della directory, così che le pagine della directory possano caricarsi durante la sincronizzazione con i relay dopo un riavvio. L'endpoint `/health` ora riporta i conteggi, mentre `STATS_PATH` stabilisce dove vengono archiviati i dati persistenti. Secondo le [note di rilascio di nsite Gateway 3.8.0](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0), in caso di downgrade dopo la migrazione lo storico dei contatori riparte da zero.

### L'adattatore TypeScript di Hashtree legge un archivio firmato di event insieme ai relay {#mmalmi-hashtree}

[Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3), rilasciato il 30 novembre, raggruppa le letture Blossom e le pubblicazioni dei ref nel suo helper remoto per Git, ripiegando su richieste singole con i server Blossom standard. La [release 0.5.57](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) del runtime TypeScript, del 2 dicembre, consente alle query e alle sottoscrizioni pubbliche di leggere, oltre ai relay, l'archivio Hashtree predefinito e firmato degli event, usando i normali filtri Nostr. La [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) può completare la ricerca della radice firmata dell'indice dell'archivio senza attendere il relay più lento.

### White Noise desktop aggiunge timer predefiniti per i messaggi a scomparsa e il reinvio dei messaggi {#marmot-protocol-whitenoise-linux}

La release desktop di White Noise per Linux del 27 novembre consente di impostare un timer predefinito per i messaggi a scomparsa nelle nuove chat e di reinviare i messaggi non andati a buon fine. Le risposte possono citare sondaggi e sticker. La build stabile del 26 novembre aveva aggiunto le note e le foto dei contatti conosciute localmente, oltre ai dettagli dei relay per ciascuna conversazione. Queste build riguardano l'app desktop per Linux, distribuita separatamente dai client mobili, come indicato nella [release v2026.11.27-build.2](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) e nella [release v2026.11.26-build.1](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1).

### Nostr Navigator 0.48.7 offre un pannello prototipo di White Noise Companion {#imattau-ncc-browser}

Nostr Navigator 0.48.7, rilasciato il 29 novembre, aggiunge un prototipo installabile di chat Marmot tramite l'estensione White Noise Companion. La versione 0.44.4 si limitava a passare la conversazione all'app White Noise separata. Il maintainer ha registrato un invito a un gruppo e uno scambio con citazione con White Noise Android in un emulatore isolato. Si installa da Settings, nella sezione Extensions. L'abbinamento multi-dispositivo, il roster e la sincronizzazione della cronologia restano esclusi dal prototipo. [Release desktop](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [test sull'emulatore](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [limiti residui](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 sposta il runtime WebAssembly in un worker del browser {#qntx-marmot}

La versione 0.6.0 della libreria Marmot di qntx, rilasciata il 30 novembre, sposta il runtime WebAssembly dal thread dell'interfaccia a un worker del browser e aggiunge la moderazione tipizzata dei gruppi. La precedente release 0.5.0 aveva già iniziato a passare gli allegati al runtime come dati binari. [Release della libreria](https://github.com/qntx/marmot/releases/tag/v0.6.0), [implementazione del worker del browser](https://github.com/qntx/marmot/pull/72)

### Quartz porta i payload del signer già predisposti fino all'approvazione {#vitorpamplona-quartz}

Quartz 2.32.0, la libreria Kotlin rilasciata il 28 novembre, estende il suo client Git NIP-34 ai vari target multipiattaforma ([release Quartz v2.32.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). Con la 2.33.0, rilasciata il 30 novembre, una richiesta NIP-55 su Android il cui payload di grandi dimensioni è già stato predisposto può portare quel riferimento dalla richiesta in background all'approvazione interattiva con un signer compatibile. Il signer evita così di trasferire di nuovo gli stessi dati ([release Quartz v2.33.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [pull request sul passaggio del payload al signer](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce limita l'autenticazione ai relay a ciascuna sincronizzazione {#hzrd149-applesauce}

Il toolkit TypeScript Applesauce ha pubblicato nuove release su npm il 30 novembre. `applesauce-relay` 7.2.0 conserva tra un'operazione e l'altra le identità di autenticazione ai relay già accettate, assegna a ogni sincronizzazione un proprio budget di autenticazione e aggiunge un `receiveFilter` separato per i relay protetti. `applesauce-extra` 7.4.1 mantiene i selettori dei chiamanti durante il recupero della cronologia dei gift wrap e dei DM legacy. Queste modifiche sono pensate per evitare richieste di verifica dell'identità non necessarie e per tenere gli event non pertinenti fuori dalla cronologia recuperata ([commit sull'ambito dell'autenticazione ai relay](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 su npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama aggiunge gli scacchi con risultati firmati {#formstr-hq-nostr-polls}

Pollerama 2.5.0, rilasciato il 29 novembre, aggiunge gli scacchi, giocabili in locale o tramite Nostr, con risultati firmati e punteggi Elo calcolati dal client. Partendo da un singolo risultato firmato, un verificatore può ricostruire la partita sulla scacchiera per confermare uno scacco matto o una patta prevista dal regolamento, mentre abbandoni e patte concordate richiedono le firme di entrambi i giocatori. I link di invito privati possono contenere una chiave che cifra le mosse, e la pubblicazione di un risultato valido per il rating rivela tale chiave, così che altri possano rivedere la partita ([release Pollerama v2.5.0](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0 verifica i pagamenti e limita il caricamento automatico dei media {#letdown2491-satori-android}

[Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0), rilasciato il 2 dicembre, rende Follows la vista predefinita e rimuove For You. Il client blocca immagini e anteprime provenienti da indirizzi della rete locale o servite tramite HTTP in chiaro, e attende un tocco prima di caricare le immagini nei DM. Verifica le invoice prima di pagarle e controlla repost e ricevute degli zap prima di mostrarli. La modalità anonima non rivela ai relay la chiave pubblica dell'account, nemmeno nelle richieste in coda.

### KithMoot desktop diagnostica le stanze salvate mancanti {#forgesworn-kithmoot}

Le release desktop di KithMoot del 2 dicembre aggiungono strumenti di aiuto per le stanze salvate che non compaiono. La [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) aggiunge **Run diagnostics**, e la [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) gli consente di controllare l'account con cui si è effettuato l'accesso e i segnalibri delle stanze salvate a partire da una schermata Chats vuota. Una volta ripristinato l'accesso all'account o al signer, **Retry room sync** fa ricomparire le stanze recuperate. La [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) carica le stanze salvate quando un relay restituisce record di segnalibri vuoti, situazione che in precedenza provocava un fuorviante errore di decifratura del signer.

### Self-Sown 1.1.0 raggruppa l'accesso con Nostr su Android {#shopstr-eng-self-sown}

[La release Android 1.1.0 di Self-Sown](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0) offre ai venditori opzioni separate per email, Google, Apple e Nostr. Scegliendo Nostr si può importare una chiave, collegare un signer remoto o creare una nuova chiave da venditore. Il [codice sorgente della release](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b) aggiunge anche un passaggio OAuth per dispositivi mobili. La release del 2 dicembre fornisce su GitHub un APK firmato e un app bundle.

### My Signet 0.33.0 migliora il ripristino del signer remoto {#forgesworn-signet-app}

[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0), rilasciato il 2 dicembre, apre link e codici QR [Nostr Connect](/it/topics/nip-46/) provenienti da altre app. Secondo le sue [note di rilascio firmate su Zapstore](https://zapstore.dev/apps/app.mysignet), l'app può associarsi di nuovo a un signer Heartwood che non riconosce più il telefono, mantenendo la stessa identità e i dati locali. Ora l'app spiega perché un codice di associazione è stato rifiutato.

### ZephCore-BitChat collega MeshCore ai telefoni Bitchat nelle vicinanze {#jooray-zephcore-bitchat}

[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat), rilasciato il 26 novembre, è il primo firmware pubblico per un bridge basato su Zephyr che permette ai telefoni Bitchat nelle vicinanze di scambiare messaggi del canale pubblico #mesh con MeshCore. Un companion MeshCore si collega via USB o UART, mentre i telefoni si collegano tramite Bluetooth Low Energy. Un ambito regionale opzionale limita le zone in cui il bridge inoltra quei messaggi. Il maintainer riferisce di aver verificato il funzionamento end-to-end su un dispositivo Heltec usando la CLI e l'app Android. Gli altri target sono stati sottoposti solo a controlli di build e a test sull'host.

### nostr-status-lastfm aggiunge ListenBrainz come sorgente del brano in riproduzione {#mattn-nostr-status-lastfm}

[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23), rilasciato il 27 novembre, aggiunge [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) come ulteriore sorgente del brano in riproduzione, accanto a Last.fm. Questo piccolo strumento self-hosted pubblica il brano corrente del player come [event di stato kind 30315](/it/topics/nip-38/) Nostr, che può alimentare una dashboard o la visualizzazione dello stato del profilo. La release fornisce build per Linux, macOS e Windows.

## In sviluppo

### few.chat permette ai peer di reinviare le modifiche di gruppo MLS mancanti {#941design-few-chat}

few.chat è un client Marmot per browser. Le modifiche del 30 novembre sono nel codice sorgente e non sono ancora incluse in una release. Permettono ai peer di inviare, tramite un relay configurato in comune, le modifiche di gruppo MLS originali e firmate quando non sono presenti nella normale cronologia dei relay. Il peer che le fornisce conserva fino a cinque transizioni e ha bisogno dello stato di partenza del richiedente. I nuovi profili di gruppo richiedono client compatibili, entrare in un gruppo con il nuovo profilo rende rischioso il downgrade e i gruppi esistenti mantengono i profili precedenti, come riportato nel [commit sul recupero](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) e nel [changelog del progetto](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md).

### BitPolito Hub aggiunge con Marmot la presenza in ufficio e le richieste al campanello {#giancpl-bitpolito-app}

Il 26 novembre, il codice sorgente di BitPolito Hub ha aggiunto MarmotKit alla sua app nativa Android per il coordinamento del team, introducendo la presenza in ufficio condivisa e le richieste al campanello. Un membro presente in ufficio conferma di aver ricevuto la richiesta, dopodiché il membro in arrivo conferma l'ingresso. L'anteprima nel browser simula questo flusso. Il comportamento in background e dei relay su dispositivi Android reali era ancora in attesa di una fase pilota, e il lavoro non ha ancora un tag, secondo il [commit di MarmotKit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) e il [README del progetto](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md).

### NostrAuction aggiunge un avviso per l'ultimo blocco nelle aste basate sull'altezza di blocco {#thebutterzone-nostrauction}

Il 25 novembre NostrAuction ha pubblicato il suo primo annuncio pubblico di repository firmato secondo NIP-34. Un aggiornamento del codice sorgente del 28 novembre aggiunge un suono opzionale che viene riprodotto quando la pagina è in primo piano e a un'asta basata sull'altezza di blocco manca un solo blocco. Il visualizzatore web segue le risposte kind 1 e kind 1111 alle note e legge le altezze di blocco da un WebSocket di Mempool. Non ha una release con tag e non verifica le firme in modo indipendente sul client, secondo il [commit dell'avviso](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) e l'[annuncio firmato del repository](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr).

### Amethyst aggiunge una inbox Git e parole silenziate condivise {#vitorpamplona-amethyst}

La dashboard Git di Amethyst si apre sulla sua [inbox Needs you](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c). L'inbox mette in evidenza gli elementi aperti, non in bozza, che coinvolgono l'utente, se qualcun altro è intervenuto dopo l'ultima azione dell'utente stesso. Agire sull'elemento lo segna come letto.

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) permette agli utenti di pubblicare liste di parole e di iscriversi alle liste. Le parole delle liste a cui si è iscritti nascondono i post che le contengono. Amethyst cifra le iscrizioni di ciascun utente con NIP-44. Entrambe le modifiche sono nel codice sorgente di Amethyst e attendono una release dell'app.

### Alby Hub rifiuta le richieste al wallet scadute {#getalby-hub}

Due modifiche ad Alby Hub sono state unite il 1° dicembre e sono disponibili solo nel codice sorgente. L'hub rifiuta le richieste NIP-47 con timestamp scaduti prima di salvarle o eseguirle, il che copre il caso di una richiesta di pagamento che un relay consegna in ritardo ([pull request sulla scadenza delle richieste](https://github.com/getAlby/hub/pull/2755)). Inoltre, la creazione, il regolamento e l'annullamento delle hold invoice diventano permessi della connessione al wallet distinti dalla normale creazione di invoice ([pull request sui permessi per le hold invoice](https://github.com/getAlby/hub/pull/2760)).

### diVine ripristina le sottoscrizioni al signer remoto dopo le riconnessioni {#divinevideo-divine-mobile}

Il 1° dicembre diVine ha [corretto le riconnessioni su mobile](https://github.com/divinevideo/divine-mobile/pull/11711), in modo che l'app ripristini la sottoscrizione al signer [NIP-46](/it/topics/nip-46/) e reinvii le richieste perse dopo essersi rimessa in pari. Una [gestione degli errori](https://github.com/divinevideo/divine-mobile/pull/11709) separata ora segnala un rifiuto di cifratura prima che la richiesta vada in timeout.

Un [merge del 2 dicembre](https://github.com/divinevideo/divine-mobile/pull/11732) fa sì che la schermata di una serie consideri solo i propri episodi quando mostra il conteggio, elenca i video e li riproduce in sequenza.

### Shopstr mette in coda gli event che nessun relay accetta {#shopstr-eng-shopstr}

Una [correzione unita il 1° dicembre](https://github.com/shopstr-eng/shopstr/pull/753) nel marketplace per browser di Shopstr conta quanti relay accettano un event in uscita. In precedenza, un relay irraggiungibile poteva essere conteggiato come consegna riuscita. Le pubblicazioni normali, i nuovi tentativi e i messaggi gift-wrapped conservano o mettono in coda l'event quando nessun relay lo accetta. Un nuovo tentativo riuscito lo rimuove dalla coda. La messa in coda dopo zero consegne può comportare la richiesta di una firma aggiuntiva da parte di un signer di tipo estensione o bunker.

## Nuovi progetti

### Pinosu sincronizza gli abbonamenti ai feed RSS e i segnalibri tramite Nostr {#pinosu}

Pinosu, un lettore RSS e Atom per Android con segnalibri, ha raggiunto la release stabile 1.0 il 29 novembre, seguita dalla versione 1.2 il 30 novembre. Gli abbonamenti ai feed si sincronizzano come event NIP-78 kind 30078, mentre i segnalibri si sincronizzano come event kind 39701. I feed in sé restano RSS e Atom. Pinosu usa un signer Android NIP-55. [Release 1.0 di Pinosu](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [release firmata dallo sviluppatore](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure porta i gruppi Marmot in beta su Android {#hagakure}

Il 28 novembre Hagakure ha pubblicato il suo primo snapshot pubblico del codice sorgente, con licenza MIT, e la sua prima release Android su Zapstore, la versione 0.2.4. I gruppi sicuri sono in beta. Il codice usa un fork dell'implementazione Kotlin di Marmot, riconosce il componente account-devices di White Noise e verifica le prove di identità degli account. Lo sviluppatore segnala il ripristino della gestione degli inviti di White Noise, mentre una compatibilità più ampia non ha conferme indipendenti, secondo la [scheda su Zapstore](https://zapstore.dev/apps/dev.hagakure.app), la [release firmata dallo sviluppatore](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) e lo [snapshot del sorgente](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286).

### nostter deck porta i feed multicolonna sul web e sul desktop {#snowcait-nostter-deck}

nostter deck 1.0.0, rilasciato il 30 novembre, è un nuovo progetto gemello del client nostter, costruito attorno a feed multicolonna personalizzabili. I pacchetti desktop includono un sistema di aggiornamento. Coprono Windows x64, i Mac con Apple Silicon, i Mac Intel e Linux x64 basato su Debian. [Release di nostter deck 1.0.0](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris salva link e pubblica evidenziazioni da macOS {#flyingisawol-boris}

Boris è un'app macOS per Apple Silicon che permette di salvare link web e di pubblicare evidenziazioni e segnalibri. La prima release, la 0.1.0, è arrivata il 27 novembre, e la 0.1.1 ha aggiunto la firma remota il 1° dicembre. Il Portachiavi di macOS conserva l'abbinamento. Il signer custodisce la chiave privata e decifra i segnalibri privati. Un'estensione per browser opzionale salva i link, come indicato nella [release v0.1.1](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) e nella [release v0.1.0](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0).

### Noscat usa i gruppi Marmot per gestire una mesh privata di dispositivi {#letdown2491-noscat}

Noscat 0.8.0 e 0.8.1 sono state rilasciate il 29 novembre. I gruppi MLS di Marmot coordinano l'appartenenza a una mesh privata di dispositivi, mentre il traffico vero e proprio viaggia su percorsi FIPS e QUIC separati. La versione 0.8.0 può riammettere un dispositivo rimasto troppo indietro o che ha perso un fork del gruppo. Usa NIP-77 per recuperare il ritardo sui relay compatibili. La versione 0.8.1 corregge le prime connessioni instradate tramite relay e richiede l'aggiornamento di entrambe le parti, secondo la [release v0.8.0](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) e la [release v0.8.1](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero replica gli ordini Mostro sui canali Telegram {#mostrop2p-pregonero}

Pregonero 0.1.0, rilasciato il 30 novembre, replica gli ordini peer-to-peer pubblici di Mostro nei canali Telegram. Legge gli event degli ordini dai relay e collega ogni post al client web di Mostro. Pregonero rimuove i post relativi a ordini presi, annullati o scaduti. Ogni cinque minuti controlla lo stato dei relay e, se tutti i relay sono irraggiungibili, mantiene i post esistenti, come descritto nella [release v0.1.0](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0).

### Lo Scheduler DVM di Nmail pubblicizza un servizio di programmazione {#nogringo-scheduler-dvm}

Lo Scheduler DVM di Nmail ha pubblicato il suo codice sorgente il 28 novembre e un annuncio di servizio NIP-89 firmato il 30 novembre, senza alcuna release con tag. Un client invia un event già firmato in un job cifrato di kind 5905, con un timestamp futuro e i relay di destinazione, e il servizio mette in coda la pubblicazione senza che il client debba restare online. Il README fissato documenta gli aggiornamenti di stato di kind 7000 e l'annullamento tramite kind 5. La consegna programmata non è ancora stata testata ([README fissato dello Scheduler DVM](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [annuncio firmato dell'handler](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer rilascia un'estensione per browser riscritta {#plebeianapp-plebeian-signer-v3}

Il [Plebeian Signer riscritto](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) ha pubblicato le build per Chrome e Firefox su GitHub il 2 dicembre. La sua [documentazione del sorgente](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md) descrive un vault protetto da passphrase per più identità Nostr, approvazioni di firma per singolo sito e avvisi per gli ordini e le aste di Plebeian. Le chiavi e i fondi Cashu dell'estensione originale restano in quell'estensione. I maintainer segnalano che la sua implementazione di secp256k1 non è stata sottoposta ad alcun audit indipendente.

### Payrelay misura l'uso del relay e sponsorizza i follow dei membri {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) è un nuovo relay basato su Khatru, il cui codice sorgente è apparso il 27 novembre. I membri paganti alimentano un saldo, e una quota di ogni ricarica confluisce in un fondo separato che copre una parte dell'uso del relay da parte degli account da loro seguiti. I lettori esterni a questi gruppi possono leggere finché il relay ha capacità disponibile. Le risposte brevi offrono loro un modo limitato per contattare un membro pagante. Un [aggiornamento del sorgente del 2 dicembre](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4) stima quanto durerà una ricarica in base alla crescita degli event memorizzati man mano che il membro continua a pubblicare.

### Nostr Business Card trasforma un profilo pubblico in una scorciatoia sulla schermata Home {#dmcarrington-nostr-business-card}

Nostr Business Card ha pubblicato il suo codice sorgente il 2 dicembre e dispone di una [web app pubblica](https://nostr-business-card.vercel.app/). Un npub incollato oppure un signer fornisce la chiave pubblica per il biglietto, e la pagina recupera i campi del profilo dai relay pubblici. Ogni biglietto ha un proprio link e una propria icona sulla schermata Home. Il suo codice QR apre il profilo in Primal. Il [sorgente](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md) documenta il supporto a browser, Amber e signer remoti.

### nostr-agent-bridge collega i DM NIP-17 a un assistente locale {#smartalb-nostr-agent-bridge}

nostr-agent-bridge ha pubblicato tre versioni alpha il 2 dicembre, la più recente delle quali è la [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha). Il bridge apre connessioni in uscita verso i relay, così che un proprietario possa dialogare da un client [NIP-17](/it/topics/nip-17/) con un assistente a riga di comando in esecuzione in locale. Tiene traccia dei messaggi già elaborati per evitare di gestire due volte un DM quando più relay lo consegnano. Il [README del progetto](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) riporta che i test automatici non coprono ancora il trasporto tramite relay reali.

### Nostr for Home Assistant traccia l'attività dei profili pubblici {#mroxso-ha-nostr}

Nostr for Home Assistant porta l'attività dei profili Nostr pubblici nelle dashboard e nelle automazioni di Home Assistant. La [versione 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1), rilasciata il 28 novembre dopo la v0.1.0 iniziale, si installa come repository personalizzato di HACS. Ogni profilo pubblico aggiunto diventa un dispositivo con sensori per post, risposte, like, repost e zap. Il README della v0.1.1 afferma che le [ricevute zap](/it/topics/nip-57/) vengono conteggiate senza verificarle presso il servizio LNURL del destinatario, per cui i totali possono includere ricevute false.

### gittr-git-bridge offre ai repository Nostr un remote Git {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge offre ai repository annunciati su Nostr un remote Git raggiungibile tramite SSH o HTTPS, così gli sviluppatori possono usare gli strumenti Git a cui sono abituati. Il bridge conserva su disco repository bare. Gli annunci di repository e gli event di stato [NIP-34](/it/topics/nip-34/) permettono ai client Nostr di trovare ciascun repository e di seguirne gli aggiornamenti. Il [codice sorgente del bridge e la relativa documentazione](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0) sono stati pubblicati su GitHub il 29 novembre.

### Mostromancer genera la configurazione di un nodo Mostro {#mostrop2p-mostromancer}

Mostromancer è una procedura guidata web che genera una configurazione per eseguire un nodo sul mercato Mostro, basato su Nostr. Pubblicato nel [repository dei sorgenti](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22) il 25 novembre, produce uno script shell oppure una configurazione cloud-init. Gli operatori possono riutilizzare un nodo LND esistente oppure generare un deployment che include LND insieme a Mostro. La configurazione consigliata genera la chiave Nostr del nodo direttamente sul server.

### Golazo monitora gli obiettivi di finanziamento di Mostro a partire da report firmati pubblicati sui relay {#mostrop2p-golazo}

Golazo è una bacheca di avanzamento che confronta le statistiche mensili di Mostro con gli obiettivi di finanziamento dello sviluppo che il progetto ha pubblicato. La prima versione della bacheca, unita il 27 novembre con la [pull request #1](https://github.com/MostroP2P/golazo/pull/1), è un frontend statico che recupera da Nostr le statistiche Bestiario già esistenti. Verifica il firmatario atteso e le firme, confronta l'hash del payload con l'indice firmato e poi misura i dati mensili rispetto agli obiettivi. I mesi parziali restano provvisori finché non arrivano i dati di chiusura.

## Lavori su protocollo e specifiche

### Marmot vincola la chiave di un dispositivo appena collegato alla sua foglia MLS {#marmot-device-linking}

Un merge del 25 novembre nella specifica Marmot lega la chiave di firma dei tag di un nuovo dispositivo all'MLS Add che lo introduce. Grazie a questo vincolo, una successiva rimozione può identificare la foglia giusta del dispositivo. [Vincolo della chiave del dispositivo](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot rende visibili gli ostacoli al collegamento dei dispositivi nei gruppi {#marmot-device-link-blockers}

Un merge del 30 novembre mostra a ogni membro il motivo, a livello di gruppo, per cui l'attivazione è bloccata. Gli amministratori possono vedere quali account la stanno ancora bloccando, e l'inventario dei collegamenti `kind 477` include anche le chat chiuse. [Inventario dei collegamenti e avvisi di idoneità](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot fornisce ai client degli amministratori una regola di attivazione automatica {#marmot-device-auto-activation}

Un secondo merge del 30 novembre prevede che il client di un amministratore attivi gli account-devices non appena tutte le foglie del gruppo ne dichiarano il supporto. Prima dell'attivazione, il client attende un intervallo casuale e ricontrolla l'idoneità. [Regola di attivazione automatica](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 chiarisce quando i relay inviano le sfide di autenticazione {#nip-42-authentication-timing}

Un [aggiornamento di NIP-42](https://github.com/nostr-protocol/nips/pull/2563) del 2 dicembre stabilisce che i relay che dichiarano `auth_required: true` devono inviare una sfida `AUTH` subito dopo la connessione. I client dovrebbero attenderla prima di inviare richieste o event. I relay che [richiedono l'autenticazione](/it/topics/nip-42/) solo per alcune richieste o scritture possono comunque inviare la sfida al momento del bisogno.

### Una proposta per NIP-5A consente la compressione dopo la verifica del blob {#nip-5a-gateway-compression}

Un gateway nsite potrebbe negoziare la compressione HTTP dopo aver verificato un blob Blossom. L'hash firmato del percorso continuerebbe a identificare i byte originali, mentre la lunghezza della risposta rifletterebbe i dati codificati. [Emendamento sulla compressione nei gateway](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 aggiunge set di silenziamento condivisibili {#nip-51-shareable-mute-sets}

Un [aggiornamento di NIP-51](https://github.com/nostr-protocol/nips/pull/2564) del 2 dicembre aggiunge [set di silenziamento](/it/topics/nip-51/) indirizzabili `kind 30029` per pubkey, hashtag, parole e thread. Una lista sostituibile `kind 10026` contiene tag `a` che puntano ai set che l'utente applica insieme ai propri silenziamenti personali. I curatori possono cambiare ciò che vedono gli iscritti modificando un set. NIP-51 chiede ai curatori di descrivere cosa nasconde il set e in che modo vengono scelte le voci. [Amethyst](#vitorpamplona-amethyst) usa i due kind per le liste di parole nel suo ramo di sviluppo.

### NIP-D5 propone prove DNSSEC per gli indirizzi di pagamento BIP 353 {#nip-d5-dnssec-proofs}

La proposta NIP-D5 definisce event di kind 9364 che incorporano record firmati con DNSSEC sotto forma di dati RFC 9102. I lettori, compresi i client che girano nel browser, potrebbero così verificare un'associazione storica tra un indirizzo BIP 353 e un'offerta BOLT12 a partire dalla catena salvata, nei limiti del suo periodo di validità. L'autore ha pubblicato uno zap dimostrativo usando l'[event di kind 9736](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) previsto dalla proposta e un [event di prova firmato](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Entrambe le firme Nostr sono risultate valide, mentre le prove DNSSEC e di pagamento non sono state testate. Il [formato dell'event DNSSEC](https://github.com/nostr-protocol/nips/pull/2560) resta una questione aperta.

### NIP-5E propone l'aggregazione SELECT lato relay {#nip-5e-select}

Una proposta NIP-5E ancora aperta aggiunge una richiesta SELECT con cui si chiede ai relay di eseguire aggregazioni sugli event tramite espressioni JMESPath. I client possono richiedere campioni di prova, che li aiutano a confrontare o combinare i risultati di più relay e possono smascherare campioni falsificati. Secondo la [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557), i campioni non offrono però alcuna prova di completezza quando un relay omette degli event.

### Marmot definisce in bozza kind di messaggio per gli agenti nelle chat {#marmot-agent-items}

Un merge del 28 novembre ha introdotto `kind 1201` per chiamate a strumenti, approvazioni e altri elementi tipizzati degli agenti, oltre a `kind 1202` per risposte e controlli. I normali interventi testuali degli agenti restano `kind 9`. [Formati dei messaggi degli agenti](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot adotta la funzionalità di chat con agenti {#marmot-agent-adoption}

Un secondo merge del 28 novembre ha adottato la funzionalità nella specifica Marmot. Compass #50 aveva trattato l'implementazione in MDK. La specifica lascia l'autorizzazione al client o al runtime e considera puramente informativi i diritti degli agenti mostrati a schermo. [Adozione della chat con agenti](https://github.com/marmot-protocol/marmot/pull/525)

## Approfondimento NIP: canali pubblici e messaggi di chat

I canali [NIP-28](/it/topics/nip-28/) e i messaggi di chat [NIP-C7](/it/topics/nip-c7/) trasportano entrambi conversazioni, ma con kind e tag diversi. Una query `kind 9` non trova nessuna trascrizione NIP-28, perché i messaggi dei canali sono `kind 42` e individuano la propria stanza tramite un tag `e`. [Specifica NIP-C7](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### Canali pubblici NIP-28 {#nip-28}

Christopher David ha aggiunto NIP-28 nel settembre 2022 per dare un formato definito alle chat room pubbliche. La bozza, che è opzionale, ora è contrassegnata come non raccomandata e rimanda gli implementatori a NIP-29. [Commit di Christopher David che aggiunge NIP-28](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

Un event `kind 40` crea un canale con metadati JSON. Il suo ID dell'event funge anche da ID del canale. `kind 41` aggiorna quei metadati e dovrebbe provenire dalla stessa chiave. Un messaggio `kind 42` fa riferimento a `kind 40` in un tag `e` contrassegnato come `root`, e una risposta aggiunge un tag `reply` `e` per il messaggio padre più un tag `p` per il suo autore. [Kind degli event NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filtrare per `kind 42` e per l'ID del canale in `#e` restringe la query sulla cronologia. I relay hint indicano dove cercare. I messaggi con riferimenti root malformati non possono essere collocati con sicurezza. `kind 43` e `kind 44` nascondono un messaggio o silenziano un utente lato client, diventano pubblici una volta diffusi e non comportano alcun requisito di applicazione da parte dei relay. [Relay hint e moderazione in NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Il messaggio kind 42 del 1° dicembre è testo in chiaro pubblico. Il suo unico tag `e` punta a `kind 40` che inizia con `79fd1c61`, con un relay hint vuoto e il marcatore `root`, e quel messaggio padre è stato verificato separatamente. Entrambi i messaggi di esempio riportati qui sono stati recuperati da nos.lol, e ciascun `id` corrisponde all'hash SHA-256 della relativa serializzazione NIP-01, con una `sig` valida secondo BIP-340 per il relativo `pubkey`. La firma vincola il contenuto e i tag alla chiave di firma. `created_at` è l'orario di creazione dichiarato, espresso in secondi Unix. [Validazione degli event NIP-01](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

```json
{
  "kind": 42,
  "id": "31e6b09db7952c193d994f4b92ec410ed275347bfa12486956784d2ff677f8b0",
  "pubkey": "480f0f56b94f11d2d3923272760ab6a3e840f7a9e20edbb8edb0296f177f6c69",
  "created_at": 1796129546,
  "tags": [
    [
      "e",
      "79fd1c61d1785466c23a9eaf1a553fc22d60488f54c2b37dff2ce5a3cc3ae681",
      "",
      "root"
    ]
  ],
  "content": "なんか話そう",
  "sig": "4362c9aff09e186db16662f4d99ec1b13986f921cf0bf17a0af0de912f8703f8b1d1829bd0bd40e358b30d072c0ac4f20ac24a3302740fa28d644bbdbf3f3393"
}
```

### Messaggi di chat NIP-C7 {#nip-c7}

Hodlbod ha separato la chat da NIP-29 spostandola in NIP-C7 nel novembre 2024. Una vista di chat recupera `kind 9` come flusso di messaggi. Un tag `q` può citare un messaggio padre tramite il suo ID, un relay hint facoltativo e la chiave del suo autore. [Commit che separa la chat in NIP-C7](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

Un tag `q` non contiene alcun indirizzo di stanza e non può dimostrare che il messaggio padre esista, quindi i client dovrebbero validare qualsiasi messaggio padre recuperato e mostrare un fallback chiaro per i riferimenti malformati. NIP-29 colloca `kind 9` in un gruppo tramite un tag `h`, il relay che lo ospita e la policy di gruppo di quel relay. NIP-C7 da solo non definisce né un indirizzo di stanza né l'accesso in lettura. [Gruppi basati su relay NIP-29](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

La risposta kind 9 del 27 novembre risponde a una domanda sulle notifiche di Anagram su Android. Il suo tag `a` punta a una definizione di comunità NIP-72 (`34550:`), una convenzione dei client per `kind 9`. Il suo tag `q` punta a un messaggio padre `kind 9` che inizia con `2f4dd904`, con relay hint `wss://relay.nostr.com/` e la chiave dell'autore del messaggio padre. La risposta e il messaggio padre sono stati entrambi recuperati da nos.lol e verificati, ed entrambi sono testo in chiaro pubblico. [Comunità moderate NIP-72](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

```json
{
  "kind": 9,
  "id": "926cd71470c07546144bd325018106fda982fbe6b54b186b5227b73fa0801714",
  "pubkey": "29e764dceac9a27cef83c2e13b72c6e1b000de2c47a5fce77e54611491595a36",
  "created_at": 1795786742,
  "tags": [
    [
      "a",
      "34550:c1fc7771f5fa418fd3ac49221a18f19b42ccb7a663da8f04cbbf6c08c80d20b1:c609a674-94c2-4af3-a810-ffbbdd7ac4cb"
    ],
    [
      "q",
      "2f4dd904b3d1dfe759374e64b33c6487b2d33c933a7c1163b1f2168cbb1e1608",
      "wss://relay.nostr.com/",
      "6c273d00ba7e5246147bb6028667d8f6c348ccb759fa0918e795aea6d47e1fe5"
    ]
  ],
  "content": "yes,\nif you have relays added to Settings -> Notifications\nIf there is no relay selected then there will be no forgrond service",
  "sig": "d45b175f12c8018442e250f3f69ef352ec3ac67742bd30c813e3b08d83503a72ac719b19427aed5f64573baa879074cc9d012015ede1bdce3366a6c8e16950e7"
}
```

### Come funzionano insieme {#public-channels-and-chat-messages}

Un client che supporta entrambi legge i marcatori `root` `e` su `kind 42` e le citazioni `q` su `kind 9`. Modificare un kind o un tag cambia l'ID e invalida la firma, quindi una vista combinata dovrebbe conservare ogni event così come è stato firmato, insieme alla sua fonte. [Specifica NIP-28 a revisione fissata](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) e [specifica NIP-C7 a revisione fissata](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implementazioni

Smirk v0.3.3 legge le stanze NIP-28 e invia risposte, una funzionalità introdotta da un [commit del 28 novembre](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) e distribuita con la [release v0.3.3](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3). Flotilla 1.16.0 pubblica `kind 9` con contesto `h` e citazioni `q` nel suo [codice di pubblicazione](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142). Il codice di Grimoire, allo stato di un commit del 27 novembre, visualizza un puntatore `q` come citazione annidata solo quando il messaggio padre è a sua volta `kind 9`. [Renderer dei messaggi di chat di Grimoire](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
