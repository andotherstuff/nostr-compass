---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**Deze week:** [Satori Desktop](#letdown2491-satori-desktop) synchroniseert elk concept als een eigen versleuteld event. [GRAIN](#0ceanslim-grain) geeft elk filter in een relay-verzoek met meerdere filters een eigen limiet. [White Noise](#marmot-protocol-mdk) voegt ondertekening op afstand toe aan zijn CLI en daemon.

## Topverhalen

### Satori Desktop 0.15.0 synchroniseert concepten als versleutelde NIP-37-events {#letdown2491-satori-desktop}

Satori Desktop 0.15.0, uitgebracht op 29 november, synchroniseert concepten als afzonderlijke versleutelde [NIP-37](/nl/topics/nip-37/)-events. Na gelijktijdige bewerkingen blijven beide versies bewaard, en concepten die het programma niet veilig kan bewerken, worden in alleen-lezenmodus geopend. Als een account een lijst met privérelays (`kind 10013`) heeft, stuurt Satori concepten alleen naar die relays. De release vervangt ook een manier van opslaan vanuit een lege composer, waardoor concepten gewist konden worden voordat ze geladen waren. [Release van Satori Desktop](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 geeft elk REQ-filter een eigen limiet {#0ceanslim-grain}

GRAIN 0.8.4, uitgebracht op 30 november, past een afzonderlijke [NIP-01](/nl/topics/nip-01/) `limit` toe op elk filter in een `REQ` met meerdere filters, tot `max_limit`. Dat verhelpt de gedeelde zoeklimiet in 0.8.3, die latere filters liet verhongeren. Wanneer een vervangbaar of adresseerbaar event achterhaald is door een nieuwere versie, antwoordt de relay nu met `OK` `false` en als reden `duplicate:`, terwijl verwijderde events geblokkeerd blijven. GRAIN bundelt daarnaast schrijfacties naar verbindingen en indexeert live-abonnementen op auteur, kind en tag ([release van GRAIN 0.8.4](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat voegt NIP-17-DM's toe en herstelt overdracht vanuit het mesh-netwerk {#permissionlesstech-bitchat}

[Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) voor Apple-platforms, uitgebracht op 30 november, verstuurt privéberichten volgens de [NIP-17](/nl/topics/nip-17/)-standaard en bewaart kopieën voor de afzender zelf, zodat gekoppelde apparaten ze ook hebben. [Versie 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) volgde op 1 december met fixes voor de overdracht van DM's van Bluetooth Low Energy naar Nostr en voor de fan-out naar relays. Na een [fix in de broncode](https://github.com/permissionlesstech/bitchat/pull/2149) van 2 december valt Bitchat terug op de standaard [Blossom](/nl/topics/blossom/)-servers, die de versleutelde uploads accepteren die de server van Primal weigerde. Is er een eigen server geconfigureerd, dan wordt alleen die gebruikt.

### Rust Nostr Dev Kit brengt vier beveiligingsfixes uit {#nostrdevkit-nostr}

De Rust Nostr Dev Kit publiceerde op 28 november gepatchte crates; applicaties die updaten, krijgen vier beveiligingsfixes. `nostr` 0.45.8 maakt de validatie van NIP-05-namen en -domeinen strenger ([beveiligingsadvies over NIP-05-validatie](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)), en `nostr-sdk` 0.45.7 dwingt op de ingebouwde relay NIP-42-toegangscontrole af voor gift-wrapped DM's ([beveiligingsadvies over toegang tot de ingebouwde relay](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4 bindt NIP-46-antwoorden aan de gekoppelde signer ([beveiligingsadvies over de binding van NIP-46-antwoorden](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Na de release 0.45.2 die in Compass #50 aan bod kwam, repareert `nostr-browser-signer-proxy` 0.45.3 de afhandeling van tokens en voegt het validatie van host en origin toe ([beveiligingsadvies over de browser-signerproxy](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### White Noise-CLI en -daemon krijgen NIP-46-ondertekening op afstand {#marmot-protocol-mdk}

De [stabiele bronrelease van MDK 0.20.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0) van 1 december voegt [NIP-46](/nl/topics/nip-46/)-accounts met ondertekening op afstand toe aan de command-line client `wn` en de daemon `wnd` ([gemergede implementatie](https://github.com/marmot-protocol/mdk/pull/3816)). `wn` kan een goedgekeurde remote signer gebruiken zonder de privésleutel van de gebruiker te importeren, en `wnd` hervat na een herstart elk opgeslagen account met ondertekening op afstand afzonderlijk. Apple-XCFrameworks bevatten nu ook slices met statische bibliotheken. Apple-apps die [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) bijwerken, hebben de bijbehorende Swift-wrapper en het bijbehorende privacybestand nodig om de privacyverklaring van de SDK in hun builds te behouden.

## Getagde releases

### Nostream 3.17 publiceert een optionele NIP-43-ledenlijst {#cameri-nostream}

Nostream 3.17.0, uitgebracht op 28 november, voegt een optionele (opt-in) [NIP-43](/nl/topics/nip-43/)-ledenlijst toe. Het ondertekende event `kind 13534` wordt bijgewerkt na toetredingen, vertrekken en geaccepteerde verzoeken om te verdwijnen (vanish), tot een maximum van 10.000 vermeldingen. De beschermingstag uit [NIP-70](/nl/topics/nip-70/) beperkt wie het event mag indienen, en lezers kunnen de vermelde sleutels zien. Versie 3.17.1 behoudt de toelatings- en vanish-status wanneer er een verlengingsfactuur wordt aangemaakt. [Implementatie van de ledenlijst](https://github.com/cameri/nostream/pull/1199), [release 3.17.1](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### Amber 7.0.0-pre6 (prerelease) groepeert goedkeuringen op desktop per app {#greenart7c3-amber}

Amber, een signer voor Android en desktop, publiceerde op 27 november prerelease 7.0.0-pre6. Dit is de eerste gepubliceerde build met de [fix voor gedeelde abonnementen per relay](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). Op desktop komen goedkeuringsverzoeken nu in batches binnen, gegroepeerd per app en methode, en gebruikers kunnen per verzoek of voor een hele sectie tegelijk beslissen. Het commando `amber switch-relays` slaat relays die de signer teruggeeft op in het gekoppelde CLI-profiel. De prerelease verhelpt ook overmatig opnieuw verbinden en achterblijvende Tor-clients op Android en desktop. [Releasenotes van de Amber-prerelease](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 probeert NIP-46-verzoeken opnieuw na een herverbinding {#mptfire-wisp}

Fire Wisp, een Android-fork van Wisp, bracht op 1 december versie 1.3.7 uit. Na een herverbinding probeert de app lopende [NIP-46](/nl/topics/nip-46/)-verzoeken opnieuw, en race conditions bij abonnementen zijn verholpen. Daarnaast worden time-outs aangepast voor Tor en verschijnen fouten van de signer gewoon in de app. Linkvoorbeelden staan nu standaard uit in feeds en DM’s. Als gebruikers ze in Tor-modus inschakelen, houdt de app bij het ophalen rekening met Tor. De automatische terugval op een openbare [Blossom](/nl/topics/blossom/)-server is verdwenen, zodat uploads de foutmeldingen van de geconfigureerde server tonen, aldus de [releasenotes van Fire Wisp 1.3.7](https://github.com/mptfire/wisp/releases/tag/v1.3.7).

### Sidecar 1.19.4 reageert op notities die in browsertabbladen openstaan {#dmnyc-sidecar}

De browserextensie Sidecar kreeg in [versie 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3) van 30 november lijsten met openbare en privé-mutes op het Profile-tabblad. [Versie 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4), uitgebracht op 2 december, kan reageren op een notitie die openstaat in een tabblad van een webclient, waarbij de root- en reply-tags uit [NIP-10](/nl/topics/nip-10/) automatisch worden ingevuld. In de composer kun je van account wisselen zonder geschreven tekst te verliezen, en **Check my note** laat zien op welke schrijfrelays de gepubliceerde notitie staat. Uitgaande verwijzingen naar events kunnen relay-hints en de pubkey van de auteur naar wie verwezen wordt bevatten.

### Flotilla 1.16.0 breidt de sociale feed uit {#coracle-social-flotilla}

Flotilla is een client voor Nostr-spaces en chat; versie 1.16.0 verscheen op 26 november. De sociale feed kan nu posts tonen die door accounts die je volgt zijn geliket, gerepost of gezapt. Profielpagina's tonen nu ook de posts van een gebruiker uit spaces, en via links naar notities kun je de volledige thread openen. Bij korte pagina's wordt de geschiedenis van een room niet langer weggegooid, aldus de [releasenotes van Flotilla 1.16.0](https://github.com/coracle-social/flotilla/releases/tag/1.16.0).

### Citrine 3.3.5 vermindert achtergrondactiviteit op Android {#greenart7c3-citrine}

Citrine, een persoonlijke relay voor Android, bracht op 27 november versie 3.3.5 uit. Die verlengt het interval van de WebSocket-keepalive van 5 naar 60 seconden. De meegeleverde Tor-client bouwt niet langer vooraf inactieve circuits op, gebruikt minder padding en wordt samen met de relay afgesloten. De release bundelt daarnaast logs en plant onderhoud minder vaak in. [Release notes van Citrine 3.3.5](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 bewaart statistieken en directorysnapshots bij herstarts {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0, uitgebracht op 27 november, slaat statistieken over sites en auteurs op in SQLite, los van de wegwerpbare relaycache. Ook wordt de laatste directorysnapshot bewaard, zodat directorypagina's na een herstart kunnen laden terwijl de relaysynchronisatie nog loopt. Het endpoint `/health` rapporteert nu aantallen, en `STATS_PATH` bepaalt waar persistente gegevens worden opgeslagen. Wie na de migratie downgradet, ziet de tellergeschiedenis opnieuw bij nul beginnen, volgens de [release notes van nsite Gateway 3.8.0](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0).

### De TypeScript-adapter van Hashtree leest naast relays ook een ondertekend event-archief {#mmalmi-hashtree}

[Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3), uitgebracht op 30 november, bundelt Blossom-leesverzoeken en ref-publicaties in zijn Git remote helper en valt op standaard Blossom-servers terug op afzonderlijke verzoeken. Met [release 0.5.57](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) van de TypeScript-runtime op 2 december kunnen publieke queries en subscriptions naast relays ook het ondertekende standaard event-archief van Hashtree lezen, met gewone Nostr-filters. Met [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) kan het zoeken naar de ondertekende indexroot van het archief worden afgerond zonder op de traagste relay te wachten.

### White Noise desktop voegt standaardtimers voor verdwijnende berichten en opnieuw verzenden toe {#marmot-protocol-whitenoise-linux}

Met de desktoprelease van White Noise voor Linux van 27 november kunnen gebruikers een standaardtimer voor verdwijnende berichten instellen voor nieuwe chats en mislukte berichten opnieuw verzenden. Antwoorden kunnen polls en stickers citeren. De stabiele build van 26 november voegde lokaal bekende notities en foto's van contacten toe, plus relaygegevens per gesprek. Deze builds gelden voor de Linux-desktopapp, die los van de mobiele clients wordt uitgebracht, zoals vermeld in de [release v2026.11.27-build.2](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) en de [release v2026.11.26-build.1](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1).

### Nostr Navigator 0.48.7 biedt een prototype van een White Noise Companion-paneel {#imattau-ncc-browser}

Nostr Navigator 0.48.7, uitgebracht op 29 november, voegt via de extensie White Noise Companion een installeerbaar prototype voor Marmot-chat toe. Versie 0.44.4 droeg het gesprek nog over aan de aparte White Noise-app. De maintainer legde in een geïsoleerde emulator een groepsuitnodiging en één uitwisseling met een citaat met White Noise Android vast. Installeer het via Settings, onder Extensions. Koppeling van meerdere apparaten en synchronisatie van ledenlijst en geschiedenis vallen buiten het prototype. [Desktoprelease](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [emulatortest](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [resterende beperkingen](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 verplaatst zijn WebAssembly-runtime naar een browserworker {#qntx-marmot}

Versie 0.6.0 van de Marmot-bibliotheek van qntx, uitgebracht op 30 november, haalt de WebAssembly-runtime van de UI-thread af en verplaatst die naar een browserworker. Daarnaast voegt de release getypeerde groepsmoderatie toe. De voorgaande release 0.5.0 gaf bijlagen al als binaire gegevens aan de runtime door. [Bibliotheekrelease](https://github.com/qntx/marmot/releases/tag/v0.6.0), [implementatie van de browserworker](https://github.com/qntx/marmot/pull/72)

### Quartz neemt klaargezette signer-payloads mee naar de goedkeuring {#vitorpamplona-quartz}

Quartz 2.32.0, de Kotlin-bibliotheek die op 28 november uitkwam, breidt zijn NIP-34 Git-client uit naar multiplatformtargets ([release Quartz v2.32.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). In 2.33.0, uitgebracht op 30 november, kan een Android NIP-55-verzoek waarvan de grote payload al klaargezet is, die verwijzing bij een compatibele signer meenemen van het achtergrondverzoek naar de interactieve goedkeuring. De signer hoeft dezelfde gegevens dan niet nog eens over te dragen ([release Quartz v2.33.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [pull request voor de overdracht van signer-payloads](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce beperkt relay-authenticatie per synchronisatie {#hzrd149-applesauce}

De TypeScript-toolkit Applesauce bracht op 30 november npm-releases uit. `applesauce-relay` 7.2.0 behoudt geaccepteerde identiteiten voor relay-authenticatie over operaties heen, geeft elke synchronisatie een eigen auth-budget en voegt een aparte `receiveFilter` toe voor beschermde relays. `applesauce-extra` 7.4.1 behoudt de selectors van de aanroeper bij het ophalen van gift-wrap- en legacy-DM-geschiedenis. Deze wijzigingen zijn bedoeld om onnodige identiteitschallenges te voorkomen en niet-gerelateerde events uit de opgehaalde geschiedenis te houden ([commit voor de scope van relay-auth](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 op npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama voegt schaken met ondertekende uitslagen toe {#formstr-hq-nostr-polls}

Pollerama 2.5.0, uitgebracht op 29 november, voegt schaken toe. Je kunt lokaal of via Nostr spelen, met ondertekende uitslagen en Elo-ratings die de client berekent. Een controleur kan het bord vanuit één ondertekende uitslag naspelen om een schaakmat of een remise volgens de regels te bevestigen. Opgeven en remise bij overeenkomst vereisen handtekeningen van beide spelers. Privé-uitnodigingslinks kunnen een sleutel bevatten die de zetten versleutelt. Wie een uitslag voor een partij met rating publiceert, maakt die sleutel openbaar, zodat anderen de partij kunnen naspelen ([release Pollerama v2.5.0](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0 controleert betalingen en beperkt het automatisch laden van media {#letdown2491-satori-android}

[Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0), uitgebracht op 2 december, maakt Follows de standaardfeed en verwijdert For You. De client blokkeert afbeeldingen en previews van adressen op het lokale netwerk en via gewone HTTP, en wacht op een tik voordat afbeeldingen in DM's worden geladen. Facturen worden vóór betaling gecontroleerd, en reposts en zap receipts worden gecontroleerd voordat ze worden getoond. De anonieme modus houdt de publieke sleutel van het account weg bij relays, ook in verzoeken die in de wachtrij staan.

### KithMoot desktop diagnosticeert ontbrekende opgeslagen rooms {#forgesworn-kithmoot}

De desktopreleases van KithMoot van 2 december bieden hulp bij opgeslagen rooms die niet verschijnen. [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) voegt **Run diagnostics** toe, en met [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) kan die functie vanaf een leeg Chats-scherm het ingelogde account en de bladwijzers van opgeslagen rooms controleren. Nadat de toegang tot het account of de signer is hersteld, haalt **Retry room sync** de herstelde rooms terug. [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) laadt opgeslagen rooms ook wanneer een relay lege bookmark-records teruggeeft. Dat leidde eerder tot een misleidende decryptiefout van de signer.

### Self-Sown 1.1.0 groepeert Nostr-aanmelding op Android {#shopstr-eng-self-sown}

[De Android-release 1.1.0 van Self-Sown](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0) geeft verkopers aparte keuzes voor e-mail, Google, Apple en Nostr. Wie voor Nostr kiest, kan een sleutel importeren, verbinding maken met een remote signer of een nieuwe verkopersleutel aanmaken. De [broncode van de release](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b) voegt ook een mobiele OAuth-overdracht toe. De release van 2 december biedt een ondertekende APK en app bundle op GitHub.

### My Signet 0.33.0 verbetert het herstel van remote signers {#forgesworn-signet-app}

[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0), uitgebracht op 2 december, opent [Nostr Connect](/nl/topics/nip-46/)-links en QR-codes vanuit andere apps. Volgens de [ondertekende releasenotes op Zapstore](https://zapstore.dev/apps/app.mysignet) kan de app opnieuw koppelen met een Heartwood-signer die de telefoon niet meer herkent. Daarbij blijven dezelfde identiteit en de lokale gegevens behouden. De app legt nu ook uit waarom een koppelcode is geweigerd.

### ZephCore-BitChat verbindt MeshCore met Bitchat-telefoons in de buurt {#jooray-zephcore-bitchat}

[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat), uitgebracht op 26 november, is de eerste openbare firmware voor een brug op basis van Zephyr. Daarmee kunnen Bitchat-telefoons in de buurt berichten uit het openbare kanaal #mesh uitwisselen met MeshCore. Een MeshCore-companion maakt verbinding via USB of UART, en telefoons verbinden via Bluetooth Low Energy. Met optionele regiobeperking (region scoping) leg je vast waar de brug die berichten doorstuurt. De maintainer meldt dat de werking end-to-end is geverifieerd op één Heltec-apparaat met de CLI en de Android-app. Voor de andere targets zijn alleen builds en hosttests gedraaid.

### nostr-status-lastfm voegt ListenBrainz toe als bron voor wat er nu speelt {#mattn-nostr-status-lastfm}

[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23), uitgebracht op 27 november, voegt naast Last.fm ook [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) toe als bron voor wat er nu speelt. Deze kleine tool host je zelf. Hij publiceert het nummer dat de speler nu afspeelt als een Nostr-[status-event van kind 30315](/nl/topics/nip-38/), dat een dashboard of de statusweergave van een profiel kan voeden. De release biedt builds voor Linux, macOS en Windows.

## In ontwikkeling

### few.chat laat peers ontbrekende MLS-groepswijzigingen opnieuw versturen {#941design-few-chat}

few.chat is een Marmot-client voor de browser. De wijziging van 30 november staat al in de broncode en moet nog in een release verschijnen. Daarmee kunnen peers de oorspronkelijke, ondertekende MLS-groepswijzigingen via een gedeelde, geconfigureerde relay versturen als die wijzigingen in de gewone relaygeschiedenis ontbreken. De peer die ze aanlevert, bewaart maximaal vijf overgangen en heeft de begintoestand van de aanvrager nodig. Volgens de [herstelcommit](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) en de [changelog van het project](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md) vereisen nieuwe groepsprofielen compatibele clients. Wie lid wordt van een groep met het nieuwe profiel, kan daarna niet meer veilig downgraden. Bestaande groepen houden hun eerdere profielen.

### BitPolito Hub voegt Marmot-aanwezigheid op kantoor en deurbelverzoeken toe {#giancpl-bitpolito-app}

Op 26 november is MarmotKit in de broncode van BitPolito Hub toegevoegd aan de native Android-app voor teamcoördinatie. Daarmee komen gedeelde aanwezigheid op kantoor en deurbelverzoeken beschikbaar. Een lid op kantoor bevestigt dat het verzoek is ontvangen, waarna het arriverende lid bevestigt dat het binnen is. De browserpreview simuleert dit verloop. Volgens de [MarmotKit-commit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) en de [README van het project](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md) moet een pilot nog uitwijzen hoe de app zich op echte Android-apparaten gedraagt op de achtergrond en met relays. Het werk heeft nog geen tag.

### NostrAuction voegt een herinnering bij het laatste blok toe voor veilingen op blokhoogte {#thebutterzone-nostrauction}

NostrAuction publiceerde op 25 november zijn eerste openbare, ondertekende NIP-34-repositoryaankondiging. Een update van de broncode op 28 november voegt een optioneel geluid toe. Dat speelt af wanneer de pagina op de voorgrond staat en een veiling op blokhoogte nog één blok te gaan heeft. De webviewer volgt replies van kind 1 en kind 1111 op notes en leest blokhoogtes uit via een Mempool-WebSocket. Volgens de [herinneringscommit](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) en de [ondertekende repositoryaankondiging](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr) is er nog geen getagde release. De client controleert handtekeningen ook niet zelf.

### Amethyst voegt een Git-inbox en gedeelde lijsten met gedempte woorden toe {#vitorpamplona-amethyst}

Het Git-dashboard van Amethyst opent op de [inbox 'Needs you'](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c). Die inbox licht open items uit die geen concept zijn en waarbij de kijker betrokken is, zodra iemand anders iets heeft gedaan na de laatste actie van de kijker. Wie iets met het item doet, markeert het daarmee als gelezen.

Met [Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) kunnen gebruikers woordenlijsten publiceren en zich erop abonneren. Posts met woorden uit een geabonneerde lijst worden verborgen. Amethyst versleutelt de abonnementen van elke gebruiker met NIP-44. Beide wijzigingen staan in de broncode van Amethyst en wachten nog op een release van de app.

### Alby Hub weigert verlopen walletverzoeken {#getalby-hub}

Twee wijzigingen in Alby Hub zijn op 1 december gemerged en alleen in de broncode beschikbaar. De hub weigert NIP-47-verzoeken met een verlopen tijdstempel al voordat ze worden opgeslagen of uitgevoerd. Dat geldt ook voor een betalingsverzoek dat een relay te laat aflevert ([pull request over het verlopen van verzoeken](https://github.com/getAlby/hub/pull/2755)). Daarnaast worden het aanmaken, afwikkelen en annuleren van hold invoices aparte rechten voor walletverbindingen, los van het gewone aanmaken van invoices ([pull request over rechten voor hold invoices](https://github.com/getAlby/hub/pull/2760)).

### diVine herstelt remote-signerabonnementen na een nieuwe verbinding {#divinevideo-divine-mobile}

Op 1 december [repareerde diVine het opnieuw verbinden op mobiel](https://github.com/divinevideo/divine-mobile/pull/11711). De app herstelt zijn [NIP-46](/nl/topics/nip-46/)-signerabonnement en verstuurt gemiste verzoeken opnieuw zodra hij de achterstand heeft ingehaald. Dankzij aparte [foutafhandeling](https://github.com/divinevideo/divine-mobile/pull/11709) wordt een weigering om te versleutelen nu gemeld voordat het verzoek een time-out krijgt.

Een [merge van 2 december](https://github.com/divinevideo/divine-mobile/pull/11732) zorgt ervoor dat een seriescherm alleen de eigen afleveringen meetelt, toont en achter elkaar afspeelt.

### Shopstr zet events in de wachtrij als geen enkele relay ze accepteert {#shopstr-eng-shopstr}

Een [fix die op 1 december is gemerged](https://github.com/shopstr-eng/shopstr/pull/753) in de browsermarktplaats van Shopstr telt hoeveel relays een uitgaand event accepteren. Voorheen kon een onbereikbare relay meetellen als geslaagde aflevering. Bij gewone publicaties, nieuwe pogingen en gift-wrapped berichten wordt het event nu bewaard of in de wachtrij gezet als geen enkele relay het accepteert. Lukt een nieuwe poging, dan verdwijnt het uit de wachtrij. Als een event na nul afleveringen in de wachtrij komt, kan een extensie of bunker-signer om nog één extra handtekening vragen.

## Nieuwe projecten

### Pinosu synchroniseert RSS-feedabonnementen en bladwijzers via Nostr {#pinosu}

Pinosu is een RSS- en Atom-lezer voor Android met bladwijzers. De stabiele 1.0-release kwam uit op 29 november, en versie 1.2 volgde op 30 november. Feedabonnementen worden gesynchroniseerd als NIP-78-events van kind 30078, en bladwijzers als events van kind 39701. De feeds zelf blijven gewoon RSS en Atom. Pinosu gebruikt een NIP-55-signer voor Android. [Release van Pinosu 1.0](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [door de ontwikkelaar ondertekende release](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure brengt Marmot-groepen in bèta naar Android {#hagakure}

Op 28 november publiceerde Hagakure zijn eerste openbare, MIT-gelicentieerde momentopname van de broncode en zijn eerste Android-release op Zapstore, versie 0.2.4. Beveiligde groepen zijn in bèta. De broncode gebruikt een fork van de Kotlin-implementatie van Marmot, begrijpt de account-devices-component van White Noise en controleert identiteitsbewijzen van accounts. De ontwikkelaar meldt dat de verwerking van White Noise-uitnodigingen weer werkt. Bredere compatibiliteit is niet onafhankelijk bevestigd. Dit staat in de [Zapstore-vermelding](https://zapstore.dev/apps/dev.hagakure.app), de [door de ontwikkelaar ondertekende release](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) en de [momentopname van de broncode](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286).

### nostter deck brengt feeds met meerdere kolommen naar web en desktop {#snowcait-nostter-deck}

nostter deck 1.0.0 verscheen op 30 november. Het is een nieuw zusterproject van de nostter-client en draait om aanpasbare feeds met meerdere kolommen. De desktoppakketten hebben een ingebouwde updater. Ze zijn er voor Windows x64, Macs met Apple Silicon, Intel-Macs en op Debian gebaseerde Linux x64. [Release van nostter deck 1.0.0](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris bewaart links en publiceert highlights vanaf macOS {#flyingisawol-boris}

Boris is een macOS-app voor Apple Silicon waarmee je weblinks bewaart en highlights en bladwijzers publiceert. De eerste release, 0.1.0, verscheen op 27 november. Versie 0.1.1 voegde op 1 december ondertekening op afstand (remote signing) toe. De koppeling wordt bewaard in de macOS-sleutelhanger (Keychain). De signer houdt de privésleutel en ontsleutelt privébladwijzers. Met een optionele browserextensie kun je links opslaan. Zie de [v0.1.1-release](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) en de [v0.1.0-release](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0).

### Noscat gebruikt Marmot-groepen om een privémesh van apparaten te beheren {#letdown2491-noscat}

Noscat 0.8.0 en 0.8.1 verschenen op 29 november. Marmot MLS-groepen regelen wie lid is van een privémesh van apparaten. Het verkeer zelf loopt via aparte FIPS- en QUIC-paden. Versie 0.8.0 kan een apparaat opnieuw toelaten dat te ver achterloopt of een groepsfork kwijtraakt. Op compatibele relays gebruikt het NIP-77 om bij te werken. Versie 0.8.1 repareert eerste verbindingen die via een relay lopen (relayed). Beide kanten moeten daarvoor updaten. Zie de [v0.8.0-release](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) en de [v0.8.1-release](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero spiegelt Mostro-orders naar Telegram-kanalen {#mostrop2p-pregonero}

Pregonero 0.1.0 verscheen op 30 november en spiegelt openbare peer-to-peer-orders van Mostro naar Telegram-kanalen. Het leest order-events van relays en linkt elk bericht naar de Mostro-webclient. Berichten over orders die zijn aangenomen, geannuleerd of verlopen, worden verwijderd. Elke vijf minuten controleert Pregonero de status van de relays. Als geen enkele relay bereikbaar is, blijven bestaande berichten staan. Dit staat in de [v0.1.0-release](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0).

### Nmail Scheduler DVM adverteert een planningsdienst {#nogringo-scheduler-dvm}

De Scheduler DVM van Nmail publiceerde zijn broncode op 28 november en een ondertekende NIP-89-advertentie voor de dienst op 30 november. Er is geen getagde release. Een client stopt een al ondertekend event samen met een tijdstip in de toekomst en de doelrelays in een versleutelde kind 5905-job en stuurt die in. De dienst zet de publicatie in de wachtrij, zodat de client niet online hoeft te blijven. De vastgepinde README beschrijft statusupdates via kind 7000 en annuleren via kind 5. Het ingepland afleveren is nog niet getest ([vastgepinde README van de Scheduler DVM](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [ondertekende handler-advertentie](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer brengt een herschreven browserextensie uit {#plebeianapp-plebeian-signer-v3}

De [herschreven Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) bracht op 2 december builds voor Chrome en Firefox uit op GitHub. De [brondocumentatie](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md) noemt een kluis voor meerdere Nostr-identiteiten die met een wachtwoordzin wordt vergrendeld. Ook noemt ze goedkeuring per site voor ondertekenen en meldingen voor Plebeian-bestellingen en -veilingen. Sleutels en Cashu-tegoeden uit de oorspronkelijke extensie blijven in die extensie. Volgens de maintainers is de secp256k1-implementatie niet onafhankelijk geaudit.

### Payrelay meet relaygebruik en sponsort de follows van leden {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) is een nieuwe relay op basis van Khatru. De broncode verscheen op 27 november. Betalende leden vullen een saldo aan. Een deel van elke opwaardering gaat naar een aparte pot, die een deel van het relaygebruik betaalt van de accounts die zij volgen. Wie buiten die groepen valt, kan lezen zolang de relay capaciteit over heeft. Met korte reacties kunnen zij op beperkte wijze een betalend lid bereiken. Een [broncode-update van 2 december](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4) schat hoe lang een opwaardering meegaat. Die schatting gaat uit van de groei van opgeslagen events terwijl het lid blijft posten.

### Nostr Business Card maakt van een openbaar profiel een snelkoppeling op het startscherm {#dmcarrington-nostr-business-card}

Nostr Business Card publiceerde zijn broncode op 2 december en heeft een [openbare webapp](https://nostr-business-card.vercel.app/). De publieke sleutel voor de kaart komt uit een geplakte npub of uit een signer. De pagina haalt daarna de profielvelden op van openbare relays. Elke kaart heeft een eigen link en een eigen pictogram op het startscherm. De QR-code opent het profiel in Primal. Volgens de [broncode](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md) werkt het met browser-signers, Amber en remote signers.

### nostr-agent-bridge verbindt NIP-17-DM's met een lokale assistent {#smartalb-nostr-agent-bridge}

nostr-agent-bridge publiceerde op 2 december drie alfaversies, als laatste [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha). De bridge maakt zelf verbinding met relays. Zo kan een eigenaar vanuit een [NIP-17](/nl/topics/nip-17/)-client praten met een commandoregelassistent die lokaal draait. Het houdt bij welke berichten al verwerkt zijn. Zo wordt een DM niet twee keer afgehandeld als meerdere relays hem afleveren. Volgens de [README van het project](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) testen de geautomatiseerde tests het live relaytransport nog niet.

### Nostr for Home Assistant volgt activiteit van openbare profielen {#mroxso-ha-nostr}

Nostr for Home Assistant brengt de activiteit van openbare Nostr-profielen naar dashboards en automatiseringen in Home Assistant. [Versie 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1) verscheen op 28 november, na de eerste versie v0.1.0. Je installeert het als aangepaste HACS-repository. Elk openbaar profiel dat je toevoegt, wordt een apparaat met sensoren voor posts, reacties, likes, reposts en zaps. Volgens de README van v0.1.1 worden [zap-ontvangstbewijzen](/nl/topics/nip-57/) geteld zonder ze te controleren bij de LNURL-dienst van de ontvanger. De totalen kunnen dus ook valse ontvangstbewijzen bevatten.

### gittr-git-bridge geeft Nostr-repositories een Git-remote {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge geeft op Nostr aangekondigde repositories een Git-remote die via SSH of HTTPS bereikbaar is, zodat ontwikkelaars hun vertrouwde Git-tools kunnen gebruiken. De bridge slaat bare repositories op schijf op. Met [NIP-34](/nl/topics/nip-34/)-repositoryaankondigingen en state-events kunnen Nostr-clients elke repository vinden en de updates ervan volgen. De [broncode van de bridge en de bijbehorende documentatie](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0) zijn op 29 november op GitHub gepubliceerd.

### Mostromancer genereert een setup voor een Mostro-node {#mostrop2p-mostromancer}

Mostromancer is een webwizard die een setup genereert voor het draaien van een node op Mostro, de markt die op Nostr is gebaseerd. De wizard is op 25 november gepubliceerd in de [bronrepository](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22) en levert een shellscript of een cloud-init-configuratie op. Operators kunnen een bestaande LND-node hergebruiken of een deployment genereren waarin LND naast Mostro draait. In de aanbevolen setup wordt de Nostr-sleutel van de node op de server zelf gegenereerd.

### Golazo volgt de financieringsdoelen van Mostro aan de hand van ondertekende relay-rapporten {#mostrop2p-golazo}

Golazo is een voortgangsbord dat de maandelijkse statistieken van Mostro afzet tegen de gepubliceerde financieringsdoelen voor de ontwikkeling. Het eerste bord, op 27 november samengevoegd in [pull request #1](https://github.com/MostroP2P/golazo/pull/1), is een statische frontend die bestaande Bestiario-statistieken van Nostr ophaalt. Het controleert de verwachte ondertekenaar en de handtekeningen, vergelijkt de hash van de payload met de ondertekende index en zet daarna de maandcijfers af tegen de doelen. Onvolledige maanden blijven voorlopig totdat de afsluitende gegevens binnen zijn.

## Werk aan protocol en specificaties

### Marmot verbindt de sleutel van een nieuw gekoppeld apparaat met zijn MLS-leaf {#marmot-device-linking}

Een merge van 25 november in de Marmot-specificatie verbindt de tag-handtekeningsleutel van een nieuw apparaat met de MLS Add waarmee dat apparaat wordt toegevoegd. Dankzij die binding kan bij een latere verwijdering de juiste apparaat-leaf worden aangewezen. [Binding van apparaatsleutels](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot maakt zichtbaar wat het koppelen van apparaten in een groep blokkeert {#marmot-device-link-blockers}

Een merge van 30 november laat elk lid zien waarom activering op groepsniveau geblokkeerd is. Beheerders kunnen zien welke accounts de activering nog blokkeren, en de `kind 477`-linkinventaris omvat ook gesloten chats. [Linkinventaris en meldingen over geschiktheid](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot geeft beheerdersclients een regel voor automatische activering {#marmot-device-auto-activation}

Een tweede merge van 30 november schrijft voor dat de client van een beheerder account-devices activeert zodra alle leaves in de groep ondersteuning adverteren. De client wacht een willekeurige tijd en controleert vóór de activering opnieuw of aan de voorwaarden is voldaan. [Regel voor automatische activering](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 verduidelijkt wanneer relays authenticatie-challenges sturen {#nip-42-authentication-timing}

Volgens een [NIP-42-update](https://github.com/nostr-protocol/nips/pull/2563) van 2 december moeten relays die `auth_required: true` adverteren direct nadat de verbinding tot stand is gekomen een `AUTH`-challenge sturen. Clients horen daarop te wachten voordat ze requests of events versturen. Relays die maar voor een deel van de requests of schrijfacties [authenticatie vereisen](/nl/topics/nip-42/), kunnen nog steeds pas een challenge sturen wanneer dat nodig is.

### NIP-5A-voorstel staat compressie toe na verificatie van de blob {#nip-5a-gateway-compression}

Een nsite-gateway zou na controle van een Blossom-blob HTTP-compressie kunnen onderhandelen. De ondertekende pad-hash zou dan nog steeds de oorspronkelijke bytes identificeren, terwijl de lengte van het antwoord die van de gecodeerde data weergeeft. [Amendement voor compressie in gateways](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 voegt deelbare mute-sets toe {#nip-51-shareable-mute-sets}

Een [update van NIP-51](https://github.com/nostr-protocol/nips/pull/2564) van 2 december voegt adresseerbare `kind 30029` [mute-sets](/nl/topics/nip-51/) toe voor pubkeys, hashtags, woorden en threads. Een vervangbare `kind 10026`-lijst bevat `a`-tags die verwijzen naar sets die de gebruiker naast zijn persoonlijke mutes toepast. Curatoren kunnen veranderen wat abonnees te zien krijgen door een set te bewerken. NIP-51 vraagt curatoren om te beschrijven wat de set verbergt en hoe de vermeldingen worden gekozen. [Amethyst](#vitorpamplona-amethyst) gebruikt de twee kinds in zijn ontwikkelbranch voor woordenlijsten.

### NIP-D5 stelt DNSSEC-bewijzen voor BIP 353-betaaladressen voor {#nip-d5-dnssec-proofs}

Het voorgestelde NIP-D5 definieert kind 9364-events waarin DNSSEC-ondertekende records als RFC 9102-data zijn opgenomen. Lezers, ook browserclients, zouden zo aan de hand van de opgeslagen keten een historische koppeling tussen een BIP 353-adres en een BOLT12-offer kunnen verifiëren. Daarbij geldt de geldigheidsduur van de opgeslagen keten. De auteur publiceerde een demo-zap met het [kind 9736-event](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) uit het voorstel en een [ondertekend bewijs-event](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Beide Nostr-handtekeningen bleken geldig, maar de DNSSEC- en betalingsbewijzen zijn niet getest. Over het [formaat van het DNSSEC-event](https://github.com/nostr-protocol/nips/pull/2560) is nog geen besluit genomen.

### NIP-5E stelt SELECT-aggregatie aan de kant van de relay voor {#nip-5e-select}

Een openstaand NIP-5E-voorstel voegt een SELECT-request toe dat relays vraagt om met JMESPath-expressies over events te aggregeren. Clients kunnen bewijssamples opvragen. Daarmee kunnen ze resultaten van meerdere relays vergelijken of combineren en vervalste samples aan het licht brengen. Volgens [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557) bewijzen de samples niet dat het resultaat volledig is als een relay events weglaat.

### Marmot stelt berichtkinds op voor agents in chats {#marmot-agent-items}

Een merge van 28 november introduceerde `kind 1201` voor tool calls, goedkeuringen en andere getypeerde agentitems, plus `kind 1202` voor antwoorden en bedieningselementen. Gewone berichten van agents blijven `kind 9`. [Berichtformaten voor agents](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot neemt de agentchatfunctie op {#marmot-agent-adoption}

Met een tweede merge op 28 november werd de functie opgenomen in de Marmot-specificatie. Compass #50 besprak de implementatie in MDK. De specificatie laat autorisatie over aan de client of runtime en beschouwt de getoonde rechten van agents als louter informatief. [Opname van agentchat](https://github.com/marmot-protocol/marmot/pull/525)

## NIP-verdieping: openbare kanalen en chatberichten

Kanalen volgens [NIP-28](/nl/topics/nip-28/) en chatberichten volgens [NIP-C7](/nl/topics/nip-c7/) bevatten allebei chat, maar met verschillende kinds en tags. Een `kind 9`-query vindt geen enkel NIP-28-transcript, omdat kanaalberichten `kind 42` zijn en via een `e`-tag naar hun ruimte verwijzen. [NIP-C7-specificatie](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### Openbare NIP-28-kanalen {#nip-28}

Christopher David voegde NIP-28 in september 2022 toe om openbare chatrooms een vastgelegd formaat te geven. Het optionele concept is nu gemarkeerd als ‘niet aanbevolen’ en verwijst implementeerders naar NIP-29. [Commit van Christopher David waarmee NIP-28 werd toegevoegd](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

Een `kind 40`-event maakt een kanaal aan met JSON-metadata. De event-ID ervan dient tevens als kanaal-ID. `kind 41` werkt die metadata bij en hoort van dezelfde sleutel afkomstig te zijn. Een `kind 42`-bericht verwijst naar de `kind 40` in een `e`-tag gemarkeerd als `root`. Een antwoord voegt daar een `reply` `e`-tag voor het bovenliggende bericht aan toe, plus een `p`-tag voor de auteur daarvan. [NIP-28-event-kinds](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filteren op `kind 42` en op de kanaal-ID in `#e` maakt de query naar de geschiedenis gerichter. Relay-hints geven aan waar je kunt zoeken. Berichten met misvormde root-verwijzingen kunnen niet met zekerheid worden ingedeeld. `kind 43` en `kind 44` verbergen aan de clientzijde een bericht of dempen een gebruiker. Ze worden openbaar zodra ze zijn verspreid, en relays zijn niet verplicht ze te handhaven. [NIP-28-relay-hints en -moderatie](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Het kind 42-bericht van 1 december is openbare platte tekst. De enige `e`-tag daarin verwijst naar de `kind 40` die begint met `79fd1c61`, met een lege relay-hint en de marker `root`. Dat bovenliggende event is afzonderlijk geverifieerd. Beide voorbeeldberichten hier zijn opgehaald van nos.lol. Bij elk ervan komt de `id` overeen met de SHA-256-hash van de NIP-01-serialisatie, en de `sig` is volgens BIP-340 geldig voor de bijbehorende `pubkey`. De handtekening verbindt de inhoud en de tags aan de ondertekenende sleutel. `created_at` is het opgegeven, niet gegarandeerde aanmaaktijdstip in Unix-seconden. [NIP-01-eventvalidatie](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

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

### NIP-C7-chatberichten {#nip-c7}

Hodlbod haalde chat in november 2024 uit NIP-29 en bracht het onder in NIP-C7. Een chatweergave haalt `kind 9` op als berichtenstroom. Met een `q`-tag kan een bericht een bovenliggend bericht citeren, met de ID ervan, een optionele relay-hint en de sleutel van de auteur. [Commit die chat afsplitst naar NIP-C7](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

Een `q`-tag bevat geen roomadres en bewijst niet dat het bovenliggende bericht bestaat. Clients horen daarom elk opgehaald bovenliggend bericht te valideren en bij misvormde verwijzingen een duidelijke fallback te tonen. NIP-29 plaatst `kind 9` in een groep via een `h`-tag, de hostende relay en het groepsbeleid van die relay. NIP-C7 op zichzelf legt geen roomadres of leestoegang vast. [NIP-29: groepen op basis van relays](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

Het kind 9-antwoord van 27 november gaat in op een vraag over meldingen van Anagram op Android. De `a`-tag ervan verwijst naar een NIP-72-communitydefinitie (`34550:`). Dat is een clientconventie voor `kind 9`. De `q`-tag verwijst naar een bovenliggend `kind 9` dat begint met `2f4dd904`, met relay-hint `wss://relay.nostr.com/` en de sleutel van de auteur van dat bovenliggende bericht. Het antwoord en het bovenliggende bericht zijn allebei opgehaald van nos.lol en geverifieerd, en ze zijn allebei openbare platte tekst. [NIP-72: gemodereerde communities](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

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

### Hoe ze samenwerken {#public-channels-and-chat-messages}

Een client die beide ondersteunt, leest `root` `e`-markers op `kind 42` en `q`-citaten op `kind 9`. Als je een kind of tag aanpast, verandert de ID en is de handtekening niet meer geldig. Een gecombineerde weergave hoort elk event daarom ongewijzigd te bewaren, precies zoals het is ondertekend, samen met de bron ervan. [Vastgepinde NIP-28-specificatie](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) en [vastgepinde NIP-C7-specificatie](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implementaties

Smirk v0.3.3 leest NIP-28-rooms en kan antwoorden versturen. Die functie komt uit een [commit van 28 november](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) en is uitgebracht in [release v0.3.3](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3). Flotilla 1.16.0 publiceert `kind 9` met `h`-context en `q`-citaten, zoals te zien is in de [publicatiecode](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142). De code van Grimoire bij een commit van 27 november toont een `q`-verwijzing alleen als genest citaat wanneer het bovenliggende bericht zelf `kind 9` is. [Grimoire-renderer voor chatberichten](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
