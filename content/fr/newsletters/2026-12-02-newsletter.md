---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**Cette semaine :** [Satori Desktop](#letdown2491-satori-desktop) synchronise chaque brouillon sous forme d'event chiffré distinct. [GRAIN](#0ceanslim-grain) donne à chaque filtre d'une requête relay multi-filtres sa propre limite. [White Noise](#marmot-protocol-mdk) ajoute la signature à distance à son CLI et à son daemon.

## À la une

### Satori Desktop 0.15.0 synchronise les brouillons sous forme d'events NIP-37 chiffrés {#letdown2491-satori-desktop}

Satori Desktop 0.15.0, publié le 29 novembre, synchronise chaque brouillon sous forme d'event [NIP-37](/fr/topics/nip-37/) chiffré distinct. Lorsque des modifications sont faites simultanément, il conserve les deux versions. Il ouvre en lecture seule les brouillons qu'il ne peut pas modifier sans risque. Si un compte possède une liste de relays privés `kind 10013`, Satori n'envoie les brouillons qu'à ces relays. Cette version remplace aussi un mécanisme d'enregistrement de l'éditeur vide qui pouvait effacer des brouillons avant leur chargement. [Version de Satori Desktop](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 donne à chaque filtre REQ sa propre limite {#0ceanslim-grain}

La version 0.8.4 de GRAIN, publiée le 30 novembre, applique un `limit` [NIP-01](/fr/topics/nip-01/) distinct à chaque filtre d'un `REQ` multi-filtres, jusqu'à `max_limit`. Cela corrige la limite de recherche partagée de la 0.8.3, qui privait de résultats les filtres suivants. Lorsqu'un event remplaçable ou adressable a été remplacé par une version plus récente, le relay répond désormais `OK` `false` avec le motif `duplicate:`, et les events supprimés restent bloqués. GRAIN regroupe aussi les écritures sur les connexions et indexe les abonnements actifs par auteur, kind et tag ([version GRAIN 0.8.4](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat ajoute les DM NIP-17 et corrige le transfert depuis le réseau maillé {#permissionlesstech-bitchat}

[Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) pour les plateformes Apple, publié le 30 novembre, envoie des messages directs [NIP-17](/fr/topics/nip-17/) standard. Il conserve aussi les copies que l'expéditeur s'adresse à lui-même pour ses appareils liés. La [version 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) a suivi le 1er décembre. Elle corrige le transfert des DM de Bluetooth Low Energy vers Nostr ainsi que leur diffusion vers plusieurs relays. Un [correctif du code source](https://github.com/permissionlesstech/bitchat/pull/2149) du 2 décembre bascule sur des serveurs [Blossom](/fr/topics/blossom/) par défaut qui acceptent les envois chiffrés que le serveur de Primal rejetait. Si un serveur personnalisé est configuré, il reste le seul utilisé.

### Le Rust Nostr Dev Kit publie quatre correctifs de sécurité {#nostrdevkit-nostr}

Le Rust Nostr Dev Kit a publié des crates corrigés le 28 novembre, et les applications qui se mettent à jour bénéficient de quatre correctifs de sécurité. `nostr` 0.45.8 renforce la validation des noms et des domaines NIP-05 ([avis sur la validation NIP-05](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)). `nostr-sdk` 0.45.7 applique le contrôle d'accès NIP-42 aux DM en gift wrap sur son relay intégré ([avis sur l'accès au relay intégré](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4 associe les réponses NIP-46 au signataire appairé ([avis sur l'association des réponses NIP-46](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Après la version 0.45.2 présentée dans le Compass #50, `nostr-browser-signer-proxy` 0.45.3 corrige la gestion des jetons et ajoute la validation de l'hôte et de l'origine ([avis sur le proxy de signataire pour navigateur](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### Le CLI et le daemon de White Noise ajoutent la signature à distance NIP-46 {#marmot-protocol-mdk}

La [version source stable MDK 0.20.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0), publiée le 1er décembre, ajoute les comptes distants [NIP-46](/fr/topics/nip-46/) au client en ligne de commande `wn` et au daemon `wnd` ([implémentation fusionnée](https://github.com/marmot-protocol/mdk/pull/3816)). `wn` peut utiliser un signataire distant approuvé sans importer la clé privée de l'utilisateur. Après un redémarrage, `wnd` restaure séparément chaque compte distant enregistré. Les XCFrameworks Apple incluent désormais des slices de bibliothèques statiques. Les applications Apple qui mettent à jour [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) doivent aussi intégrer le wrapper Swift correspondant et le fichier de confidentialité. Sans eux, la déclaration de confidentialité du SDK ne figure plus dans leurs builds.

## Nouvelles versions

### Nostream 3.17 publie une liste de membres NIP-43 optionnelle {#cameri-nostream}

Nostream 3.17.0, publié le 28 novembre, ajoute une liste de membres [NIP-43](/fr/topics/nip-43/) à activer explicitement. L'event signé `kind 13534` est mis à jour après chaque adhésion, départ ou demande d'effacement (vanish) acceptée, jusqu'à 10 000 entrées. Le tag de protection [NIP-70](/fr/topics/nip-70/) limite qui peut soumettre cet event. Les lecteurs peuvent voir les clés listées. La version 3.17.1 conserve l'état d'admission et d'effacement lorsqu'une facture de renouvellement est créée. [Implémentation de la liste de membres](https://github.com/cameri/nostream/pull/1199), [version 3.17.1](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### La préversion Amber 7.0.0-pre6 regroupe par application les approbations sur ordinateur {#greenart7c3-amber}

Amber, un signataire pour Android et ordinateur, a publié la préversion 7.0.0-pre6 le 27 novembre. Il s'agit du premier build publié qui inclut le [correctif des abonnements partagés par relay](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). Sur ordinateur, les demandes d'approbation arrivent désormais par lots regroupés par application et par méthode. Les utilisateurs peuvent répondre à chaque demande séparément ou à toute une section d'un coup. La commande `amber switch-relays` enregistre les relays renvoyés par le signataire dans le profil CLI appairé. La préversion corrige aussi les reconnexions excessives et les clients Tor qui restaient actifs, sur Android comme sur ordinateur. [Notes de la préversion d'Amber](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 relance les requêtes NIP-46 après une reconnexion {#mptfire-wisp}

Fire Wisp, un fork Android de Wisp, a publié la version 1.3.7 le 1er décembre. Après une reconnexion, l'application relance les requêtes [NIP-46](/fr/topics/nip-46/) qui étaient en cours. Elle corrige aussi des conflits d'exécution (race conditions) sur les abonnements. Les délais d'expiration sont allongés pour Tor, et les échecs du signataire sont affichés dans le parcours de l'application. Les aperçus de liens sont désormais désactivés par défaut dans les fils et les DM. Si les utilisateurs les activent en mode Tor, la récupération des aperçus tient compte de Tor. Le repli automatique vers un serveur [Blossom](/fr/topics/blossom/) public a été supprimé : les envois affichent donc les erreurs du serveur configuré, selon les [notes de version de Fire Wisp 1.3.7](https://github.com/mptfire/wisp/releases/tag/v1.3.7).

### Sidecar 1.19.4 répond aux notes ouvertes dans des onglets du navigateur {#dmnyc-sidecar}

L'extension de navigateur Sidecar a ajouté à l'onglet Profil des listes de mises en sourdine publiques et privées avec la [version 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3), le 30 novembre. La [version 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4), publiée le 2 décembre, peut répondre à une note ouverte dans un onglet de client web. Les tags racine (root) et réponse (reply) [NIP-10](/fr/topics/nip-10/) sont alors remplis automatiquement. On peut changer de compte dans l'éditeur sans perdre le texte déjà saisi. **Check my note** indique sur quels relays d'écriture la note publiée est disponible. Les références d'event sortantes peuvent inclure des indications de relay et la pubkey de l'auteur ciblé.

### Flotilla 1.16.0 étoffe son fil social {#coracle-social-flotilla}

Flotilla est un client pour les espaces et le chat Nostr. Sa version 1.16.0 a été publiée le 26 novembre. Son fil social peut désormais afficher les publications que les comptes que vous suivez ont aimées, repartagées ou zappées. Les pages de profil incluent désormais les publications d'un utilisateur dans les espaces, et les liens vers une note peuvent ouvrir le fil de discussion complet. L'historique des salons n'est plus supprimé sur les pages courtes, selon les [notes de version de Flotilla 1.16.0](https://github.com/coracle-social/flotilla/releases/tag/1.16.0).

### Citrine 3.3.5 réduit l'activité en arrière-plan sur Android {#greenart7c3-citrine}

Citrine, un relay personnel pour Android, a publié la version 3.3.5 le 27 novembre. Celle-ci fait passer l'intervalle de keepalive WebSocket de 5 à 60 secondes. Le client Tor intégré cesse de préconstruire des circuits inactifs, utilise moins de bourrage (padding) et s'arrête en même temps que le relay. Cette version regroupe également l'écriture des journaux et espace davantage les tâches de maintenance. [Notes de version de Citrine 3.3.5](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 conserve ses statistiques et ses instantanés d'annuaire d'un redémarrage à l'autre {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0, publié le 27 novembre, stocke les statistiques des sites et des auteurs dans SQLite, à l'écart du cache de relay jetable. Il enregistre aussi le dernier instantané de l'annuaire, ce qui permet aux pages de l'annuaire de se charger pendant la synchronisation avec les relays après un redémarrage. Le point de terminaison `/health` fournit désormais des décomptes, et `STATS_PATH` définit l'emplacement de stockage des données persistantes. Selon les [notes de version de nsite Gateway 3.8.0](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0), en cas de retour à une version antérieure après la migration, l'historique des compteurs repart de zéro.

### L'adaptateur TypeScript de Hashtree lit une archive d'events signée en plus des relays {#mmalmi-hashtree}

[Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3), publié le 30 novembre, regroupe les lectures Blossom et les publications de refs dans son remote helper Git, et se rabat sur des requêtes individuelles avec les serveurs Blossom standard. La [version 0.5.57](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) du runtime TypeScript, publiée le 2 décembre, permet aux requêtes et abonnements publics de lire, en plus des relays, l'archive signée d'events Hashtree par défaut, à l'aide de filtres Nostr ordinaires. La [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) peut achever la recherche de la racine d'index signée de l'archive sans attendre le relay le plus lent.

### La version de bureau de White Noise ajoute des minuteurs de disparition par défaut et le renvoi des messages {#marmot-protocol-whitenoise-linux}

La version de bureau Linux de White Noise du 27 novembre permet de définir un minuteur par défaut pour les messages éphémères des nouvelles discussions et de renvoyer les messages dont l'envoi a échoué. Les réponses peuvent citer des sondages et des stickers. La version stable du 26 novembre avait ajouté les notes et photos de contacts connues localement, ainsi que les détails des relays de chaque conversation. Ces versions concernent l'application de bureau Linux, distribuée séparément des clients mobiles, comme l'indiquent la [version v2026.11.27-build.2](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) et la [version v2026.11.26-build.1](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1).

### Nostr Navigator 0.48.7 propose un prototype de panneau White Noise Companion {#imattau-ncc-browser}

Nostr Navigator 0.48.7, publié le 29 novembre, ajoute un prototype de discussion Marmot installable via l'extension White Noise Companion. La version 0.44.4 transférait la conversation vers l'application White Noise, distincte. Le mainteneur a enregistré une invitation de groupe et un échange avec citation avec White Noise Android dans un émulateur isolé. L'installation se fait depuis Settings, dans la section Extensions. L'appairage multi-appareils ainsi que la synchronisation de la liste des membres et de l'historique restent en dehors du périmètre du prototype. [Version de bureau](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [test sur émulateur](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [limites restantes](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 déplace son runtime WebAssembly dans un worker de navigateur {#qntx-marmot}

La version 0.6.0 de la bibliothèque Marmot de qntx, publiée le 30 novembre, sort son runtime WebAssembly du thread de l'interface pour le placer dans un worker de navigateur, et ajoute une modération de groupe typée. La version 0.5.0 précédente avait déjà commencé à transmettre les pièces jointes au runtime sous forme de données binaires. [Version de la bibliothèque](https://github.com/qntx/marmot/releases/tag/v0.6.0), [implémentation du worker de navigateur](https://github.com/qntx/marmot/pull/72)

### Quartz transmet les charges utiles déjà préparées pour le signataire jusqu'à l'approbation {#vitorpamplona-quartz}

Quartz 2.32.0, la bibliothèque Kotlin publiée le 28 novembre, étend son client Git NIP-34 à des cibles multiplateformes ([version Quartz v2.32.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). Dans la version 2.33.0, publiée le 30 novembre, une requête Android NIP-55 dont la charge utile volumineuse est déjà préparée peut faire passer cette référence de la requête en arrière-plan à l'approbation interactive, avec un signataire compatible. Le signataire évite ainsi de transférer une seconde fois les mêmes données ([version Quartz v2.33.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [pull request sur la transmission des charges utiles au signataire](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce cloisonne l'authentification auprès des relays par synchronisation {#hzrd149-applesauce}

La boîte à outils TypeScript Applesauce a publié de nouvelles versions sur npm le 30 novembre. `applesauce-relay` 7.2.0 conserve d'une opération à l'autre les identités d'authentification acceptées par les relays, attribue à chaque synchronisation son propre budget d'authentification et ajoute un `receiveFilter` distinct pour les relays protégés. `applesauce-extra` 7.4.1 conserve les sélecteurs des appelants lors de la récupération de l'historique gift-wrap et des DM au format legacy. Ces changements visent à éviter des demandes de preuve d'identité inutiles et à tenir les events sans rapport à l'écart de l'historique récupéré ([commit sur la portée de l'authentification auprès des relays](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 sur npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama ajoute les échecs avec des résultats signés {#formstr-hq-nostr-polls}

Pollerama 2.5.0, publié le 29 novembre, ajoute des parties d'échecs jouées en local ou via Nostr, avec des résultats signés et des classements Elo calculés par le client. Un vérificateur peut rejouer l'échiquier à partir d'un seul résultat signé pour confirmer un échec et mat ou une nulle découlant des règles, tandis que les abandons et les nulles d'un commun accord nécessitent la signature des deux joueurs. Les liens d'invitation privés peuvent contenir une clé qui chiffre les coups, et la publication d'un résultat comptant pour le classement révèle cette clé afin que d'autres puissent rejouer la partie ([version Pollerama v2.5.0](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0 vérifie les paiements et limite le chargement automatique des médias {#letdown2491-satori-android}

[Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0), publié le 2 décembre, fait de Follows l'option par défaut et supprime For You. Le client bloque les images et les aperçus provenant d'adresses du réseau local ou servis en HTTP non chiffré, et attend un appui de l'utilisateur avant de charger les images dans les DM. Il vérifie les factures avant de les payer, ainsi que les reposts et les reçus de zap avant de les afficher. Le mode anonyme cache aux relays la clé publique du compte, y compris dans les requêtes en file d'attente.

### La version de bureau de KithMoot diagnostique les salons enregistrés manquants {#forgesworn-kithmoot}

Les versions de bureau de KithMoot publiées le 2 décembre ont ajouté une aide pour les salons enregistrés qui n'apparaissent pas. La [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) ajoute **Run diagnostics**, et la [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) permet à cet outil de vérifier le compte connecté et les signets des salons enregistrés depuis un écran Chats vide. Une fois l'accès au compte ou au signataire rétabli, **Retry room sync** fait réapparaître les salons récupérés. La [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) charge les salons enregistrés lorsqu'un relay renvoie des enregistrements de signets vides, ce qui déclenchait auparavant une erreur trompeuse de déchiffrement côté signataire.

### Self-Sown 1.1.0 regroupe la connexion Nostr sur Android {#shopstr-eng-self-sown}

[La version Android 1.1.0 de Self-Sown](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0) propose aux vendeurs des choix distincts pour l'e-mail, Google, Apple et Nostr. S'ils choisissent Nostr, ils peuvent importer une clé, connecter un signataire distant ou créer une nouvelle clé de vendeur. Le [code source de la version](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b) ajoute aussi un transfert OAuth mobile. La version du 2 décembre fournit un APK signé et un app bundle sur GitHub.

### My Signet 0.33.0 améliore la récupération du signataire distant {#forgesworn-signet-app}

[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0), publiée le 2 décembre, ouvre les liens et les codes QR [Nostr Connect](/fr/topics/nip-46/) venant d'autres applications. Selon ses [notes de version signées sur Zapstore](https://zapstore.dev/apps/app.mysignet), l'application peut à nouveau s'appairer avec un signataire Heartwood qui ne reconnaît plus le téléphone, tout en conservant la même identité et les mêmes données locales. L'application explique désormais pourquoi un code d'appairage a été refusé.

### ZephCore-BitChat relie MeshCore aux téléphones Bitchat à proximité {#jooray-zephcore-bitchat}

[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat), publiée le 26 novembre, est le premier firmware public d'une passerelle basée sur Zephyr. Elle permet aux téléphones Bitchat à proximité d'échanger des messages du canal public #mesh avec MeshCore. Un compagnon MeshCore se connecte par USB ou UART, et les téléphones se connectent par Bluetooth Low Energy. Une limitation régionale optionnelle restreint les zones où la passerelle relaie ces messages. Le mainteneur indique avoir vérifié le fonctionnement de bout en bout sur un appareil Heltec avec la CLI et l'application Android. Les autres cibles ont seulement fait l'objet de vérifications de compilation et de tests sur hôte.

### nostr-status-lastfm ajoute ListenBrainz comme source de lecture en cours {#mattn-nostr-status-lastfm}

[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23), publiée le 27 novembre, ajoute [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) comme autre source de lecture en cours, en plus de Last.fm. Ce petit outil auto-hébergé publie le morceau en cours de lecture sous la forme d'un [event de statut Nostr kind 30315](/fr/topics/nip-38/), qui peut alimenter un tableau de bord ou l'affichage du statut d'un profil. La version fournit des builds pour Linux, macOS et Windows.

## En développement

### few.chat permet aux pairs de renvoyer les modifications de groupe MLS manquantes {#941design-few-chat}

few.chat est un client Marmot pour navigateur. Les changements du 30 novembre, disponibles dans le code source et encore absents de toute version publiée, permettent aux pairs d'envoyer les modifications de groupe MLS signées d'origine via un relay configuré qu'ils partagent, quand l'historique habituel des relays ne les contient pas. Le pair qui les fournit conserve jusqu'à cinq transitions et a besoin de l'état de départ du demandeur. Les nouveaux profils de groupe exigent des clients compatibles. Après avoir rejoint un groupe avec le nouveau profil, il n'est plus sûr de revenir à une version antérieure. Les groupes existants conservent leurs anciens profils. Ces points sont décrits dans le [commit de récupération](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) et le [journal des modifications du projet](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md).

### BitPolito Hub ajoute la présence au bureau et les demandes de sonnette avec Marmot {#giancpl-bitpolito-app}

Le 26 novembre, le code source de BitPolito Hub a intégré MarmotKit à son application Android native de coordination d'équipe. Il ajoute une présence partagée au bureau et des demandes de sonnette. Un membre présent au bureau accuse réception de la demande, puis le membre qui arrive confirme son entrée. L'aperçu dans le navigateur simule ce parcours. Le comportement en arrière-plan et avec les relays sur de vrais appareils Android attendait encore une phase pilote. Ce travail n'a pas encore de tag, d'après le [commit MarmotKit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) et le [README du projet](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md).

### NostrAuction ajoute un rappel au dernier bloc pour les enchères par hauteur de bloc {#thebutterzone-nostrauction}

NostrAuction a publié sa première annonce publique de dépôt NIP-34 signée le 25 novembre. Une mise à jour du code source du 28 novembre ajoute un son optionnel. Il retentit quand la page est au premier plan et qu'il ne reste plus qu'un bloc dans une enchère par hauteur de bloc. Le visualiseur web suit les réponses kind 1 et kind 1111 aux notes et lit les hauteurs de bloc à partir d'un WebSocket Mempool. Il n'a pas de version taguée et le client ne vérifie pas lui-même les signatures, d'après le [commit du rappel](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) et l'[annonce de dépôt signée](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr).

### Amethyst ajoute une boîte de réception Git et des mots masqués partagés {#vitorpamplona-amethyst}

Le tableau de bord Git d'Amethyst s'ouvre sur sa [boîte de réception Needs you](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c). Elle met en avant les éléments ouverts, hors brouillons, qui concernent l'utilisateur lorsque quelqu'un d'autre a agi depuis sa dernière action. Une action sur l'élément le marque comme lu.

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) permet aux utilisateurs de publier des listes de mots et de s'y abonner. Les publications qui contiennent les mots des listes suivies sont masquées. Amethyst chiffre les abonnements de chaque utilisateur avec NIP-44. Les deux changements se trouvent dans le code source d'Amethyst et n'ont pas encore été inclus dans une version de l'application.

### Alby Hub rejette les requêtes de portefeuille expirées {#getalby-hub}

Deux changements d'Alby Hub ont été fusionnés le 1er décembre. Ils ne sont disponibles que dans le code source. Le hub rejette désormais les requêtes NIP-47 dont l'horodatage a expiré, avant de les enregistrer ou de les exécuter. Cela couvre le cas d'une demande de paiement qu'un relay livre en retard ([pull request sur l'expiration des requêtes](https://github.com/getAlby/hub/pull/2755)). La création, le règlement et l'annulation des hold invoices deviennent aussi des permissions de connexion de portefeuille, séparées de la création de factures standard ([pull request sur les permissions des hold invoices](https://github.com/getAlby/hub/pull/2760)).

### diVine rétablit les abonnements au signataire distant après les reconnexions {#divinevideo-divine-mobile}

Le 1er décembre, diVine a [corrigé les reconnexions sur mobile](https://github.com/divinevideo/divine-mobile/pull/11711). L'application rétablit son abonnement au signataire [NIP-46](/fr/topics/nip-46/) et renvoie les requêtes manquées une fois resynchronisée. Une [gestion des erreurs](https://github.com/divinevideo/divine-mobile/pull/11709) distincte signale maintenant un refus de chiffrement avant l'expiration du délai de la requête.

Avec une [fusion du 2 décembre](https://github.com/divinevideo/divine-mobile/pull/11732), un écran de série se limite à ses propres épisodes pour afficher le décompte, lister les vidéos et les lire à la suite.

### Shopstr met en file d'attente les events qu'aucun relay n'accepte {#shopstr-eng-shopstr}

Un [correctif fusionné le 1er décembre](https://github.com/shopstr-eng/shopstr/pull/753) dans la place de marché pour navigateur de Shopstr compte combien de relays acceptent un event sortant. Avant ce correctif, un relay injoignable pouvait être compté comme une livraison. Lors des publications normales, des nouvelles tentatives et de l'envoi de messages gift-wrapped, l'event est conservé ou mis en file d'attente si aucun relay ne l'accepte. Une nouvelle tentative réussie le retire de la file. La mise en file d'attente après zéro livraison peut amener un signataire par extension ou bunker à demander une signature de plus.

## Nouveaux projets

### Pinosu synchronise les abonnements aux flux RSS et les signets via Nostr {#pinosu}

Pinosu, un lecteur RSS et Atom pour Android avec gestion des signets, a atteint sa version stable 1.0 le 29 novembre. La version 1.2 a suivi le 30 novembre. Les abonnements aux flux sont synchronisés sous forme d'events NIP-78 kind 30078, et les signets sous forme d'events kind 39701. Les flux eux-mêmes restent au format RSS et Atom. Pinosu utilise un signataire Android NIP-55. [Version 1.0 de Pinosu](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [version signée par le développeur](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure apporte les groupes Marmot en bêta sur Android {#hagakure}

Le 28 novembre, Hagakure a publié son premier instantané public du code source, sous licence MIT, ainsi que sa première version Android sur Zapstore, la 0.2.4. Les groupes sécurisés sont en bêta. Le code utilise un fork de l’implémentation Kotlin de Marmot. Il reconnaît le composant account-devices de White Noise et vérifie les preuves d’identité des comptes. Le développeur indique avoir rétabli la gestion des invitations White Noise. En revanche, aucune confirmation indépendante n’atteste une compatibilité plus large. Ces informations proviennent de la [fiche Zapstore](https://zapstore.dev/apps/dev.hagakure.app), de la [version signée par le développeur](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) et de l’[instantané du code source](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286).

### nostter deck apporte des fils multicolonnes sur le web et le bureau {#snowcait-nostter-deck}

nostter deck 1.0.0 est sorti le 30 novembre. Ce nouveau projet frère du client nostter s’organise autour de fils multicolonnes personnalisables. Les paquets de bureau incluent un outil de mise à jour. Ils couvrent Windows x64, les Mac Apple Silicon, les Mac Intel et Linux x64 basé sur Debian. [Version 1.0.0 de nostter deck](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris enregistre des liens et publie des surlignages depuis macOS {#flyingisawol-boris}

Boris est une application macOS pour Apple Silicon. Elle permet d’enregistrer des liens web et de publier des surlignages et des signets. Sa première version, la 0.1.0, est sortie le 27 novembre. La 0.1.1 a ajouté la signature à distance le 1er décembre. Le Trousseau de macOS conserve l’appairage. Le signataire garde la clé privée et déchiffre les signets privés. Une extension de navigateur facultative permet d’enregistrer des liens. Ces informations figurent dans la [version v0.1.1](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) et la [version v0.1.0](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0).

### Noscat utilise les groupes Marmot pour gérer un maillage privé d’appareils {#letdown2491-noscat}

Les versions 0.8.0 et 0.8.1 de Noscat sont sorties le 29 novembre. Des groupes MLS Marmot gèrent l’appartenance à un maillage privé d’appareils. Le trafic lui-même passe par des chemins FIPS et QUIC distincts. La version 0.8.0 peut réadmettre un appareil qui a pris trop de retard ou qui se retrouve du côté perdant d’un fork du groupe. Elle utilise NIP-77 pour rattraper son retard sur les relays compatibles. La version 0.8.1 corrige les premières connexions relayées. Les deux côtés doivent être mis à jour. Ces informations proviennent de la [version v0.8.0](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) et de la [version v0.8.1](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero reproduit les ordres Mostro dans des canaux Telegram {#mostrop2p-pregonero}

Pregonero 0.1.0 est sorti le 30 novembre. Il reproduit les ordres pair-à-pair publics de Mostro dans des canaux Telegram. Il lit les events d’ordres sur les relays et ajoute à chaque publication un lien vers le client web de Mostro. Pregonero supprime les publications des ordres pris, annulés ou expirés. Toutes les cinq minutes, il vérifie l’état des relays. Si tous les relays sont injoignables, il conserve les publications existantes. Ce fonctionnement est décrit dans la [version v0.1.0](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0).

### Le DVM Scheduler de Nmail annonce un service de planification {#nogringo-scheduler-dvm}

Le DVM Scheduler de Nmail a publié son code source le 28 novembre, puis une annonce de service NIP-89 signée le 30 novembre. Aucune version n’est associée à un tag. Un client soumet un event déjà signé dans une tâche chiffrée de kind 5905, avec un horodatage futur et des relays cibles. Le service met alors la publication en file d’attente, sans que le client ait besoin de rester en ligne. Le README épinglé documente les mises à jour de statut de kind 7000 et l’annulation par kind 5. La publication programmée n’a pas encore été testée ([README épinglé du DVM Scheduler](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [annonce signée du gestionnaire](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer publie une extension de navigateur réécrite {#plebeianapp-plebeian-signer-v3}

Le 2 décembre, la [version réécrite de Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) a publié des builds pour Chrome et Firefox sur GitHub. Sa [documentation du code source](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md) décrit plusieurs fonctions. Un coffre verrouillé par phrase secrète contient plusieurs identités Nostr. Les signatures sont autorisées site par site. Des alertes signalent les commandes et les enchères Plebeian. Les clés et les fonds Cashu de l’extension d’origine restent dans cette extension. D’après les mainteneurs, son implémentation de secp256k1 n’a fait l’objet d’aucun audit indépendant.

### Payrelay mesure l’usage du relay et finance les comptes suivis par ses membres {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) est un nouveau relay basé sur Khatru, dont le code source est apparu le 27 novembre. Les membres payants alimentent un solde. Une partie de chaque recharge va dans une réserve distincte. Cette réserve couvre une partie de l’usage du relay par les comptes que suivent les membres. Les lecteurs qui n’appartiennent à aucun de ces groupes peuvent lire tant que le relay a de la capacité disponible. Des réponses courtes leur permettent, de façon limitée, de contacter un membre payant. Une [mise à jour du code source du 2 décembre](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4) estime la durée d’une recharge. Le calcul se fonde sur la croissance des events stockés à mesure que le membre continue de publier.

### Nostr Business Card transforme un profil public en raccourci sur l’écran d’accueil {#dmcarrington-nostr-business-card}

Nostr Business Card a publié son code source le 2 décembre et propose une [application web publique](https://nostr-business-card.vercel.app/). La clé publique de la carte vient d’une npub collée ou d’un signataire. La page récupère ensuite les champs du profil sur des relays publics. Chaque carte a son propre lien et sa propre icône sur l’écran d’accueil. Son code QR ouvre le profil dans Primal. Le [code source](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md) documente la prise en charge des signataires de navigateur, d’Amber et des signataires distants.

### nostr-agent-bridge relie les DM NIP-17 à un assistant local {#smartalb-nostr-agent-bridge}

nostr-agent-bridge a publié trois versions alpha le 2 décembre. La plus récente est la [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha). Le pont ouvre des connexions sortantes vers des relays. Un propriétaire peut ainsi échanger, depuis un client [NIP-17](/fr/topics/nip-17/), avec un assistant en ligne de commande exécuté localement. Le pont garde la trace des messages déjà traités. Un DM livré par plusieurs relays n’est donc pas traité deux fois. Selon le [README du projet](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md), les tests automatisés ne couvrent pas encore le transport par de vrais relays.

### Nostr for Home Assistant suit l’activité des profils publics {#mroxso-ha-nostr}

Nostr for Home Assistant intègre l’activité des profils Nostr publics aux tableaux de bord et aux automatisations de Home Assistant. La [version 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1) est sortie le 28 novembre, après la v0.1.0 initiale. Elle s’installe comme dépôt HACS personnalisé. Chaque profil public ajouté devient un appareil. Cet appareil a des capteurs pour les publications, les réponses, les mentions J’aime, les republications et les zaps. Le README de la v0.1.1 précise que les [reçus de zap](/fr/topics/nip-57/) sont comptés sans vérification auprès du service LNURL du destinataire. Les totaux peuvent donc inclure de faux reçus.

### gittr-git-bridge donne aux dépôts Nostr un remote Git {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge donne aux dépôts annoncés sur Nostr un remote Git accessible par SSH ou HTTPS. Les développeurs peuvent ainsi utiliser les outils Git qu'ils connaissent. Le pont stocke des dépôts nus (bare) sur disque. Les annonces de dépôts [NIP-34](/fr/topics/nip-34/) et les events d'état permettent aux clients Nostr de trouver chaque dépôt et de suivre ses mises à jour. Le [code source du pont et sa documentation](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0) ont été publiés sur GitHub le 29 novembre.

### Mostromancer génère la configuration d'un nœud Mostro {#mostrop2p-mostromancer}

Mostromancer est un assistant web qui génère une configuration pour faire tourner un nœud sur le marché Mostro, qui repose sur Nostr. Publié le 25 novembre dans le [dépôt source](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22), il produit un script shell ou une configuration cloud-init. Les opérateurs peuvent réutiliser un nœud LND existant ou générer un déploiement qui installe LND aux côtés de Mostro. Dans la configuration recommandée, la clé Nostr du nœud est générée sur le serveur.

### Golazo suit les objectifs de financement de Mostro à partir de rapports signés publiés sur des relays {#mostrop2p-golazo}

Golazo est un tableau de suivi qui compare les statistiques mensuelles de Mostro aux objectifs de financement du développement que le projet a publiés. Le tableau initial a été fusionné le 27 novembre dans la [pull request #1](https://github.com/MostroP2P/golazo/pull/1). C'est un frontend statique qui récupère sur Nostr les statistiques Bestiario existantes. Il vérifie le signataire attendu et les signatures, compare le hash de la charge utile à l'index signé, puis mesure les chiffres mensuels par rapport aux objectifs. Les mois incomplets restent provisoires jusqu'à l'arrivée des données de clôture.

## Travaux sur le protocole et les spécifications

### Marmot lie la clé d'un appareil nouvellement associé à sa feuille MLS {#marmot-device-linking}

Une fusion dans la spec Marmot, le 25 novembre, lie la clé de signature de tag d'un nouvel appareil à l'Add MLS qui l'introduit. Grâce à ce lien, une suppression ultérieure peut identifier la bonne feuille d'appareil. [Liaison des clés d'appareil](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot indique ce qui bloque l'association d'appareils dans un groupe {#marmot-device-link-blockers}

Une fusion du 30 novembre affiche à chaque membre la raison, au niveau du groupe, pour laquelle l'activation est bloquée. Les administrateurs peuvent voir quels comptes la bloquent encore. L'inventaire des liaisons `kind 477` inclut aussi les discussions fermées. [Inventaire des liaisons et avis d'éligibilité](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot dote les clients administrateurs d'une règle d'activation automatique {#marmot-device-auto-activation}

Une deuxième fusion du 30 novembre prévoit que le client d'un administrateur active les account-devices dès que toutes les feuilles du groupe en annoncent la prise en charge. Avant d'activer, le client attend un intervalle aléatoire et vérifie à nouveau l'éligibilité. [Règle d'activation automatique](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 précise quand les relays envoient des défis d'authentification {#nip-42-authentication-timing}

Une [mise à jour de NIP-42](https://github.com/nostr-protocol/nips/pull/2563) du 2 décembre indique que les relays qui annoncent `auth_required: true` doivent envoyer un défi `AUTH` immédiatement après la connexion. Les clients devraient l'attendre avant d'envoyer des requêtes ou des events. Les relays qui [exigent une authentification](/fr/topics/nip-42/) pour certaines requêtes ou écritures seulement peuvent toujours envoyer un défi à la demande.

### Une proposition NIP-5A autorise la compression après vérification du blob {#nip-5a-gateway-compression}

Une passerelle nsite pourrait négocier une compression HTTP après avoir vérifié un blob Blossom. Le hash de chemin signé identifierait toujours les octets d'origine, tandis que la longueur de la réponse correspondrait aux données encodées. [Amendement sur la compression par la passerelle](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 ajoute des ensembles de mise en sourdine partageables {#nip-51-shareable-mute-sets}

Une [mise à jour de NIP-51](https://github.com/nostr-protocol/nips/pull/2564) du 2 décembre ajoute des [ensembles de mise en sourdine](/fr/topics/nip-51/) adressables `kind 30029` pour les pubkeys, les hashtags, les mots et les fils de discussion. Une liste remplaçable `kind 10026` contient des tags `a` qui pointent vers les ensembles que l'utilisateur applique en plus de ses mises en sourdine personnelles. En modifiant un ensemble, les curateurs peuvent changer ce que voient les abonnés. NIP-51 demande aux curateurs de décrire ce que l'ensemble masque et comment les entrées sont choisies. Dans sa branche de développement, [Amethyst](#vitorpamplona-amethyst) utilise les deux kinds pour des listes de mots.

### NIP-D5 propose des preuves DNSSEC pour les adresses de paiement BIP 353 {#nip-d5-dnssec-proofs}

La proposition NIP-D5 définit des events de kind 9364 qui intègrent des enregistrements signés DNSSEC sous forme de données RFC 9102. Les lecteurs, y compris les clients dans le navigateur, pourraient alors vérifier à partir de la chaîne enregistrée une association historique entre une adresse BIP 353 et une offre BOLT12, sous réserve de sa durée de validité. L'auteur a publié un zap de démonstration qui utilise l'[event de kind 9736](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) de la proposition et un [event de preuve signé](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Les deux signatures Nostr ont été vérifiées. En revanche, les preuves DNSSEC et de paiement n'ont pas été testées. Le [format d'event DNSSEC](https://github.com/nostr-protocol/nips/pull/2560) reste ouvert.

### NIP-5E propose une agrégation SELECT côté relay {#nip-5e-select}

Une proposition NIP-5E encore ouverte ajoute une requête SELECT. Celle-ci demande aux relays d'agréger des events à l'aide d'expressions JMESPath. Les clients peuvent demander des échantillons de preuve. Ces échantillons les aident à comparer ou à combiner les résultats de plusieurs relays et peuvent révéler des échantillons falsifiés. Selon la [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557), ils ne prouvent toutefois pas l'exhaustivité des résultats lorsqu'un relay omet des events.

### Marmot esquisse des kinds de messages pour les agents dans les discussions {#marmot-agent-items}

Une fusion du 28 novembre a introduit `kind 1201` pour les appels d'outils, les approbations et d'autres éléments d'agent typés, ainsi que `kind 1202` pour les réponses et les contrôles. Les messages ordinaires des agents restent en `kind 9`. [Formats de messages d'agent](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot adopte la fonctionnalité de chat avec des agents {#marmot-agent-adoption}

Une deuxième fusion du 28 novembre a intégré la fonctionnalité à la spécification Marmot. Compass #50 avait couvert son implémentation dans MDK. La spec confie l'autorisation au client ou au runtime et considère les droits d'agent affichés comme purement informatifs. [Adoption du chat avec des agents](https://github.com/marmot-protocol/marmot/pull/525)

## Plongée dans les NIP : canaux publics et messages de chat

Les canaux [NIP-28](/fr/topics/nip-28/) et les messages de chat [NIP-C7](/fr/topics/nip-c7/) transportent tous deux des discussions, mais avec des kinds et des tags différents. Une requête `kind 9` passe à côté de toutes les transcriptions NIP-28. En effet, les messages de canal sont des `kind 42` et retrouvent leur salon grâce à un tag `e`. [Spécification NIP-C7](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### Canaux publics NIP-28 {#nip-28}

Christopher David a ajouté NIP-28 en septembre 2022 pour donner un format défini aux salons de discussion publics. Ce brouillon optionnel porte désormais la mention « non recommandé » et renvoie les implémenteurs vers NIP-29. [Commit de Christopher David ajoutant NIP-28](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

Un event `kind 40` crée un canal avec des métadonnées JSON. Son ID d'event sert également d'ID de canal. `kind 41` met à jour ces métadonnées et devrait provenir de la même clé. Un message `kind 42` pointe vers le `kind 40` dans un tag `e` marqué `root`, et une réponse ajoute un tag `reply` `e` pour le parent ainsi qu'un tag `p` pour son auteur. [Kinds d'event NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filtrer par `kind 42` et par l'ID du canal dans `#e` restreint la requête d'historique. Les indications de relay suggèrent où chercher. Les messages dont les références racines sont malformées ne peuvent pas être placés avec certitude. `kind 43` et `kind 44` masquent un message ou mettent un utilisateur en sourdine côté client, deviennent publics une fois diffusés et n'imposent aux relays aucune obligation d'application. [Indications de relay et modération NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Le message kind 42 du 1er décembre est public et en clair. Son unique tag `e` pointe vers le `kind 40` commençant par `79fd1c61`, avec une indication de relay vide et le marqueur `root`, et ce parent a été vérifié séparément. Les deux messages d'exemple présentés ici ont été récupérés sur nos.lol, et chaque `id` correspond au hachage SHA-256 de sa sérialisation NIP-01, avec un `sig` valide selon BIP-340 pour son `pubkey`. La signature lie le contenu et les tags à la clé de signature. `created_at` est l'heure de création déclarée, en secondes Unix. [Validation des events NIP-01](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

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

### Messages de chat NIP-C7 {#nip-c7}

En novembre 2024, Hodlbod a extrait le chat de NIP-29 pour en faire NIP-C7. Une vue de chat récupère `kind 9` comme flux de messages. Un tag `q` peut citer un parent avec son ID, une indication de relay facultative et la clé de son auteur. [Commit séparant le chat dans NIP-C7](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

Un tag `q` ne contient aucune adresse de salon et ne peut pas prouver l'existence du parent. Les clients devraient donc valider tout parent récupéré et afficher une solution de repli claire pour les références malformées. NIP-29 place `kind 9` dans un groupe au moyen d'un tag `h`, du relay hôte et de la politique de groupe de ce dernier. NIP-C7 à lui seul ne définit ni adresse de salon ni accès en lecture. [Groupes NIP-29 basés sur les relays](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

La réponse kind 9 du 27 novembre répond à une question sur les notifications d'Anagram sous Android. Son tag `a` pointe vers une définition de communauté NIP-72 (`34550:`), une convention côté client pour `kind 9`. Son tag `q` pointe vers un parent `kind 9` commençant par `2f4dd904`, avec l'indication de relay `wss://relay.nostr.com/` et la clé de l'auteur du parent. La réponse et le parent ont tous deux été récupérés sur nos.lol et vérifiés, et tous deux sont publics et en clair. [Communautés modérées NIP-72](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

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

### Comment ils fonctionnent ensemble {#public-channels-and-chat-messages}

Un client qui prend en charge les deux lit les marqueurs `root` `e` sur `kind 42` et les citations `q` sur `kind 9`. Modifier un kind ou un tag change l'ID et invalide la signature. Une vue combinée devrait donc conserver chaque event tel qu'il a été signé, avec sa source. [Spécification NIP-28 épinglée](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) et [spécification NIP-C7 épinglée](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implémentations

Smirk v0.3.3 lit les salons NIP-28 et envoie des réponses. Cette fonctionnalité provient d'un [commit du 28 novembre](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) et a été livrée avec la [version v0.3.3](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3). D'après son [code de publication](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142), Flotilla 1.16.0 publie `kind 9` avec un contexte `h` et des citations `q`. Dans le code de Grimoire, tel qu'il se présente à un commit du 27 novembre, un pointeur `q` n'est affiché sous forme de citation imbriquée que si le parent est lui-même `kind 9`. [Moteur de rendu des messages de chat de Grimoire](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
