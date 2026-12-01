---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: true
type: newsletters
---

**This week:** [Satori Desktop 0.15.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0) syncs each draft as its own encrypted NIP-37 event. [GRAIN 0.8.4](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4) gives every filter in a multi-filter `REQ` its own limit. The White Noise CLI and daemon add NIP-46 remote signing in source used for the [MDK 0.20.0-rc.7 testing build](https://github.com/marmot-protocol/mdk/releases/tag/wn-agent-v0.20.0-rc.7).

## Top Stories

### Satori Desktop 0.15.0 syncs drafts as encrypted NIP-37 events {#letdown2491-satori-desktop}

Satori Desktop 0.15.0, released November 29, syncs drafts as individual encrypted [NIP-37](/en/topics/nip-37/) events. It keeps both versions after simultaneous edits and opens drafts it cannot safely edit in read-only mode. If an account has a `kind 10013` private relay list, Satori sends drafts only to those relays. The release also replaces an empty-composer save path that could erase drafts before they loaded. [Satori Desktop release](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 gives each REQ filter its own limit {#0ceanslim-grain}

GRAIN's November 30 release, 0.8.4, applies a separate [NIP-01](/en/topics/nip-01/) `limit` to each filter in a multi-filter `REQ`, up to `max_limit`, which fixes the shared search limit in 0.8.3 that starved later filters. When a replaceable or addressable event has been superseded, the relay now answers `OK` `false` with a `duplicate:` reason, and deleted events stay blocked. GRAIN also batches connection writes and indexes live subscriptions by author, kind and tag ([GRAIN 0.8.4 release](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat adds NIP-17 DMs and repairs mesh handoff {#permissionlesstech-bitchat}

Bitchat 2.1.0 for Apple platforms, released November 30, sends standard [NIP-17](/en/topics/nip-17/) direct messages for remote interoperability and keeps sender self-copies for linked devices. Remote photos and voice notes travel as encrypted Blossom uploads, and opt-in iOS push in Everyday Mode decrypts on the device. Version 2.1.1 followed on December 1 with fixes for DM handoff from Bluetooth Low Energy to Nostr, relay fan-out, route exchange and a keepalive crash ([Bitchat v2.1.0 release](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0), [Bitchat v2.1.1 release](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1)).

### Rust Nostr Dev Kit ships four security fixes {#nostrdevkit-nostr}

The Rust Nostr Dev Kit published patched crates on November 28, and applications that update get four security fixes. `nostr` 0.45.8 tightens NIP-05 name and domain validation ([NIP-05 validation advisory](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)), and `nostr-sdk` 0.45.7 enforces NIP-42 access control for gift-wrapped DMs on its embedded relay ([embedded relay access advisory](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4 binds NIP-46 responses to the paired signer ([NIP-46 response binding advisory](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Following the 0.45.2 release covered in Compass #50, `nostr-browser-signer-proxy` 0.45.3 fixes token handling and adds host and origin validation ([browser signer proxy advisory](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### White Noise CLI and daemon add NIP-46 remote signing {#marmot-protocol-mdk}

The White Noise CLI `wn` and daemon `wnd` support [NIP-46](/en/topics/nip-46/) remote accounts in the source used for MDK 0.20.0-rc.7, a December 1 testing build. The host can operate without importing the user's private key, and the daemon restores approved remote sessions after restart. Apple integrations updating to this MarmotKit candidate also need its matching Swift wrapper and privacy file. [Remote signing implementation](https://github.com/marmot-protocol/mdk/pull/3816), [Apple integration notes](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0-rc.7)

## Tagged Releases

### Nostream 3.17 publishes an opt-in NIP-43 membership list {#cameri-nostream}

Nostream 3.17.0, released November 28, adds an opt-in [NIP-43](/en/topics/nip-43/) membership list. The signed `kind 13534` event updates after joins, leaves and accepted requests to vanish, up to 10,000 entries. The [NIP-70](/en/topics/nip-70/) protection tag restricts submission and readers can see the listed keys. Version 3.17.1 keeps admission and vanish state when a renewal invoice is created. [Membership list implementation](https://github.com/cameri/nostream/pull/1199), [3.17.1 release](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### Amber 7.0.0-pre6 prerelease groups desktop approvals by app {#greenart7c3-amber}

Amber, an Android and desktop signer, published prerelease 7.0.0-pre6 on November 27. This is the first published build with the [shared per-relay subscription fix](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). On desktop, approval requests now arrive in batches grouped by app and method, and users can decide per request or for a whole section. The `amber switch-relays` command saves relays returned by the signer into the paired CLI profile. The prerelease also fixes excessive reconnects and lingering Tor clients on Android and desktop. [Amber prerelease notes](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 retries NIP-46 requests after reconnect {#mptfire-wisp}

Fire Wisp, an Android fork of Wisp, released 1.3.7 on December 1. After a reconnect, it retries in-flight [NIP-46](/en/topics/nip-46/) requests and fixes subscription races. It also scales timeouts for Tor and shows signer failures in the app flow. Link previews are now off by default in feeds and DMs, and users who turn them on in Tor mode get Tor-aware fetching. The automatic fallback to a public [Blossom](/en/topics/blossom/) server is gone, so uploads show the configured server's errors, per the [Fire Wisp 1.3.7 release notes](https://github.com/mptfire/wisp/releases/tag/v1.3.7).

### Sidecar 1.19.3 lists public and private mutes in the Profile tab {#dmnyc-sidecar}

Sidecar's browser extension lists public and private mutes in the Profile tab starting with version 1.19.3, released November 30. A private entry can store a reason, a link to the note and a relay hint in an encrypted field, using a format shared with Mutable. Public mutes can be converted to private after a confirmation step. Each account gets its own automatic zap setting, limits and spending history. An enabled setting migrates to the active account. [Sidecar 1.19.3 release](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3)

### Flotilla 1.16.0 expands the social feed {#coracle-social-flotilla}

Flotilla is a client for Nostr spaces and chat, and version 1.16.0 was released November 26. Its social feed can now show posts that accounts you follow liked, reposted or zapped. Profile pages now include a user's posts from spaces, and note links can open the full thread. Room history is no longer discarded on short pages, per the [Flotilla 1.16.0 release notes](https://github.com/coracle-social/flotilla/releases/tag/1.16.0).

### Citrine 3.3.5 reduces background activity on Android {#greenart7c3-citrine}

Citrine, an Android personal relay, released 3.3.5 on November 27. It slows its WebSocket keepalive from 5 to 60 seconds. The bundled Tor client stops pre-building idle circuits, uses less padding and shuts down with the relay. The release also batches logs and schedules less frequent maintenance. [Citrine 3.3.5 release notes](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 keeps statistics and directory snapshots across restarts {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0, released November 27, stores site and author statistics in SQLite, separate from the disposable relay cache. It also saves the last directory snapshot so directory pages can load during relay sync after a restart. The `/health` endpoint now reports counts, and `STATS_PATH` sets where persistent data is stored. If you downgrade after the migration, counter history starts again at zero, per the [nsite Gateway 3.8.0 release notes](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0).

### Hashtree 0.5.3 batches Git remote reads and ref publishes {#mmalmi-hashtree}

Hashtree is a set of content-addressed storage tools, and version 0.5.3 was released November 30. Its remote Git helper now batches Blossom blob reads and publishes updates to multiple Git refs in one root publish. With standard Blossom servers, the helper falls back to individual requests. `htree get` and related read commands retry transient failures and report missing child chunks that previously could be skipped, per the [Hashtree 0.5.3 release notes](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3).

### White Noise desktop adds default disappearing timers and message retry {#marmot-protocol-whitenoise-linux}

The November 27 White Noise Linux desktop release lets users set a default disappearing-message timer for new chats and retry failed messages. Replies can quote polls and stickers. The November 26 stable build added locally known contact notes and photos plus relay details for each conversation. These builds apply to the Linux desktop app, which ships separately from the mobile clients, as listed in the [v2026.11.27-build.2 release](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) and the [v2026.11.26-build.1 release](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1).

### Nostr Navigator 0.48.7 offers a prototype White Noise Companion panel {#imattau-ncc-browser}

Nostr Navigator 0.48.7, released November 29, adds an installable Marmot chat prototype through the White Noise Companion extension. Version 0.44.4 handed the conversation off to the separate White Noise app. The maintainer recorded a group invite and one quote exchange with White Noise Android in an isolated emulator. Install it from Settings under Extensions. Multi-device pairing, roster and history sync remain outside the prototype. [Desktop release](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [emulator test](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [remaining limits](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 moves its WebAssembly runtime into a browser worker {#qntx-marmot}

Version 0.6.0 of qntx's Marmot library, released November 30, moves its WebAssembly runtime off the UI thread into a browser worker and adds typed group moderation. The preceding 0.5.0 release had already started passing attachments to the runtime as binary data. [Library release](https://github.com/qntx/marmot/releases/tag/v0.6.0), [browser worker implementation](https://github.com/qntx/marmot/pull/72)

### Quartz carries staged signer payloads into approval {#vitorpamplona-quartz}

Quartz 2.32.0, the Kotlin library released November 28, extends its NIP-34 Git client across multiplatform targets ([Quartz v2.32.0 release](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). In 2.33.0, released November 30, an Android NIP-55 request whose large payload is already staged can carry that reference from the background request into interactive approval with a compatible signer. The signer skips a repeated transfer of the same data ([Quartz v2.33.0 release](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [signer payload handoff pull request](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce scopes relay authentication per sync {#hzrd149-applesauce}

The TypeScript Applesauce toolkit shipped npm releases on November 30. `applesauce-relay` 7.2.0 keeps accepted relay authentication identities across operations, gives each sync its own auth budget and adds a separate `receiveFilter` for protected relays. `applesauce-extra` 7.4.1 keeps callers' selectors when fetching gift-wrap and legacy DM history. These changes are designed to avoid unneeded identity challenges and keep unrelated events out of fetched history ([relay auth scope commit](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 on npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama adds chess with signed results {#formstr-hq-nostr-polls}

Pollerama 2.5.0, released November 29, adds chess played locally or over Nostr, with signed results and Elo ratings computed by the client. A verifier can replay the board from a single signed result to confirm a checkmate or rule-based draw, and resignations and agreed draws need signatures from both players. Private invite links can carry a key that encrypts the moves, and posting a rated result reveals that key so others can replay the game ([Pollerama v2.5.0 release](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

## In Development

### few.chat lets peers resend missing MLS group changes {#941design-few-chat}

few.chat is a browser Marmot client. Its unreleased source from November 30 lets peers send the original signed MLS group changes over a shared configured relay when ordinary relay history lacks them. The serving peer keeps up to five transitions and needs the requester's starting state. New group profiles require compatible clients, joining a group with the new profile makes downgrading unsafe, and existing groups keep their earlier profiles, as recorded in the [recovery commit](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) and the [project changelog](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md).

### BitPolito Hub adds Marmot office presence and doorbell requests {#giancpl-bitpolito-app}

On November 26, BitPolito Hub source added MarmotKit to its native Android team coordination app, with shared office presence and doorbell requests. An office member acknowledges a request, and the arriving member then confirms entry. The browser preview simulates this flow. Background and relay behavior on real Android devices was still waiting on a pilot, and the work has no tag yet, per the [MarmotKit commit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) and the [project README](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md).

### NostrAuction adds a last-block reminder for block-height auctions {#thebutterzone-nostrauction}

NostrAuction [initially deployed November 22](https://njump.me/nevent1qgszu9acd45je9umkkmu9hde7u8q9emths6c4754435px5z8h0ssuqsqyqqqq5ykxg886f5r75y24thfqa0ztxue6wqj3qpkqnkwkw9vdpuq6h95met). A November 28 source update adds an optional sound that alerts when the block-height auction has one block left, to bring the page to the foreground, in addition to the alert when the actual closing block arrives. The web viewer follows kind 1 and kind 1111 replies to notes and reads block heights from a Mempool WebSocket. It has no tagged release and does not check signatures independently on the client, per the [reminder commit](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) and the [signed repository, snapshot-mirrored from GitHub](https://nostrhub.io/naddr1qvzqqqrhnypzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrszqyvhwumn8ghj7emfwsh8x6rpddjhxur9v9ex2tnyd9usqrrwdaehgunpw43hg6t0dca7cqmv)

### Amethyst adds a Needs you inbox for Git work {#vitorpamplona-amethyst}

A change merged into Amethyst source on November 30, and not yet included in a release, makes "Needs you" the default inbox on the NIP-34 Git dashboard. The inbox lists open, non-draft items where someone else has acted since the viewer's latest action and the viewer is involved as maintainer, author, participant or through a mention. Any action by the viewer marks that activity as read ([Needs you inbox commit](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c)).

### Alby Hub rejects expired wallet requests {#getalby-hub}

Two Alby Hub changes merged on December 1 and are available in source only. The hub rejects NIP-47 requests with expired timestamps before persisting or executing them, which covers a payment request that a relay delivers late ([request expiration pull request](https://github.com/getAlby/hub/pull/2755)). Creating, settling and canceling hold invoices also become wallet-connection permissions separate from standard invoice creation ([hold invoice permissions pull request](https://github.com/getAlby/hub/pull/2760)).

## New Projects

### Pinosu syncs RSS feed subscriptions and bookmarks over Nostr {#pinosu}

Pinosu, an Android RSS and Atom reader with bookmarks, reached its stable 1.0 release on November 29, and version 1.2 followed on November 30. Feed subscriptions sync as NIP-78 kind 30078 events, and bookmarks sync as kind 39701 events. The feeds themselves stay RSS and Atom. Pinosu uses a NIP-55 Android signer. [Pinosu 1.0 release](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [developer-signed release](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure brings beta Marmot groups to Android {#hagakure}

On November 28, Hagakure published its first public MIT-licensed source snapshot and its first Android release on Zapstore, version 0.2.4. Secure groups are in beta. The source uses a fork of the Kotlin Marmot implementation, understands White Noise's account-devices component and checks account identity proofs. The developer reports restored handling of White Noise invites, and broader compatibility has no independent confirmation, per the [Zapstore listing](https://zapstore.dev/apps/dev.hagakure.app), the [developer-signed release](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) and the [source snapshot](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286).

### nostter deck brings multi-column feeds to web and desktop {#snowcait-nostter-deck}

nostter deck 1.0.0, released November 30, is a new sibling of the nostter client built around customizable multi-column feeds. The desktop packages include an updater. They cover Windows x64, Apple Silicon Macs, Intel Macs and Debian-based Linux x64. [nostter deck 1.0.0 release](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris saves links and publishes highlights from macOS {#flyingisawol-boris}

Boris is an Apple Silicon macOS app for saving web links and publishing highlights and bookmarks. Its first release, 0.1.0, arrived November 27, and 0.1.1 added remote signing on December 1. The macOS Keychain retains the pairing. The signer keeps the private key and decrypts private bookmarks. An optional browser extension saves links, as listed in the [v0.1.1 release](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) and the [v0.1.0 release](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0).

### Noscat uses Marmot groups to manage a private device mesh {#letdown2491-noscat}

Noscat 0.8.0 and 0.8.1 shipped on November 29. Marmot MLS groups coordinate membership for a private device mesh, and the traffic itself moves over separate FIPS and QUIC paths. Version 0.8.0 can readmit a device that falls too far behind or loses a group fork. It uses NIP-77 to catch up on compatible relays. Version 0.8.1 fixes first relayed connections and requires both sides to update, per the [v0.8.0 release](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) and the [v0.8.1 release](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero mirrors Mostro orders to Telegram channels {#mostrop2p-pregonero}

Pregonero 0.1.0, released November 30, mirrors public Mostro peer-to-peer orders into Telegram channels. It reads order events from relays and links each post to the Mostro web client. Pregonero removes posts for taken, canceled or expired orders. Every five minutes it checks relay state, keeping existing posts if all relays are unreachable, as described in the [v0.1.0 release](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0).

### Nmail Scheduler DVM advertises a scheduling service {#nogringo-scheduler-dvm}

Nmail's Scheduler DVM published its source on November 28 and a signed NIP-89 service advertisement on November 30, with no tagged release. A client submits an already-signed event in an encrypted kind 5905 job with a future timestamp and target relays, and the service queues publication without the client staying online. The pinned README documents kind 7000 status updates and kind 5 cancellation. Scheduled delivery remains untested ([pinned Scheduler DVM README](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [signed handler advertisement](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

## Protocol and Spec Work

### Marmot binds a newly linked device's key to its MLS leaf {#marmot-device-linking}

A November 25 Marmot spec merge ties a new device's tag-signature key to the MLS Add that introduces it. With that binding, a later removal can identify the right device leaf. [Device-key binding](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot exposes group device-linking blockers {#marmot-device-link-blockers}

A November 30 merge shows every member the group-level reason activation is blocked. Administrators can see which accounts still block it, and `kind 477` link inventory includes closed chats. [Link inventory and eligibility notices](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot gives admin clients an automatic activation rule {#marmot-device-auto-activation}

A second November 30 merge calls for an admin's client to activate account-devices once all group leaves advertise support. The client waits a random interval and rechecks eligibility before activation. [Automatic activation rule](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 proposal sets the timing for mandatory challenges {#nip-42-authentication-timing}

Relays advertising `auth_required: true` would send an `AUTH` challenge immediately on connection. The client would wait before sending requests or events. The proposal keeps on-demand authentication for relays that challenge particular requests or writes. [Authentication timing amendment](https://github.com/nostr-protocol/nips/pull/2563)

### NIP-5A proposal allows compression after blob verification {#nip-5a-gateway-compression}

An nsite gateway could negotiate HTTP compression after checking a Blossom blob. The signed path hash would still identify the original bytes, while the response length reflects the encoded data. [Gateway compression amendment](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-D5 proposes DNSSEC proofs for BIP 353 payment addresses {#nip-d5-dnssec-proofs}

Proposed NIP-D5 defines kind 9364 events that embed DNSSEC-signed records as RFC 9102 data. Readers, including browser clients, could then verify a historical binding between a BIP 353 address and a BOLT12 offer from the saved chain, subject to its validity time. The author published a demo zap using the proposal’s [kind 9736 event](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) and a [signed proof event](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Both Nostr signatures verified, with DNSSEC and payment proofs untested. The [DNSSEC event format](https://github.com/nostr-protocol/nips/pull/2560) remains open.

### NIP-5E proposes relay-side SELECT aggregation {#nip-5e-select}

An open NIP-5E proposal adds a SELECT request that asks relays to aggregate over events using JMESPath expressions. Clients can request evidence samples, which help them compare or combine results from several relays and can expose forged samples. The samples offer no proof of completeness when a relay omits events, per [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557).

### Marmot drafts message kinds for agents in chats {#marmot-agent-items}

A November 28 merge introduced `kind 1201` for tool calls, approvals and other typed agent items, plus `kind 1202` for answers and controls. Ordinary agent speech stays `kind 9`. [Agent message formats](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot adopts the agent chat feature {#marmot-agent-adoption}

A second merge November 28 adopted the feature into the Marmot specification. Compass #50 covered the MDK implementation. The spec leaves authorization to the client or runtime and treats displayed agent rights as informational. [Agent chat adoption](https://github.com/marmot-protocol/marmot/pull/525)

## NIP Deep Dive: Public Channels and Chat Messages

[NIP-28](/en/topics/nip-28/) channels and [NIP-C7](/en/topics/nip-c7/) chat messages both carry chat with different kinds and tags. A `kind 9` query misses every NIP-28 transcript, because channel messages are `kind 42` and find their room through an `e` tag. [NIP-C7 specification](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### NIP-28 public channels {#nip-28}

Christopher David added NIP-28 in September 2022 to give public chat rooms a defined format. The optional draft now carries an unrecommended label and points implementers to NIP-29. [Christopher David's commit adding NIP-28](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

A `kind 40` event creates a channel with JSON metadata. Its event ID doubles as the channel ID. `kind 41` updates that metadata and should come from the same key. A `kind 42` message points at the `kind 40` in an `e` tag marked `root`, and a reply adds a `reply` `e` tag for the parent plus a `p` tag for its author. [NIP-28 event kinds](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filtering by `kind 42` and the channel ID in `#e` narrows the history query. Relay hints suggest where to look. Messages with malformed root references cannot be placed confidently. `kind 43` and `kind 44` hide a message or mute a user client-side, become public once broadcast and carry no relay enforcement requirement. [NIP-28 relay hints and moderation](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

The December 1 kind 42 message is public plaintext. Its single `e` tag points to the `kind 40` starting `79fd1c61` with a blank relay hint and the `root` marker, and that parent was verified separately. Both example messages here were recovered from nos.lol, and each `id` matches the SHA-256 hash of its NIP-01 serialization with a `sig` valid under BIP-340 for its `pubkey`. The signature binds the content and tags to the signing key. `created_at` is the claimed creation time in Unix seconds. [NIP-01 event validation](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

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

### NIP-C7 chat messages {#nip-c7}

Hodlbod split chat out of NIP-29 into NIP-C7 in November 2024. A chat view fetches `kind 9` as its message stream. A `q` tag can quote a parent with its ID, an optional relay hint and its author's key. [Commit splitting chat into NIP-C7](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

A `q` tag holds no room address and cannot prove the parent exists, so clients should validate any fetched parent and show a clear fallback for malformed references. NIP-29 places `kind 9` in a group through an `h` tag, the hosting relay and its group policy. NIP-C7 alone sets no room address or read access. [NIP-29 relay-based groups](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

The November 27 kind 9 reply answers a question about Anagram notifications on Android. Its `a` tag points to a NIP-72 community definition (`34550:`), a client convention for `kind 9`. Its `q` tag points to a `kind 9` parent beginning `2f4dd904`, with relay hint `wss://relay.nostr.com/` and the parent author's key. The reply and parent were both recovered from nos.lol and verified, and both are public plaintext. [NIP-72 moderated communities](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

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

### How they work together {#public-channels-and-chat-messages}

A client supporting both reads `root` `e` markers on `kind 42` and `q` quotes on `kind 9`. Editing a kind or tag changes the ID and breaks the signature, so a combined view should keep each event as signed with its source. [Pinned NIP-28 specification](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) and [pinned NIP-C7 specification](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implementations

Smirk v0.3.3 reads NIP-28 rooms and sends replies, a feature from a [November 28 commit](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) that shipped in the [v0.3.3 release](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3). Flotilla 1.16.0 publishes `kind 9` with `h` context and `q` quotes in its [publish code](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142). Grimoire code at a November 27 commit renders a `q` pointer as a nested quote only when the parent is itself `kind 9`. [Grimoire chat message renderer](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
