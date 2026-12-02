---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**Diese Woche:** [Satori Desktop](#letdown2491-satori-desktop) synchronisiert jeden Entwurf als eigenes verschlüsseltes Event. [GRAIN](#0ceanslim-grain) gibt jedem Filter in einer Relay-Anfrage mit mehreren Filtern ein eigenes Limit. [White Noise](#marmot-protocol-mdk) erweitert sein CLI und seinen Daemon um Remote-Signing.

## Top-Meldungen

### Satori Desktop 0.15.0 synchronisiert Entwürfe als verschlüsselte NIP-37-Events {#letdown2491-satori-desktop}

Satori Desktop 0.15.0, veröffentlicht am 29. November, synchronisiert Entwürfe als einzelne verschlüsselte [NIP-37](/de/topics/nip-37/)-Events. Nach gleichzeitigen Bearbeitungen behält es beide Versionen bei und öffnet Entwürfe, die es nicht sicher bearbeiten kann, im Nur-Lese-Modus. Hat ein Konto eine `kind 10013`-Liste privater Relays, sendet Satori Entwürfe nur an diese Relays. Außerdem ersetzt das Release einen Speicherpfad bei leerem Editor, der Entwürfe löschen konnte, bevor sie geladen waren. [Release von Satori Desktop](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 gibt jedem REQ-Filter ein eigenes Limit {#0ceanslim-grain}

Das Release 0.8.4 von GRAIN vom 30. November wendet ein separates [NIP-01](/de/topics/nip-01/)-`limit` auf jeden Filter in einem `REQ` mit mehreren Filtern an, bis zu `max_limit`. Damit wird das gemeinsame Suchlimit aus 0.8.3 behoben, durch das spätere Filter leer ausgingen. Wurde ein ersetzbares oder adressierbares Event abgelöst, antwortet das Relay nun mit `OK` `false` und einem `duplicate:`-Grund; gelöschte Events bleiben weiterhin blockiert. Außerdem bündelt GRAIN Schreibvorgänge auf Verbindungen und indiziert Live-Subscriptions nach Autor, kind und tag ([Release GRAIN 0.8.4](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat ergänzt NIP-17-DMs und repariert die Mesh-Übergabe {#permissionlesstech-bitchat}

[Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) für Apple-Plattformen, veröffentlicht am 30. November, versendet standardkonforme [NIP-17](/de/topics/nip-17/)-Direktnachrichten und behält Selbstkopien des Absenders für verknüpfte Geräte. Am 1. Dezember folgte [Version 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) mit Korrekturen für die DM-Übergabe von Bluetooth Low Energy an Nostr und für das Relay-Fan-out. Ein [Quellcode-Fix](https://github.com/permissionlesstech/bitchat/pull/2149) vom 2. Dezember greift ersatzweise auf Standard-[Blossom](/de/topics/blossom/)-Server zurück, die die verschlüsselten Uploads annehmen, die der Server von Primal abgelehnt hat. Ein konfigurierter eigener Server wird weiterhin ausschließlich verwendet.

### Rust Nostr Dev Kit liefert vier Sicherheitskorrekturen aus {#nostrdevkit-nostr}

Das Rust Nostr Dev Kit hat am 28. November gepatchte Crates veröffentlicht; Anwendungen, die aktualisieren, erhalten vier Sicherheitskorrekturen. `nostr` 0.45.8 verschärft die Validierung von NIP-05-Namen und -Domains ([Advisory zur NIP-05-Validierung](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)), und `nostr-sdk` 0.45.7 setzt auf seinem eingebetteten Relay die NIP-42-Zugriffskontrolle für per Gift Wrap verpackte DMs durch ([Advisory zum Zugriff auf das eingebettete Relay](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4 bindet NIP-46-Antworten an den gekoppelten Signer ([Advisory zur Bindung von NIP-46-Antworten](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Im Anschluss an das in Compass #50 behandelte Release 0.45.2 korrigiert `nostr-browser-signer-proxy` 0.45.3 den Umgang mit Tokens und ergänzt eine Validierung von Host und Origin ([Advisory zum Browser-Signer-Proxy](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### White Noise CLI und Daemon erhalten NIP-46-Remote-Signing {#marmot-protocol-mdk}

Das [stabile Quellcode-Release MDK 0.20.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0) vom 1. Dezember ergänzt den Kommandozeilen-Client `wn` und den Daemon `wnd` um [NIP-46](/de/topics/nip-46/)-Remote-Konten ([gemergte Implementierung](https://github.com/marmot-protocol/mdk/pull/3816)). `wn` kann einen freigegebenen Remote-Signer nutzen, ohne den privaten Schlüssel des Nutzers zu importieren, und `wnd` nimmt nach einem Neustart jedes persistierte Remote-Konto unabhängig voneinander wieder auf. Apple-XCFrameworks enthalten nun Slices als statische Bibliotheken. Apple-Apps, die [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) aktualisieren, benötigen den passenden Swift-Wrapper und die zugehörige Privacy-Datei, damit die Privacy-Deklaration des SDK in ihren Builds erhalten bleibt.

## Getaggte Releases

### Nostream 3.17 veröffentlicht eine optionale NIP-43-Mitgliederliste {#cameri-nostream}

Nostream 3.17.0, veröffentlicht am 28. November, ergänzt eine optionale (Opt-in) [NIP-43](/de/topics/nip-43/)-Mitgliederliste. Das signierte `kind 13534`-Event wird nach Beitritten, Austritten und akzeptierten Vanish-Anfragen aktualisiert und umfasst bis zu 10.000 Einträge. Der [NIP-70](/de/topics/nip-70/)-Schutz-tag beschränkt das Einreichen, und Leser können die aufgeführten Schlüssel einsehen. Version 3.17.1 behält den Zulassungs- und Vanish-Status bei, wenn eine Rechnung zur Verlängerung erstellt wird. [Implementierung der Mitgliederliste](https://github.com/cameri/nostream/pull/1199), [Release 3.17.1](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### Amber 7.0.0-pre6 gruppiert Desktop-Freigaben nach App {#greenart7c3-amber}

Amber, ein Signer für Android und Desktop, hat am 27. November die Vorabversion 7.0.0-pre6 veröffentlicht. Es ist der erste veröffentlichte Build mit dem [Fix für die gemeinsame Subscription pro Relay](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). Auf dem Desktop treffen Freigabeanfragen nun gebündelt und nach App und Methode gruppiert ein, und Nutzer können pro Anfrage oder für einen ganzen Abschnitt entscheiden. Der Befehl `amber switch-relays` speichert vom Signer zurückgegebene Relays im gekoppelten CLI-Profil. Die Vorabversion behebt außerdem übermäßige Reconnects und hängen gebliebene Tor-Clients unter Android und auf dem Desktop. [Hinweise zur Amber-Vorabversion](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 wiederholt NIP-46-Anfragen nach einem Reconnect {#mptfire-wisp}

Fire Wisp, ein Android-Fork von Wisp, ist am 1. Dezember in Version 1.3.7 erschienen. Nach einem Reconnect wiederholt es noch laufende [NIP-46](/de/topics/nip-46/)-Anfragen und behebt Race Conditions bei Subscriptions. Außerdem skaliert es Timeouts für Tor und zeigt Signer-Fehler im Ablauf der App an. Link-Vorschauen sind in Feeds und DMs nun standardmäßig deaktiviert; wer sie im Tor-Modus einschaltet, erhält einen Tor-fähigen Abruf. Der automatische Fallback auf einen öffentlichen [Blossom](/de/topics/blossom/)-Server entfällt, sodass Uploads die Fehler des konfigurierten Servers anzeigen, wie aus den [Release Notes zu Fire Wisp 1.3.7](https://github.com/mptfire/wisp/releases/tag/v1.3.7) hervorgeht.

### Sidecar 1.19.4 antwortet auf Notes, die in Browser-Tabs geöffnet sind {#dmnyc-sidecar}

Die Browser-Erweiterung Sidecar hat am 30. November in [Version 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3) im Profil-Tab Listen öffentlicher und privater Stummschaltungen ergänzt. [Version 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4), veröffentlicht am 2. Dezember, kann auf eine Note antworten, die in einem Tab eines Web-Clients geöffnet ist, und füllt dabei die [NIP-10](/de/topics/nip-10/)-tags für Root und Reply aus. Editoren wechseln das Konto, ohne bereits geschriebenen Text zu verlieren, und **Check my note** zeigt, auf welchen Write-Relays die veröffentlichte Note vorliegt. Ausgehende Event-Referenzen können Relay-Hinweise und den pubkey des Zielautors enthalten.

### Flotilla 1.16.0 erweitert den Social Feed {#coracle-social-flotilla}

Flotilla ist ein Client für Nostr-Spaces und Chat; Version 1.16.0 erschien am 26. November. Der Social Feed kann nun Beiträge anzeigen, die Konten, denen man folgt, geliked, repostet oder gezappt haben. Profilseiten enthalten nun die Beiträge eines Nutzers aus Spaces, und Links zu Notes können den vollständigen Thread öffnen. Der Raumverlauf wird auf kurzen Seiten nicht mehr verworfen, wie aus den [Release Notes zu Flotilla 1.16.0](https://github.com/coracle-social/flotilla/releases/tag/1.16.0) hervorgeht.

### Citrine 3.3.5 reduziert die Hintergrundaktivität unter Android {#greenart7c3-citrine}

Citrine, ein persönliches Relay für Android, hat am 27. November Version 3.3.5 veröffentlicht. Das WebSocket-Keepalive-Intervall wird von 5 auf 60 Sekunden verlängert. Der mitgelieferte Tor-Client baut keine ungenutzten Circuits mehr im Voraus auf, verwendet weniger Padding und wird zusammen mit dem Relay beendet. Außerdem fasst das Release Logs gebündelt zusammen und plant Wartungsaufgaben seltener ein. [Release Notes zu Citrine 3.3.5](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 behält Statistiken und Verzeichnis-Snapshots über Neustarts hinweg {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0, veröffentlicht am 27. November, speichert Statistiken zu Sites und Autoren in SQLite, getrennt vom verwerfbaren Relay-Cache. Zudem sichert es den letzten Verzeichnis-Snapshot, sodass Verzeichnisseiten nach einem Neustart bereits während der Relay-Synchronisierung geladen werden können. Der Endpoint `/health` meldet jetzt Zählerstände, und `STATS_PATH` legt fest, wo persistente Daten gespeichert werden. Bei einem Downgrade nach der Migration beginnt der Zählerverlauf wieder bei null, so die [Release Notes zu nsite Gateway 3.8.0](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0).

### Hashtrees TypeScript-Adapter liest ein signiertes Event-Archiv parallel zu Relays {#mmalmi-hashtree}

[Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3), veröffentlicht am 30. November, bündelt in seinem Git-Remote-Helper Blossom-Lesezugriffe und das Veröffentlichen von Refs und greift bei Standard-Blossom-Servern auf einzelne Anfragen zurück. Mit dem [Release 0.5.57](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) der TypeScript-Runtime vom 2. Dezember können öffentliche Abfragen und Subscriptions das signierte Standard-Event-Archiv von Hashtree parallel zu Relays mit gewöhnlichen Nostr-Filtern lesen. [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) kann die Suche nach dem signierten Index-Root des Archivs abschließen, ohne auf das langsamste Relay zu warten.

### White Noise Desktop ergänzt Standard-Timer für verschwindende Nachrichten und erneutes Senden {#marmot-protocol-whitenoise-linux}

Das Release der White-Noise-Desktop-App für Linux vom 27. November ermöglicht es, einen Standard-Timer für verschwindende Nachrichten in neuen Chats festzulegen und fehlgeschlagene Nachrichten erneut zu senden. Antworten können Umfragen und Sticker zitieren. Der stabile Build vom 26. November brachte lokal bekannte Kontaktnotizen und -fotos sowie Relay-Details für jede Unterhaltung. Diese Builds betreffen die Linux-Desktop-App, die getrennt von den mobilen Clients ausgeliefert wird, wie im [Release v2026.11.27-build.2](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) und im [Release v2026.11.26-build.1](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1) aufgeführt.

### Nostr Navigator 0.48.7 bietet ein prototypisches White-Noise-Companion-Panel {#imattau-ncc-browser}

Nostr Navigator 0.48.7, veröffentlicht am 29. November, ergänzt über die Erweiterung White Noise Companion einen installierbaren Marmot-Chat-Prototyp. Version 0.44.4 hatte die Unterhaltung noch an die separate White-Noise-App übergeben. Der Maintainer hat eine Gruppeneinladung und einen einzelnen Zitataustausch mit White Noise für Android in einem isolierten Emulator dokumentiert. Installiert wird der Prototyp in den Einstellungen unter „Erweiterungen“. Multi-Device-Pairing sowie die Synchronisierung von Roster und Verlauf sind nicht Teil des Prototyps. [Desktop-Release](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [Emulator-Test](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [verbleibende Einschränkungen](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 verlagert seine WebAssembly-Runtime in einen Browser-Worker {#qntx-marmot}

Version 0.6.0 der Marmot-Bibliothek von qntx, veröffentlicht am 30. November, verlagert ihre WebAssembly-Runtime aus dem UI-Thread in einen Browser-Worker und ergänzt typisierte Gruppenmoderation. Bereits das vorherige Release 0.5.0 hatte damit begonnen, Anhänge als Binärdaten an die Runtime zu übergeben. [Bibliotheks-Release](https://github.com/qntx/marmot/releases/tag/v0.6.0), [Implementierung des Browser-Workers](https://github.com/qntx/marmot/pull/72)

### Quartz reicht vorab bereitgestellte Signer-Payloads in die Freigabe weiter {#vitorpamplona-quartz}

Quartz 2.32.0, die am 28. November veröffentlichte Kotlin-Bibliothek, erweitert ihren NIP-34-Git-Client auf Multiplattform-Targets ([Release Quartz v2.32.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). In 2.33.0, veröffentlicht am 30. November, kann eine Android-NIP-55-Anfrage, deren große Payload bereits vorab bereitgestellt wurde, diese Referenz bei einem kompatiblen Signer aus der Hintergrundanfrage in die interaktive Freigabe mitnehmen. Der Signer spart sich dadurch eine erneute Übertragung derselben Daten ([Release Quartz v2.33.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [Pull Request zur Übergabe von Signer-Payloads](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce begrenzt die Relay-Authentifizierung auf die jeweilige Synchronisierung {#hzrd149-applesauce}

Das TypeScript-Toolkit Applesauce hat am 30. November neue npm-Releases veröffentlicht. `applesauce-relay` 7.2.0 behält akzeptierte Identitäten für die Relay-Authentifizierung über Operationen hinweg bei, gibt jeder Synchronisierung ein eigenes Auth-Budget und ergänzt für geschützte Relays separat `receiveFilter`. `applesauce-extra` 7.4.1 behält beim Abrufen des Verlaufs von Gift-Wraps und Legacy-DMs die Selektoren der Aufrufer bei. Diese Änderungen sollen unnötige Identitäts-Challenges vermeiden und fremde Events aus dem abgerufenen Verlauf heraushalten ([Commit zum Relay-Auth-Scope](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 auf npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama ergänzt Schach mit signierten Ergebnissen {#formstr-hq-nostr-polls}

Pollerama 2.5.0, veröffentlicht am 29. November, ergänzt Schach, das lokal oder über Nostr gespielt werden kann, mit signierten Ergebnissen und vom Client berechneten Elo-Wertungen. Ein Prüfer kann anhand eines einzigen signierten Ergebnisses das Brett nachspielen, um ein Schachmatt oder ein regelbasiertes Remis zu bestätigen. Bei Aufgabe einer Partie und bei vereinbartem Remis sind die Signaturen beider Spieler erforderlich. Private Einladungslinks können einen Schlüssel enthalten, der die Züge verschlüsselt, und das Veröffentlichen eines gewerteten Ergebnisses legt diesen Schlüssel offen, damit andere die Partie nachspielen können ([Release Pollerama v2.5.0](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0 prüft Zahlungen und begrenzt das automatische Laden von Medien {#letdown2491-satori-android}

[Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0), veröffentlicht am 2. Dezember, macht Follows zum Standard und entfernt For You. Der Client blockiert Bilder und Vorschauen von Adressen im lokalen Netzwerk sowie über unverschlüsseltes HTTP und wartet in DMs auf ein Antippen, bevor Bilder geladen werden. Er prüft Invoices vor dem Bezahlen und prüft Reposts und Zap-Receipts, bevor er sie anzeigt. Der anonyme Modus hält den öffentlichen Schlüssel des Kontos von Relays fern, selbst bei Anfragen in der Warteschlange.

### KithMoot Desktop diagnostiziert fehlende gespeicherte Räume {#forgesworn-kithmoot}

Die KithMoot-Desktop-Releases vom 2. Dezember bieten Hilfe, wenn gespeicherte Räume nicht angezeigt werden. [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) ergänzt **Run diagnostics**, und mit [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) kann diese Funktion vom leeren Chats-Bildschirm aus das angemeldete Konto und die Lesezeichen gespeicherter Räume prüfen. Sobald der Zugriff auf Konto oder Signer wiederhergestellt ist, holt **Retry room sync** die wiederhergestellten Räume zurück. [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) lädt gespeicherte Räume auch dann, wenn ein Relay leere Lesezeichen-Einträge zurückgibt, was zuvor eine irreführende Entschlüsselungsfehlermeldung des Signers ausgelöst hatte.

### Self-Sown 1.1.0 bündelt die Nostr-Anmeldung unter Android {#shopstr-eng-self-sown}

[Das Android-Release 1.1.0 von Self-Sown](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0) bietet Verkäufern getrennte Optionen für E-Mail, Google, Apple und Nostr. Wer Nostr wählt, kann einen Schlüssel importieren, einen Remote-Signer verbinden oder einen neuen Verkäuferschlüssel erzeugen. Der [Release-Quellcode](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b) ergänzt außerdem eine mobile OAuth-Übergabe. Das Release vom 2. Dezember stellt eine signierte APK und ein App-Bundle auf GitHub bereit.

### My Signet 0.33.0 verbessert die Wiederherstellung beim Remote-Signer {#forgesworn-signet-app}

[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0), veröffentlicht am 2. Dezember, öffnet [Nostr Connect](/de/topics/nip-46/)-Links und QR-Codes aus anderen Apps. Laut den [signierten Zapstore-Release-Notes](https://zapstore.dev/apps/app.mysignet) kann sich die App erneut mit einem Heartwood-Signer koppeln, der das Telefon nicht mehr erkennt, und dabei dieselbe Identität und die lokalen Daten beibehalten. Die App erklärt nun, warum ein Kopplungscode abgelehnt wurde.

### ZephCore-BitChat verbindet MeshCore mit Bitchat-Telefonen in der Nähe {#jooray-zephcore-bitchat}

[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat), veröffentlicht am 26. November, ist die erste öffentliche Firmware für eine Zephyr-basierte Bridge, über die Bitchat-Telefone in der Nähe Nachrichten des öffentlichen Kanals #mesh mit MeshCore austauschen können. Ein MeshCore-Companion wird über USB oder UART angeschlossen, die Telefone verbinden sich über Bluetooth Low Energy. Eine optionale regionale Eingrenzung beschränkt, wo die Bridge diese Nachrichten weiterleitet. Der Maintainer meldet eine End-to-End-Verifizierung auf einem Heltec-Gerät mit der CLI und der Android-App. Die übrigen Zielplattformen wurden mit Build- und Host-Tests geprüft.

### nostr-status-lastfm ergänzt ListenBrainz als Now-Playing-Quelle {#mattn-nostr-status-lastfm}

[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23), veröffentlicht am 27. November, ergänzt neben Last.fm [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) als weitere Quelle für den gerade gespielten Titel. Das kleine, selbst gehostete Tool veröffentlicht den aktuellen Titel des Players als Nostr-[Status-Event der kind 30315](/de/topics/nip-38/), das ein Dashboard oder eine Statusanzeige im Profil speisen kann. Das Release bietet Builds für Linux, macOS und Windows.

## In Entwicklung

### few.chat lässt Peers fehlende MLS-Gruppenänderungen erneut senden {#941design-few-chat}

few.chat ist ein Marmot-Client für den Browser. Der Quellcode vom 30. November, der noch in keinem Release enthalten ist, ermöglicht es Peers, die ursprünglichen signierten MLS-Gruppenänderungen über ein gemeinsam konfiguriertes Relay zu senden, wenn sie im gewöhnlichen Relay-Verlauf fehlen. Der bereitstellende Peer hält bis zu fünf Übergänge vor und benötigt den Ausgangszustand des anfragenden Peers. Neue Gruppenprofile erfordern kompatible Clients, nach dem Beitritt zu einer Gruppe mit dem neuen Profil ist ein Downgrade unsicher, und bestehende Gruppen behalten ihre bisherigen Profile, wie im [Recovery-Commit](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) und im [Projekt-Changelog](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md) festgehalten.

### BitPolito Hub ergänzt Marmot-Büro-Anwesenheit und Türklingel-Anfragen {#giancpl-bitpolito-app}

Am 26. November wurde im Quellcode von BitPolito Hub MarmotKit zur nativen Android-App für die Teamkoordination hinzugefügt, mit gemeinsamer Büro-Anwesenheit und Türklingel-Anfragen. Ein Mitglied im Büro bestätigt eine Anfrage, anschließend bestätigt das ankommende Mitglied den Eintritt. Die Browser-Vorschau simuliert diesen Ablauf. Das Hintergrund- und Relay-Verhalten auf echten Android-Geräten wartete noch auf einen Pilotbetrieb, und für die Arbeit gibt es noch kein Tag, laut [MarmotKit-Commit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) und [Projekt-README](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md).

### NostrAuction ergänzt eine Erinnerung zum letzten Block für Auktionen nach Blockhöhe {#thebutterzone-nostrauction}

NostrAuction veröffentlichte am 25. November seine erste öffentliche, signierte NIP-34-Repository-Ankündigung. Ein Quellcode-Update vom 28. November ergänzt einen optionalen Ton, der abgespielt wird, solange die Seite im Vordergrund ist und bei einer Auktion nach Blockhöhe nur noch ein Block verbleibt. Der Web-Viewer folgt Antworten der kind 1 und kind 1111 auf Notes und liest Blockhöhen über einen Mempool-WebSocket aus. Es gibt kein getaggtes Release, und der Client prüft Signaturen nicht eigenständig, laut [Erinnerungs-Commit](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) und [signierter Repository-Ankündigung](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr).

### Amethyst ergänzt einen Git-Posteingang und geteilte Wort-Stummschaltungen {#vitorpamplona-amethyst}

Das Git-Dashboard von Amethyst öffnet sich mit dem [Posteingang „Needs you“](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c). Der Posteingang hebt offene Einträge, die keine Entwürfe sind und den Betrachter betreffen, hervor, wenn jemand anderes seit der letzten Aktion des Betrachters tätig geworden ist. Eine Aktion zu dem Eintrag markiert ihn als gelesen.

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) ermöglicht es Nutzern, Wortlisten zu veröffentlichen und zu abonnieren. Abonnierte Wörter blenden passende Beiträge aus. Amethyst verschlüsselt die Abonnements jedes Nutzers mit NIP-44. Beide Änderungen befinden sich im Quellcode von Amethyst und warten auf ein App-Release.

### Alby Hub lehnt abgelaufene Wallet-Anfragen ab {#getalby-hub}

Zwei Änderungen an Alby Hub wurden am 1. Dezember gemergt und sind nur im Quellcode verfügbar. Der Hub lehnt NIP-47-Anfragen mit abgelaufenen Zeitstempeln ab, bevor er sie speichert oder ausführt; das betrifft auch eine Zahlungsanfrage, die ein Relay verspätet zustellt ([Pull Request zum Ablauf von Anfragen](https://github.com/getAlby/hub/pull/2755)). Das Erstellen, Begleichen und Stornieren von Hold-Invoices wird außerdem zu eigenen Berechtigungen der Wallet-Verbindung, getrennt von der normalen Rechnungserstellung ([Pull Request zu Hold-Invoice-Berechtigungen](https://github.com/getAlby/hub/pull/2760)).

### diVine stellt Remote-Signer-Abonnements nach Neuverbindungen wieder her {#divinevideo-divine-mobile}

Am 1. Dezember [korrigierte diVine die Neuverbindung auf Mobilgeräten](https://github.com/divinevideo/divine-mobile/pull/11711), sodass die App ihr [NIP-46](/de/topics/nip-46/)-Signer-Abonnement wiederherstellt und verpasste Anfragen nach dem Aufholen erneut sendet. Eine separate [Fehlerbehandlung](https://github.com/divinevideo/divine-mobile/pull/11709) meldet nun eine Verweigerung der Verschlüsselung, bevor die Anfrage in ein Timeout läuft.

Ein [Merge vom 2. Dezember](https://github.com/divinevideo/divine-mobile/pull/11732) beschränkt einen Serienbildschirm auf dessen eigene Episoden, wenn er die Anzahl anzeigt, Videos auflistet und sie nacheinander abspielt.

### Shopstr stellt Events, die kein Relay annimmt, in eine Warteschlange {#shopstr-eng-shopstr}

Ein [am 1. Dezember gemergter Fix](https://github.com/shopstr-eng/shopstr/pull/753) für den Browser-Marktplatz von Shopstr zählt, wie viele Relays ein ausgehendes Event annehmen. Zuvor konnte ein nicht erreichbares Relay als Zustellung zählen. Normale Veröffentlichungen, Wiederholungsversuche und per Gift Wrap verpackte Nachrichten behalten das Event oder stellen es in die Warteschlange, wenn kein Relay es annimmt. Ein erfolgreicher Wiederholungsversuch entfernt es aus der Warteschlange. Das Einreihen nach null Zustellungen kann einen Extension- oder Bunker-Signer zu einer weiteren Signatur auffordern.

## Neue Projekte

### Pinosu synchronisiert RSS-Feed-Abonnements und Lesezeichen über Nostr {#pinosu}

Pinosu, ein Android-Reader für RSS und Atom mit Lesezeichen, erreichte am 29. November sein stabiles Release 1.0, am 30. November folgte Version 1.2. Feed-Abonnements werden als NIP-78-Events der kind 30078 synchronisiert, Lesezeichen als Events der kind 39701. Die Feeds selbst bleiben RSS und Atom. Pinosu nutzt einen Android-Signer nach NIP-55. [Pinosu-1.0-Release](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [vom Entwickler signiertes Release](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure bringt Marmot-Gruppen als Beta auf Android {#hagakure}

Am 28. November veröffentlichte Hagakure seinen ersten öffentlichen, MIT-lizenzierten Quellcode-Snapshot und sein erstes Android-Release auf Zapstore, Version 0.2.4. Sichere Gruppen befinden sich in der Beta. Der Quellcode nutzt einen Fork der Kotlin-Implementierung von Marmot, versteht die Account-Devices-Komponente von White Noise und prüft Identitätsnachweise von Accounts. Laut dem [Zapstore-Eintrag](https://zapstore.dev/apps/dev.hagakure.app), dem [vom Entwickler signierten Release](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) und dem [Quellcode-Snapshot](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286) funktioniert die Verarbeitung von White-Noise-Einladungen nach Angaben des Entwicklers wieder. Eine breitere Kompatibilität ist nicht unabhängig bestätigt.

### nostter deck bringt mehrspaltige Feeds ins Web und auf den Desktop {#snowcait-nostter-deck}

nostter deck 1.0.0 ist am 30. November erschienen. Das neue Schwesterprojekt des Clients nostter ist auf anpassbare mehrspaltige Feeds ausgelegt. Die Desktop-Pakete enthalten einen Updater. Sie decken Windows x64, Macs mit Apple Silicon, Intel-Macs und Debian-basiertes Linux x64 ab. [Release von nostter deck 1.0.0](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris speichert Links und veröffentlicht Highlights unter macOS {#flyingisawol-boris}

Boris ist eine macOS-App für Apple Silicon, mit der man Weblinks speichern sowie Highlights und Lesezeichen veröffentlichen kann. Das erste Release, 0.1.0, erschien am 27. November. Version 0.1.1 brachte am 1. Dezember Remote Signing. Die Kopplung wird im macOS-Schlüsselbund gespeichert. Der private Schlüssel bleibt beim Signer, der auch private Lesezeichen entschlüsselt. Mit einer optionalen Browsererweiterung lassen sich Links speichern, wie im [Release v0.1.1](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) und im [Release v0.1.0](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0) aufgeführt.

### Noscat verwaltet ein privates Geräte-Mesh mit Marmot-Gruppen {#letdown2491-noscat}

Noscat 0.8.0 und 0.8.1 erschienen am 29. November. Marmot-MLS-Gruppen koordinieren die Mitgliedschaft in einem privaten Geräte-Mesh, während der eigentliche Datenverkehr über separate FIPS- und QUIC-Pfade läuft. Version 0.8.0 kann ein Gerät wieder aufnehmen, das zu weit zurückgefallen ist oder einen Gruppen-Fork verloren hat. Über NIP-77 holt es auf kompatiblen Relays den Rückstand auf. Version 0.8.1 behebt Fehler bei den ersten weitergeleiteten Verbindungen und setzt ein Update auf beiden Seiten voraus, laut dem [Release v0.8.0](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) und dem [Release v0.8.1](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero spiegelt Mostro-Orders in Telegram-Kanäle {#mostrop2p-pregonero}

Pregonero 0.1.0 ist am 30. November erschienen und spiegelt öffentliche Peer-to-Peer-Orders von Mostro in Telegram-Kanäle. Es liest Order-Events von Relays und verlinkt jeden Beitrag mit dem Mostro-Webclient. Beiträge zu angenommenen, stornierten oder abgelaufenen Orders entfernt Pregonero wieder. Alle fünf Minuten prüft es den Zustand der Relays. Sind alle Relays nicht erreichbar, bleiben bestehende Beiträge erhalten, wie im [Release v0.1.0](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0) beschrieben.

### Nmail Scheduler DVM kündigt einen Planungsdienst an {#nogringo-scheduler-dvm}

Der Scheduler DVM von Nmail veröffentlichte am 28. November seinen Quellcode und am 30. November eine signierte NIP-89-Dienstankündigung. Ein getaggtes Release gibt es nicht. Ein Client reicht ein bereits signiertes Event in einem verschlüsselten Job vom kind 5905 ein, zusammen mit einem zukünftigen Zeitstempel und den Ziel-Relays. Der Dienst stellt die Veröffentlichung dann in die Warteschlange, ohne dass der Client online bleiben muss. Die gepinnte README dokumentiert Statusupdates per kind 7000 und Stornierungen per kind 5. Die geplante Zustellung ist bisher nicht getestet ([gepinnte README des Scheduler DVM](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [signierte Handler-Ankündigung](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer liefert eine neu geschriebene Browsererweiterung aus {#plebeianapp-plebeian-signer-v3}

Für den [neu geschriebenen Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) sind am 2. Dezember Builds für Chrome und Firefox auf GitHub erschienen. Laut der [Quellcode-Dokumentation](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md) bietet er einen per Passphrase gesperrten Tresor für mehrere Nostr-Identitäten, Signaturfreigaben pro Website sowie Benachrichtigungen zu Plebeian-Bestellungen und -Auktionen. Schlüssel und Cashu-Guthaben aus der ursprünglichen Erweiterung verbleiben in dieser Erweiterung. Nach Angaben der Maintainer wurde die secp256k1-Implementierung nicht unabhängig geprüft.

### Payrelay misst die Relay-Nutzung und sponsert die Follows von Mitgliedern {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) ist ein neues, auf Khatru basierendes Relay, dessen Quellcode am 27. November erschien. Zahlende Mitglieder laden ein Guthaben auf. Ein Teil jeder Aufladung fließt in einen separaten Pool, der einen Teil der Relay-Nutzung durch die Accounts abdeckt, denen sie folgen. Leser außerhalb dieser Gruppen können lesen, solange das Relay freie Kapazität hat. Über kurze Antworten können sie in begrenztem Umfang ein zahlendes Mitglied kontaktieren. Ein [Quellcode-Update vom 2. Dezember](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4) schätzt, wie lange eine Aufladung reicht. Dazu zieht es heran, wie die Zahl der gespeicherten Events wächst, während das Mitglied weiter postet.

### Nostr Business Card macht aus einem öffentlichen Profil eine Verknüpfung auf dem Startbildschirm {#dmcarrington-nostr-business-card}

Nostr Business Card veröffentlichte am 2. Dezember seinen Quellcode und bietet eine [öffentliche Web-App](https://nostr-business-card.vercel.app/). Den öffentlichen Schlüssel für die Karte liefert eine eingefügte npub oder ein Signer. Die Seite ruft dann die Profilfelder von öffentlichen Relays ab. Jede Karte hat einen eigenen Link und ein eigenes Symbol für den Startbildschirm. Ihr QR-Code öffnet das Profil in Primal. Laut dem [Quellcode](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md) werden Browser-Signer, Amber und Remote Signer unterstützt.

### nostr-agent-bridge verbindet NIP-17-DMs mit einem lokalen Assistenten {#smartalb-nostr-agent-bridge}

nostr-agent-bridge veröffentlichte am 2. Dezember drei Alpha-Versionen, zuletzt [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha). Die Bridge baut ausgehende Verbindungen zu Relays auf. So kann ein Eigentümer aus einem [NIP-17](/de/topics/nip-17/)-Client heraus mit einem lokal laufenden Kommandozeilen-Assistenten sprechen. Die Bridge merkt sich bereits verarbeitete Nachrichten. So wird eine DM nicht doppelt bearbeitet, wenn mehrere Relays sie zustellen. Laut der [Projekt-README](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) decken die automatisierten Tests den Live-Transport über Relays noch nicht ab.

### Nostr for Home Assistant verfolgt öffentliche Profilaktivität {#mroxso-ha-nostr}

Nostr for Home Assistant bringt die Aktivität öffentlicher Nostr-Profile in Dashboards und Automatisierungen von Home Assistant. [Version 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1) erschien am 28. November nach der ersten Version v0.1.0 und wird als benutzerdefiniertes HACS-Repository installiert. Jedes hinzugefügte öffentliche Profil wird zu einem Gerät mit Sensoren für Beiträge, Antworten, Likes, Reposts und Zaps. Laut der README von v0.1.1 werden [Zap-Receipts](/de/topics/nip-57/) gezählt, ohne sie gegen den LNURL-Dienst des Empfängers zu prüfen. Die Summen können daher gefälschte Receipts enthalten.

### gittr-git-bridge stellt Nostr-Repositories ein Git-Remote bereit {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge stellt auf Nostr angekündigten Repositories ein über SSH oder HTTPS erreichbares Git-Remote bereit, sodass Entwickler vertraute Git-Werkzeuge nutzen können. Die Bridge speichert Bare-Repositories auf der Festplatte. Über Repository-Ankündigungen und Status-Events nach [NIP-34](/de/topics/nip-34/) können Nostr-Clients jedes Repository finden und seine Aktualisierungen verfolgen. Der [Quellcode der Bridge und ihre Dokumentation](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0) wurden am 29. November auf GitHub veröffentlicht.

### Mostromancer erzeugt ein Setup für einen Mostro-Node {#mostrop2p-mostromancer}

Mostromancer ist ein Web-Assistent, der ein Setup für den Betrieb eines Nodes auf dem Nostr-basierten Mostro-Marktplatz erzeugt. Das am 25. November im [Quellcode-Repository](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22) veröffentlichte Tool gibt ein Shell-Skript oder eine cloud-init-Konfiguration aus. Betreiber können einen bestehenden LND-Node wiederverwenden oder ein Deployment erzeugen, das LND zusammen mit Mostro enthält. Beim empfohlenen Setup wird der Nostr-Schlüssel des Nodes auf dem Server erzeugt.

### Golazo verfolgt Mostros Finanzierungsziele anhand signierter Relay-Berichte {#mostrop2p-golazo}

Golazo ist ein Fortschrittsboard, das Mostros monatliche Statistiken mit den veröffentlichten Zielen für die Entwicklungsfinanzierung abgleicht. Das erste Board, am 27. November mit [Pull Request #1](https://github.com/MostroP2P/golazo/pull/1) gemergt, ist ein statisches Frontend, das vorhandene Bestiario-Statistiken von Nostr abruft. Es prüft den erwarteten Signierer und die Signaturen, vergleicht den Payload-Hash mit dem signierten Index und misst die Monatswerte anschließend an den Zielen. Unvollständige Monate bleiben vorläufig, bis die Abschlussdaten vorliegen.

## Arbeit an Protokoll und Spezifikationen

### Marmot bindet den Schlüssel eines neu verknüpften Geräts an dessen MLS-Leaf {#marmot-device-linking}

Ein am 25. November gemergter Beitrag zur Marmot-Spezifikation verknüpft den Tag-Signaturschlüssel eines neuen Geräts mit dem MLS-Add, das dieses Gerät einführt. Durch diese Bindung kann eine spätere Entfernung das richtige Geräte-Leaf identifizieren. [Bindung des Geräteschlüssels](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot macht Blocker für die Geräteverknüpfung in Gruppen sichtbar {#marmot-device-link-blockers}

Ein Merge vom 30. November zeigt jedem Mitglied den Grund auf Gruppenebene, aus dem die Aktivierung blockiert ist. Administratoren sehen, welche Accounts sie noch blockieren, und das Link-Inventar von `kind 477` umfasst auch geschlossene Chats. [Link-Inventar und Hinweise zur Berechtigung](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot gibt Admin-Clients eine automatische Aktivierungsregel {#marmot-device-auto-activation}

Ein zweiter Merge vom 30. November sieht vor, dass der Client eines Admins Account-Devices aktiviert, sobald alle Leaves der Gruppe deren Unterstützung signalisieren. Der Client wartet ein zufälliges Intervall ab und prüft die Berechtigung vor der Aktivierung erneut. [Automatische Aktivierungsregel](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 präzisiert, wann Relays Authentifizierungs-Challenges senden {#nip-42-authentication-timing}

Ein [Update von NIP-42](https://github.com/nostr-protocol/nips/pull/2563) vom 2. Dezember legt fest, dass Relays, die `auth_required: true` ankündigen, unmittelbar nach dem Verbindungsaufbau eine `AUTH`-Challenge senden müssen. Clients sollten darauf warten, bevor sie Requests oder Events senden. Relays, die nur für einige Requests oder Schreibvorgänge [eine Authentifizierung verlangen](/de/topics/nip-42/), können weiterhin bei Bedarf eine Challenge senden.

### NIP-5A-Vorschlag erlaubt Kompression nach der Blob-Verifizierung {#nip-5a-gateway-compression}

Ein nsite-Gateway könnte nach der Prüfung eines Blossom-Blobs HTTP-Kompression aushandeln. Der signierte Pfad-Hash würde weiterhin die ursprünglichen Bytes identifizieren, während die Antwortlänge die kodierten Daten widerspiegelt. [Änderungsvorschlag zur Gateway-Kompression](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 führt teilbare Mute-Sets ein {#nip-51-shareable-mute-sets}

Ein [Update von NIP-51](https://github.com/nostr-protocol/nips/pull/2564) vom 2. Dezember führt adressierbare `kind 30029` [Mute-Sets](/de/topics/nip-51/) für Pubkeys, Hashtags, Wörter und Threads ein. Eine ersetzbare `kind 10026`-Liste enthält `a`-Tags, die auf Sets verweisen, die der Nutzer zusätzlich zu seinen persönlichen Mutes anwendet. Kuratoren können durch Bearbeiten eines Sets ändern, was Abonnenten zu sehen bekommen. NIP-51 bittet Kuratoren, zu beschreiben, was das Set ausblendet und wie die Einträge ausgewählt werden. [Amethyst](#vitorpamplona-amethyst) nutzt die beiden Kinds in seinem Entwicklungszweig für Wortlisten.

### NIP-D5 schlägt DNSSEC-Nachweise für Zahlungsadressen nach BIP 353 vor {#nip-d5-dnssec-proofs}

Der vorgeschlagene NIP-D5 definiert Events der kind 9364, die DNSSEC-signierte Records als Daten gemäß RFC 9102 einbetten. Leser, einschließlich Browser-Clients, könnten dann anhand der gespeicherten Kette eine historische Bindung zwischen einer Adresse nach BIP 353 und einem BOLT12-Offer verifizieren, vorbehaltlich ihrer Gültigkeitsdauer. Der Autor veröffentlichte einen Demo-Zap mit dem [Event der kind 9736](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) aus dem Vorschlag und einem [signierten Proof-Event](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Beide Nostr-Signaturen ließen sich verifizieren, die DNSSEC- und Zahlungsnachweise wurden dagegen nicht getestet. Das [DNSSEC-Event-Format](https://github.com/nostr-protocol/nips/pull/2560) ist weiterhin offen.

### NIP-5E schlägt relayseitige SELECT-Aggregation vor {#nip-5e-select}

Ein offener NIP-5E-Vorschlag fügt eine SELECT-Anfrage hinzu, mit der Relays gebeten werden, mithilfe von JMESPath-Ausdrücken über Events zu aggregieren. Clients können Beweisstichproben anfordern, die ihnen helfen, Ergebnisse mehrerer Relays zu vergleichen oder zu kombinieren, und mit denen sich gefälschte Stichproben aufdecken lassen. Die Stichproben bieten jedoch keinen Nachweis der Vollständigkeit, wenn ein Relay Events auslässt, wie aus [Pull Request #2557](https://github.com/nostr-protocol/nips/pull/2557) hervorgeht.

### Marmot entwirft Kinds für Agenten-Nachrichten in Chats {#marmot-agent-items}

Ein Merge vom 28. November führte `kind 1201` für Tool-Aufrufe, Freigaben und andere typisierte Agenten-Elemente ein, dazu `kind 1202` für Antworten und Steuerelemente. Gewöhnliche Äußerungen von Agenten bleiben `kind 9`. [Nachrichtenformate für Agenten](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot übernimmt das Agenten-Chat-Feature {#marmot-agent-adoption}

Ein zweiter Merge am 28. November übernahm das Feature in die Marmot-Spezifikation. Compass #50 berichtete über die MDK-Implementierung. Die Spezifikation überlässt die Autorisierung dem Client oder der Runtime und behandelt angezeigte Agentenrechte als rein informativ. [Übernahme des Agenten-Chats](https://github.com/marmot-protocol/marmot/pull/525)

## NIP-Deep-Dive: Öffentliche Kanäle und Chat-Nachrichten

Kanäle nach [NIP-28](/de/topics/nip-28/) und Chat-Nachrichten nach [NIP-C7](/de/topics/nip-c7/) transportieren beide Chats, jedoch mit unterschiedlichen Kinds und Tags. Eine `kind 9`-Abfrage verfehlt sämtliche NIP-28-Verläufe, da Kanalnachrichten `kind 42` sind und ihren Raum über einen `e`-Tag finden. [NIP-C7-Spezifikation](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### Öffentliche Kanäle nach NIP-28 {#nip-28}

Christopher David fügte NIP-28 im September 2022 hinzu, um öffentlichen Chaträumen ein definiertes Format zu geben. Der optionale Entwurf ist inzwischen als „unrecommended“ gekennzeichnet und verweist Implementierende auf NIP-29. [Christopher Davids Commit, mit dem NIP-28 hinzugefügt wurde](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

Ein `kind 40`-Event erstellt einen Kanal mit JSON-Metadaten. Seine Event-ID dient zugleich als Kanal-ID. `kind 41` aktualisiert diese Metadaten und sollte vom selben Schlüssel stammen. Eine `kind 42`-Nachricht verweist in einem mit `root` markierten `e`-Tag auf `kind 40`. Eine Antwort fügt zusätzlich ein `reply`-`e`-Tag für die übergeordnete Nachricht sowie ein `p`-Tag für deren Autor hinzu. [NIP-28: Event-Kinds](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filtert man nach `kind 42` und nach der Kanal-ID in `#e`, wird die Abfrage des Verlaufs eingegrenzt. Relay-Hinweise zeigen an, wo man suchen sollte. Nachrichten mit fehlerhaften Root-Referenzen lassen sich nicht zuverlässig zuordnen. Mit `kind 43` und `kind 44` blendet ein Client eine Nachricht aus oder schaltet einen Nutzer stumm. Beides geschieht nur clientseitig und wird öffentlich, sobald es verbreitet ist. Relays müssen es nicht durchsetzen. [NIP-28: Relay-Hinweise und Moderation](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Die kind-42-Nachricht vom 1. Dezember ist öffentlicher Klartext. Ihr einziges `e`-Tag verweist auf `kind 40`, beginnend mit `79fd1c61`, mit leerem Relay-Hinweis und der Markierung `root`. Dieses übergeordnete Event wurde separat verifiziert. Beide Beispielnachrichten hier wurden von nos.lol abgerufen. Bei beiden stimmt `id` mit dem SHA-256-Hash ihrer NIP-01-Serialisierung überein, und `sig` ist nach BIP-340 für `pubkey` gültig. Die Signatur bindet Inhalt und Tags an den signierenden Schlüssel. `created_at` ist der behauptete Erstellungszeitpunkt in Unix-Sekunden. [NIP-01: Event-Validierung](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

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

### NIP-C7-Chatnachrichten {#nip-c7}

Hodlbod hat den Chat im November 2024 aus NIP-29 herausgelöst und in NIP-C7 überführt. Eine Chat-Ansicht ruft `kind 9` als Nachrichtenstrom ab. Ein `q`-Tag kann eine übergeordnete Nachricht zitieren, und zwar mit ihrer ID, einem optionalen Relay-Hinweis und dem Schlüssel ihres Autors. [Commit, der den Chat in NIP-C7 auslagert](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

Ein `q`-Tag enthält keine Raumadresse und kann nicht belegen, dass die übergeordnete Nachricht existiert. Clients sollten daher jede abgerufene übergeordnete Nachricht validieren und bei fehlerhaften Referenzen einen klaren Fallback anzeigen. NIP-29 ordnet `kind 9` einer Gruppe zu, und zwar über ein `h`-Tag, das hostende Relay und dessen Gruppenrichtlinie. NIP-C7 allein legt weder eine Raumadresse noch Lesezugriff fest. [NIP-29: Relay-basierte Gruppen](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

Die kind-9-Antwort vom 27. November beantwortet eine Frage zu Anagram-Benachrichtigungen unter Android. Ihr `a`-Tag verweist auf eine NIP-72-Community-Definition (`34550:`), eine Client-Konvention für `kind 9`. Ihr `q`-Tag verweist auf ein übergeordnetes `kind 9`-Event, das mit `2f4dd904` beginnt. Das Tag enthält den Relay-Hinweis `wss://relay.nostr.com/` und den Schlüssel des Autors des übergeordneten Events. Antwort und übergeordnetes Event wurden beide von nos.lol abgerufen und verifiziert, und beide sind öffentlicher Klartext. [NIP-72: moderierte Communities](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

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

### Wie beides zusammenspielt {#public-channels-and-chat-messages}

Ein Client, der beides unterstützt, liest `root`-`e`-Markierungen in `kind 42` und `q`-Zitate in `kind 9`. Ändert man ein Kind oder ein Tag, ändert sich auch die ID, und die Signatur wird ungültig. Eine kombinierte Ansicht sollte daher jedes Event so aufbewahren, wie es signiert wurde, zusammen mit seiner Quelle. [Gepinnte NIP-28-Spezifikation](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) und [gepinnte NIP-C7-Spezifikation](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implementierungen

Smirk v0.3.3 liest NIP-28-Räume und sendet Antworten. Die Funktion kam mit einem [Commit vom 28. November](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) und wurde mit dem [Release v0.3.3](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3) ausgeliefert. Laut seinem [Publish-Code](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142) veröffentlicht Flotilla 1.16.0 `kind 9` mit `h`-Kontext und `q`-Zitaten. Der Grimoire-Code mit Stand eines Commits vom 27. November rendert einen `q`-Zeiger nur dann als verschachteltes Zitat, wenn das übergeordnete Event selbst `kind 9` ist. [Grimoire-Renderer für Chatnachrichten](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
