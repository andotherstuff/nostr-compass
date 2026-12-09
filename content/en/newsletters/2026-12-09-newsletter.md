---
title: "Nostr Compass #52"
date: 2026-12-09
publishDate: 2026-12-09
draft: false
type: newsletters
---

**This week:** [MDK](#marmot-protocol-mdk) makes large group invitations resumable after a restart. [Myco](#origami74-myco) replaces Circles with neighborhoods that share apps and posts. [Amethyst](#vitorpamplona-amethyst) adds local desktop signing ([source repository](https://github.com/vitorpamplona/amethyst)).

## Top Stories

### Marmot Protocol (mdk) {#marmot-protocol-mdk}

The [Marmot](/en/topics/marmot/) encrypted group messaging toolkit [MDK 0.21.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.21.0), released December 4, finds relays and looks up members faster when one relay answers while another stalls ([relay discovery](https://github.com/marmot-protocol/mdk/pull/3993), [member lookup](https://github.com/marmot-protocol/mdk/pull/3949)). [MDK 0.22.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.22.0), released December 6, adds [persistent invitation plans](https://github.com/marmot-protocol/mdk/pull/4068). These plans split large invitations to fit relay event limits and resume after restarts, while existing single-commit invite calls keep their atomic behavior. The release also [splits outgoing Welcomes by recipient](https://github.com/marmot-protocol/mdk/pull/4023). The stable engine includes an [opt-in experimental multi-ciphersuite feature](https://github.com/marmot-protocol/mdk/pull/4065), but the default production configuration still uses the classical [MLS](/en/topics/mls/) suite. [MarmotKit 0.22.0](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.22.0) for Swift and [marmotc 0.22.0](https://github.com/marmot-protocol/mdk/releases/tag/marmotc-v0.22.0) for C are matching stable releases. The [wn-agent 0.22.0 tag](https://github.com/marmot-protocol/mdk/releases/tag/wn-agent-v0.22.0) is marked prerelease on GitHub. Master merges on December 7 and 8 came after 0.22.0. They add [multi-suite KeyPackage slot and capability support](https://github.com/marmot-protocol/mdk/pull/4088), [multi-suite slot publication](https://github.com/marmot-protocol/mdk/pull/4105), [receiving external-tree Welcomes](https://github.com/marmot-protocol/mdk/pull/4125) and [hybrid backup recovery keys that preserve legacy restore](https://github.com/marmot-protocol/mdk/pull/4127). A December 8 master merge [improves resilience to transient local storage failures](https://github.com/marmot-protocol/mdk/pull/4136) during live delivery. It saves deliveries for retry so healthy chats can stay active, and it is not in the stable release. The [MarmotKit 0.23.0-rc.1](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.23.0-rc.1) tag is only a staging build, so don't assume it contains the December 8 changes. Later December 8–9 master merges [send oversized Welcomes using encrypted external ratchet-tree references](https://github.com/marmot-protocol/mdk/pull/4142), retaining inline delivery for legacy devices, and add [opt-in creator ciphersuite selection](https://github.com/marmot-protocol/mdk/pull/4146). The [group reinitialization engine](https://github.com/marmot-protocol/mdk/pull/4138) prepares for suite migration, which is not yet exposed as a user feature. [Pairing discovery retries incomplete relay reads](https://github.com/marmot-protocol/mdk/pull/4152), [large-group reopen work is staggered](https://github.com/marmot-protocol/mdk/pull/4143), [tagged media sends gain durable submission](https://github.com/marmot-protocol/mdk/pull/4114), and [outbound invitations support relay proof-of-work requirements](https://github.com/marmot-protocol/mdk/pull/4144). All are source changes after 0.22.0. A later [master merge](https://github.com/marmot-protocol/mdk/pull/4164) persists authenticated links between predecessor and successor groups during reinitialization, preserving migration state even after local retirement. This is also source-only.

### myco {#origami74-myco}

Peer-to-peer app-sharing system [Myco 0.14.0](https://github.com/Origami74/myco/releases/tag/v0.14.0), published December 3, replaces the Circle with neighborhoods. People can join by QR code or link, or tap via NFC. Neighborhood peers share apps and updates as well as posts. Old Circles do not migrate, so users must invite people again. Nearby connects phones within Bluetooth reach anonymously and supports [direct file sharing by scanning a code](https://njump.me/nevent1qqsf8dna0vddc04ysrl3v0d4yyg2um7f8qsa7l5w3zn0djkz629krtgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsthdwa5rs42euhnuz5xsrmmssr84hshwes7uj392vpeldj7z0zw3cr85man). It discards its state when the peers leave. [Napplet data connections can run through the mesh without internet](https://github.com/Origami74/myco/pull/194), including between linked peers through an intermediate phone. Granted [ContextVM](/en/topics/contextvm/) tools use an ephemeral per-window identity and require internet. [Missing preinstalled apps can be retrieved from nearby phones](https://github.com/Origami74/myco/pull/198). The [default app selection](https://github.com/Origami74/myco/pull/195) also adds Doodle Duo, Minesweeper and Bitchat. A later [source merge](https://github.com/Origami74/myco/pull/201) resumes ContextVM relay subscriptions when internet access returns after offline use. It follows the 0.14.0 tag. Another [source merge](https://github.com/Origami74/myco/pull/202) ensures that ContextVM messages are encrypted and adds a payment-mode fallback.

### Amethyst {#vitorpamplona-amethyst}

Multiplatform Nostr client [Amethyst v1.22.0](https://github.com/vitorpamplona/amethyst/releases/tag/v1.22.0), released December 7, adds [desktop login through a local Unix-socket signer](https://github.com/vitorpamplona/amethyst/pull/4983). Amethyst can also act as that signer, and there is a new amy CLI signer. The local-socket convention is still an open proposal. Users can [explicitly select their Cashu wallet to fund Lightning zaps](https://github.com/vitorpamplona/amethyst/pull/4902), and it is never chosen automatically as a payment source. Git repository discovery [honors an existing signed kind 10317 list of GRASP servers](https://github.com/vitorpamplona/amethyst/pull/5019) as the server selection; an empty list means none. [iOS parity work](https://github.com/vitorpamplona/amethyst/pull/5018) adds zap receipt validation, relay information checks, privacy locking and upload support. A [configurable timing filter](https://github.com/vitorpamplona/amethyst/pull/4990) hides unusually fast replies from accounts the user does not follow. [Version 1.22.1](https://github.com/vitorpamplona/amethyst/releases/tag/v1.22.1), also December 7, [publishes](https://github.com/vitorpamplona/amethyst/pull/5050) and [discovers](https://github.com/vitorpamplona/amethyst/pull/5051) app release events through the publisher's signed write-relay list as well as the required app distribution relays. It also adds a [local network permission prompt](https://github.com/vitorpamplona/amethyst/pull/5049) for when Android 17 blocks access to a LAN relay. The [assistant now runs on Android](https://github.com/vitorpamplona/amethyst/pull/5060) with the user's AI key and can use Claude Code or Codex on desktop. [Version 1.22.2](https://github.com/vitorpamplona/amethyst/releases/tag/v1.22.2) (December 9) fixes Linux startup on some CPUs, Tor getting stuck in the background, iOS memory pressure handling and missing data vending machine replies. The [assistant gains relay and Blossom tools](https://github.com/vitorpamplona/amethyst/pull/5081) with user approval for signing and publishing. A subsequent [source merge](https://github.com/vitorpamplona/amethyst/pull/5090) opens the custom zap amount dialog on long press.

### Lightning.Pub {#shocknet-lightning-pub}

Lightning node RPC server [Lightning.Pub v0.5.0](https://github.com/shocknet/Lightning.Pub/releases/tag/v0.5.0), released December 3, reports breaking protobuf changes compared with v0.0.41. It also adds thirteen new HTTP/Nostr RPCs for administration, on-chain operations, node settings and reporting. Operators must upgrade wallet RPC clients along with the server. The release requires Node.js 24.7.0 or newer and advises making an encrypted backup before upgrading. The December 4 [v0.5.1 follow-up](https://github.com/shocknet/Lightning.Pub/releases/tag/v0.5.1) fixes payment accounting and provider recovery and explicitly changes no RPC or protobuf surface.

## Tagged Releases

### noble-ciphers {#paulmillr-noble-ciphers}

JavaScript cryptography library [noble-ciphers 2.5.0](https://github.com/paulmillr/noble-ciphers/releases/tag/2.5.0) (December 8), used in [NIP-44](/en/topics/nip-44/) encrypted payload implementations, requires TypeScript 5.7 or newer and reports up to 3.4× faster XChaCha20-Poly1305 on 64-byte inputs. It also tightens buffer-safety checks. The maintainers' benchmark measures library operations, not end-to-end Nostr clients.

### Kithmoot {#forgesworn-kithmoot}

Kithmoot, the Nostr-coordinated conference client, adds [saved-room ringing](https://github.com/forgesworn/kithmoot/pull/995) in [0.1.208](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.208), [one room per node](https://github.com/forgesworn/kithmoot/pull/1002) in [0.1.209](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.209), and [a second opted-in watch](https://github.com/forgesworn/kithmoot/pull/1010) in [0.1.211](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.211). It keeps one signer connection per persona; watched nodes see IP and online status. Bells and messages stay off public relays. [0.1.214](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.214) and [0.1.225](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.225) improve [Nostr-address and identity lookup](https://github.com/forgesworn/kithmoot/pull/1018). [0.1.216](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.216) explains failed invitation discovery; [0.1.221](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.221) retries only unconfirmed encrypted copies; [0.1.231](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.231) improves direct retries; and [0.1.233](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.233) [speeds standby-relay fallback](https://github.com/forgesworn/kithmoot/pull/1068). Other releases add [screen-sharing masks (0.1.213)](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.213), [call mixing and moderation](https://github.com/forgesworn/kithmoot/pull/1020) ([0.1.215](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.215)), [relay-path diagnostics (0.1.222)](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.222) and [invitation-retrieval retries (0.1.230)](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.230). On the separate Android release train, [0.6.205](https://njump.me/nevent1qqsr58f3k0zk705uc3wmrnxxxn3enfhs56szm8jy65rvahsnnk96hkgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gqn37uf) restores background ringing, including node-hosted rooms, and [0.6.209](https://njump.me/nevent1qqs2q2xgpyp5nlrqxu79drtzjg24tqrfu7n7fplgxkpguayz0u9v29gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gk20qzu) restores ringing after saving the first room. [0.6.210](https://njump.me/nevent1qqsdljdavwz3drhl26egmvwenmy9e8h5ryv5wfs5gjx3l9n3dcf7arqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gkaurwq) adds Nostr-address lookup, and [0.6.215](https://njump.me/nevent1qqspsncy506u8lg4rt7ctaat9akwj4v6y3r7lagdj83epp3ahmdl9nsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0g58ygn6) distinguishes same-name private chats by npub. Desktop [0.1.236](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.236) adds moderated live audio and fixes duplicate call audio. [0.1.237](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.237) and [0.1.238](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.238) add privately synced chat groups and drag-and-drop organization. [0.1.239](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.239) adds incoming-audio diagnostics and Veil admission and polls. The first signed Linux Kithmoot Node [0.1.0-rc.1](https://github.com/forgesworn/kithmoot/releases/tag/node-v0.1.0-rc.1) is a self-hosting release candidate with optional proof of room eligibility; [rc.2](https://github.com/forgesworn/kithmoot/releases/tag/node-v0.1.0-rc.2) adds anonymous advisory yes/no polls with verifiable tallies for fixed groups of 2–16 keys. The node can still observe IP addresses and timing. Android [0.6.216](https://njump.me/nevent1qgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs2e0955wpmme524hp5n7qkxke8wr3s5znaegnpyls26v2a79kstwq6ml2n7) and [0.6.217](https://njump.me/nevent1qgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs0u2np04efz9l9z6xyk9fxgq03jlcgasg5rv8kpe02dv3rx3c677s3n4pyp) add privately synced chat groups, including drag-and-drop and TalkBack actions. [0.6.220](https://njump.me/nevent1qgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsd48cccdugxtfq3de8nqwuuf7x8cqzuxl72wppcty8y6lg0xdn3gg5wp2r9) adds a dedicated stage for live-audio rooms with speaker and audience lists and stage moderation. [0.6.222](https://njump.me/nevent1qgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs0xautnp57etelstujgq7aslc2dg0zuqzc4aampjkcmuvh6kt36lqsn57eh) adds a mixer for individual microphone and shared-screen audio, with shared gain and mute synced across Android, web and desktop.

### nostr-idb {#hzrd149-nostr-idb}

IndexedDB Nostr storage library [nostr-idb 6.1.0](https://registry.npmjs.org/nostr-idb/6.1.0) was published December 4 ([versioning commit](https://github.com/hzrd149/nostr-idb/commit/a9dc1789efcbdff47665d210ce1762fca32f573a)). It [reads reconciliation inventories from index keys](https://github.com/hzrd149/nostr-idb/commit/ec3d9336134d932062f9384287a3515329c8c4b8). [6.2.0](https://registry.npmjs.org/nostr-idb/6.2.0) ([versioning commit](https://github.com/hzrd149/nostr-idb/commit/eae0a24931a835b2bedba56c0f10303c4112587f)) adds [optional replaceable-event history](https://github.com/hzrd149/nostr-idb/commit/f31bd660552c9742766cc721a2e7ab1cb89ff33f) and [exact-ID deletion and lowest-ID timestamp tie ordering](https://github.com/hzrd149/nostr-idb/commit/f3ff13104b2fc1e9ac7e745c566d3a3acf918e8b). December 4 GitHub records for [6.0.0](https://github.com/hzrd149/nostr-idb/releases/tag/v6.0.0), [6.0.1](https://github.com/hzrd149/nostr-idb/releases/tag/v6.0.1) and older tags are historical, not new publications ([npm history](https://registry.npmjs.org/nostr-idb)).

### Haps {#mmalmi-haps}

Haps, the Nostr-keyed app publisher and installer, shipped desktop bundles with pinned helper checksums in [0.1.30](https://github.com/mmalmi/haps/releases/tag/v0.1.30) and [0.1.32](https://github.com/mmalmi/haps/releases/tag/v0.1.32). The 0.1.30 source [preserves signed listing metadata](https://github.com/mmalmi/haps/commit/259acb77965224fd0a41d011ac98a6c332f8bcb1). Subsequent source [renames Hapstore to Iris App Store](https://github.com/mmalmi/haps/commit/a8a98da85ec41b5988880c87715255b117081cc1), [shows signed images](https://github.com/mmalmi/haps/commit/f2944f793affe440fa4b72bcb5b10d01e20cc36e), adds [social-graph follower information to the web catalog](https://github.com/mmalmi/haps/commit/36944311403d0f0ca78ea2474c2cbf4b0dfc70c5) and [publisher badges and pages to native clients](https://github.com/mmalmi/haps/commit/2aed924cfdf076f2308772256a79a0b90986283d). [Bare package lookup](https://github.com/mmalmi/haps/pull/3) selects each publisher's latest stable native release. The separate [Iris App Store Android 0.1.4 signed release](https://njump.me/nevent1qqs84alftyd0qaqehvf40grg4rwc3lj4mkf8x8u0gq4pj5f0hlu5mpsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsrxme3ja3k2lttpej6tdv8vuv73jxumnunj6zjhec7uf4hxd5t9xcvs47yh) (Dec 7) adds multi-relay discovery, [FIPS](/en/topics/fips/) peer mesh, verified self-updates and social-graph Browse ranking, after the Haps desktop 0.1.32 release. The [later Dec 7 Android source update](https://github.com/mmalmi/haps/commit/491900239875545688ff46f21fde1d917543e843) also includes market discovery.

### bray {#forgesworn-bray}

Nostr MCP server [Bray 3.15.7](https://github.com/forgesworn/bray/releases/tag/v3.15.7) (December 5) [resolves Nostr addresses consistently across recipient tools](https://github.com/forgesworn/bray/pull/188). It requires the recipient name for lookups and keeps ordinary names as entered. [Bray 3.15.6](https://github.com/forgesworn/bray/releases/tag/v3.15.6) [follows the Nostr DNS identity document rule against redirects](https://github.com/forgesworn/bray/pull/187). [Bray 3.15.5](https://github.com/forgesworn/bray/releases/tag/v3.15.5) [improves URL validation in relay and fetch tools](https://github.com/forgesworn/bray/pull/186). The release notes for all three versions report reproducible builds across two independent runners.

### Bitcredit E-Bills {#bitcreditprotocol-bitcredit-core}

Electronic bills-of-exchange application [Bitcredit Core 0.6.2](https://github.com/BitcreditProtocol/Bitcredit-Core/releases/tag/v0.6.2), released December 7, adds a NostrConsumer API that catches up on recent private events more regularly. It also syncs better when invitations arrive before their related events have propagated across relays. The [merged recovery change](https://github.com/BitcreditProtocol/Bitcredit-Core/pull/1109) adds a bounded delayed retry before returning to normal periodic recovery. The release also updates dependencies and mint error parsing. [Bitcredit Core 0.6.3](https://github.com/BitcreditProtocol/Bitcredit-Core/releases/tag/v0.6.3), released December 9, adds a shared versioned block codec that reads legacy data and defers structurally valid blocks with unsupported versions for another attempt after an update. A subsequent [source merge](https://github.com/BitcreditProtocol/Bitcredit-Core/pull/1115) introduces shared monetary types and v2 bill payload definitions while preserving legacy types. The new payloads are not yet used.

### Milk Market {#shopstr-eng-milk-market}

Nostr food marketplace Milk Market merged mobile [batching of seller order status requests](https://github.com/shopstr-eng/self-sown/pull/40), with each batch signed separately. It also merged [on-demand loading of older orders](https://github.com/shopstr-eng/self-sown/pull/41) in groups of 100 messages. December 3 source [adds a Nostr context provider and updates data services](https://github.com/shopstr-eng/self-sown/commit/eb04dc0ee74e3f1cd08de49a5f63c1cc044b1778). The [versioning commit](https://github.com/shopstr-eng/self-sown/commit/354c99499073ca2b91e8ee6079d8f5b4e48fdaba) identifies mobile 1.2.0. The December 7 [mobile 1.2.0 GitHub release](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.2.0) contains a signed Android APK and a Google Play AAB. The release treats store publication and device testing as separate steps. The older-order feature requires updating the API first.

### Monostr {#schmidt1024-monostr}

Nostr client [Monostr 0.47.0](https://github.com/schmidt1024/monostr/releases/tag/v0.47.0) (December 7) lets users draft and publish articles with titles, cover images and previews. It also adds highlights in the following feed and quoting selected article text in a note. [Monostr 0.46.0](https://github.com/schmidt1024/monostr/releases/tag/v0.46.0) filters unfollowed accounts by muted words and adds private account or note reports and expiring notes. Media and reposts also have richer displays. [Monostr 0.45.0](https://github.com/schmidt1024/monostr/releases/tag/v0.45.0) adds Android sharing into a new note and keeps shared media on the device until the user explicitly uploads it. [Monostr 0.48.0](https://github.com/schmidt1024/monostr/releases/tag/v0.48.0) (December 8) adds reply, mention and quote notifications from followed accounts, hiding sender and message text unless enabled. It searches bookmarks locally by text or author and supports replies to comments under a note.

### Alby Hub {#getalby-hub}

Self-custodial Lightning node [Alby Hub 1.24.9](https://github.com/getAlby/hub/releases/tag/v1.24.9) was published December 2 at 15:52 UTC. Its changelog includes rejection of expired [NWC](/en/topics/nip-47/) requests and separate hold-invoice permissions, which Compass #51 covered when they were source-only. Two later master merges, not included in 1.24.9, validate payment hashes when NWC hold invoices are [created](https://github.com/getAlby/hub/pull/2781) and [cancelled](https://github.com/getAlby/hub/pull/2767). Creation normalizes the hash and refuses one that already exists. Cancellation refuses an empty hash and reports lookup errors. An additional December 9 [master merge](https://github.com/getAlby/hub/pull/2780) leaves 2% of the provider's maximum swap-out amount available for fees; the swap-in limit is unchanged. It is not part of 1.24.9. A later [Linux packaging merge](https://github.com/getAlby/hub/pull/2785) consolidates desktop archives on WebKitGTK 4.1 and sets Ubuntu 24.04 as the minimum supported Ubuntu release. No new tag was collected. A further [payment validation merge](https://github.com/getAlby/hub/pull/2787) compares wallet budgets in millisatoshis and rounds outgoing payment displays up to the next whole satoshi. Balances and received amounts still round down.

### Cordn coordinator and ad-hoc CVM {#cordn-msg-cordn}

[Cordn](/en/topics/cordn/), the coordinator-assisted [MLS](/en/topics/mls/) messenger, merged [coordinator key-package search](https://github.com/Cordn-msg/cordn/pull/16) on December 3. On December 7 it merged [bounded, newest-first key-package pages](https://github.com/Cordn-msg/cordn/pull/17) with descending continuation bounds, while keeping the legacy ordering for unbounded responses. December 2 coordinator source improves [single-group backlog replay](https://github.com/Cordn-msg/cordn/commit/ca0a9d7c1970c369d0af324947895676d0b999b5). It also [bounds subscriber queues and safely orders key-package replacement](https://github.com/Cordn-msg/cordn/commit/561ac179281ea669431847ce8322a239d85c15d2). The December 3 [versioning commit](https://github.com/Cordn-msg/cordn/commit/e9fe43ac195baf7b532734683f7536e5cfcfad67) lists core 0.8.0, CLI 0.12.0, and coordinator and server 0.6.1. The [npm registry](https://registry.npmjs.org/@cordn%2Fcore) confirms core 0.8.0 was published December 3 at 09:31 UTC. The later paging merge is not part of that core publication. The separate Rust coordinator [cordn-rs v0.6.2](https://github.com/Cordn-msg/cordn-rs/releases/tag/v0.6.2) reports parity with the TypeScript 0.6.2 coordinator; [v0.6.2-rs.1](https://github.com/Cordn-msg/cordn-rs/releases/tag/v0.6.2-rs.1) updates [ContextVM](/en/topics/contextvm/) SDK to 0.3.0. Browser-based MLS coordinator CAHMLS merged [bounded coordinator reads](https://github.com/sandwichfarm/CAHMLS/pull/21) on December 5. Current clients follow the returned continuations for KeyPackages, Welcomes, join requests and messages. Older clients that leave out the limit still get complete responses. It also [adopts Cordn Web's checksummed group-reference format](https://github.com/sandwichfarm/CAHMLS/pull/22), which holds the group ID, an optional coordinator key and relay hints. Initially merged to `feat/cordn-pagination`, integrated into `master` via the linked merge ([integration commit](https://github.com/sandwichfarm/CAHMLS/commit/741423241962e45305a3a807edfcc099a7a7bc12)). Recipients can open the reference directly or paste or scan it. Existing room URLs keep working. This is source only; no release was collected. A December 8 [versioning commit](https://github.com/Cordn-msg/cordn/commit/d4f50a14a2d81b50a40f41aec11d474d37da7127) lists coordinator 0.6.2 and server 0.6.3; package publication remains unconfirmed. On December 9, the [Cordn Coordinator Android 0.6.0 release](https://njump.me/nevent1qqsgpkkzpgylej8p2pqhp7ka6vejlh739wdl25h9udu5f4q2u56clrgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsv83kehvu9lkp8eld5tkfn585veu5st03sgec4rm2ludt2zzjjt6gxx5d4l) packages the separate Rust coordinator 0.6.3. Its [signed app listing](https://njump.me/nevent1qqsw8f93ysgh49pw89rv6zkr6tzpxulzrp66p4l4m6rlesh6n6mx8dcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsv83kehvu9lkp8eld5tkfn585veu5st03sgec4rm2ludt2zzjjt6g9v80d3) describes a self-hosted Android foreground service for MLS KeyPackages, Welcomes, join requests and ordered group-message delivery over Nostr. The listing says Android Keystore protects the coordinator identity. Device operation is unverified.

### Kryfo {#gnosiworks-kryfo}

Tor/Nostr messenger [Kryfo 0.6.4](https://github.com/GnosiWorks/Kryfo/releases/tag/v0.6.4), published after last issue's cutoff, adds optional light inbox cover traffic, linked-computer self-note sync including files, @name lookup and optional local screenshot and AI-reading restrictions. Private mode uses project servers with public-relay fallback, prioritizing open chats over a fixed connection set. Windows and Linux gain one-click updates verified by signed checksums and offline app distribution; the Windows installer remains an unsigned beta. Play/F-Droid rollout is unverified.

### Applesauce {#hzrd149-applesauce}

The Nostr TypeScript toolkit’s December 4 [applesauce-extra 7.5.0 release](https://github.com/hzrd149/applesauce/releases/tag/applesauce-extra%407.5.0) adds [Kehto host permission planning](https://github.com/hzrd149/applesauce/commit/812015587ec3d675e67ff44b6b564f101b029593) for relay reads, publishes, list changes, counts and uploads. It [checks resource origins before fetching](https://github.com/hzrd149/applesauce/commit/7d69feff3fdfc6705f3b93eae05841cb3ca2b7f7), and embedded [napplets](/en/topics/nip-5d/) can act within the [permissions their host grants](https://github.com/hzrd149/applesauce/commit/4ab40364505d792c376eadce08f434c6a73462e9). December 7 source adds a [PasskeySigner and binds ExtensionSigner to a single public key](https://github.com/hzrd149/applesauce/commit/2ec648c45b92f228d3d2001bcfeea6fb15b82c92). This commit is newer than the release and has not been shown to be published. The new [applesauce-concord repository](https://github.com/hzrd149/applesauce-concord) implements encrypted Discord-style communities on Nostr. Dec 2 source adds [role mentions](https://github.com/hzrd149/applesauce-concord/commit/5c4a5390b044c72cb1197435cb08efcdd621effd), [forum-thread commands](https://github.com/hzrd149/applesauce-concord/commit/225f42b6a0b3631c1aa27d9b77dafdb8f20f440c) and [standalone CLI builds](https://github.com/hzrd149/applesauce-concord/commit/c2eb843532118f766fd65cfc419a1edea840b94e); the latest [JSR package](https://jsr.io/@applesauce/concord/meta.json) predates this work.

### nostr-pubsub {#mmalmi-nostr-pubsub}

Relay connection library [nostr-pubsub TypeScript 0.5.46](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.46) lets apps opt in to publishing to their own signed write-relay list. [Version 0.5.47](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.47) provides a WebAssembly event verifier that falls back transparently when needed. [Version 0.5.50](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.50) replaces the nostr-tools pool with the project's own RelayPool and exports a compiled filter matcher. The December 7 releases, [version 0.5.53](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.53) and [version 0.5.54](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.54), fix delivery of gift-wrapped messages after a reconnect and share dead-relay backoff across isolated runtimes.

### FIPS TypeScript and TCP libraries {#mmalmi-fips-tcp}

[FIPS](/en/topics/fips/) mesh transport library [fips-tcp-ts 0.2.7](https://github.com/mmalmi/fips-tcp/releases/tag/fips-tcp-ts-v0.2.7), [fips-tcp-ts 0.2.8](https://github.com/mmalmi/fips-tcp/releases/tag/fips-tcp-ts-v0.2.8) and [fips-tcp-ts 0.2.9](https://github.com/mmalmi/fips-tcp/releases/tag/fips-tcp-ts-v0.2.9) shipped December 4 and 5. The transport uses segmented send and receive queues and improves TCP throughput. It isolates each peer's send queue so one slow peer does not stall the others, and it passes datagram errors back to the affected peer. The 0.2.7 release reports 97 TypeScript tests plus Rust interoperability checks in both directions. The throughput claim applies to loopback only. Browser mesh runtime [FIPS TypeScript runtime v0.0.69](https://github.com/mmalmi/fips-ts/releases/tag/runtime-v0.0.69) (December 3) improves routing with many peers, validation of Nostr discovery adverts, WebRTC replay retention and handling of authenticated routes. [Runtime v0.0.70](https://github.com/mmalmi/fips-ts/releases/tag/runtime-v0.0.70) (December 5) speeds up encryption with WebAssembly SIMD and falls back to JavaScript automatically where SIMD is unavailable. The maintainer reports a 4.19× improvement over the forced fallback in the stated Chromium benchmark. That is not a measure of end-user throughput. [Runtime 0.0.71](https://github.com/mmalmi/fips-ts/releases/tag/runtime-v0.0.71) reduces the combined published runtime archives by 58%; the maintainer reports 22–24% less data-plane CPU per GB in two- and three-node Node.js benchmarks. [Runtime 0.0.72](https://github.com/mmalmi/fips-ts/releases/tag/runtime-v0.0.72) retains those improvements and restores a public key-derivation helper used by Iris calls. The separate [FIPS TCP dependency update](https://github.com/mmalmi/fips-tcp/commit/94abc4f73100cc022fe2842437606c1b5ba5fb87) adopts 0.0.72 in source.

### ngit {#danconwaydev-ngit-cli}

Git-over-Nostr CLI [ngit 3.3.0](https://github.com/DanConwayDev/ngit-cli/releases/tag/v3.3.0), released December 5, adds experimental grasp:// remotes. They use the Grasp HTTP endpoints that repositories advertise and Git-backed proposal branches. Ordinary mirrors and patch proposal workflows stay on nostr://. ngit can watch CI status for a commit or PR. It now follows the revised draft for explicit local-socket account login, so existing socket users must log in again. Error handling for remote signing when publishing manifests also improves.

### Citrine {#greenart7c3-citrine}

[Citrine 3.4.0-pre1](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.0-pre1), published December 4, is a prerelease of the Android personal relay. It strengthens relay authentication and access controls for private events across stored queries, counts, synchronization and live updates. Group invite and moderation handling also improve, event storage and outbound forwarding, Nsite and [Blossom](/en/topics/blossom/) verification, and Tor networking. The prerelease removes Android ContentProvider support. This is a prerelease, not stable 3.4.0. A later source commit [speeds up nsite discovery and scrolling](https://github.com/greenart7c3/Citrine/commit/a180f74010f8a1ed622edb8e37e91d6bf277fa9a). It postdates 3.4.0-pre1.

### Routstrd {#routstr-routstrd}

Routstrd, the client daemon for Nostr-based AI inference, [tagged 0.6.0](https://github.com/Routstr/routstrd/releases/tag/v0.6.0) on December 6. The tag contains [routing policy for Enclava trusted execution environments](https://github.com/Routstr/routstrd/commit/47f587fdd6de1f30a0ba7bf95aaa159e3730aa02), [identity-only pins for signed node listings](https://github.com/Routstr/routstrd/commit/39cd3a30e47ef8c546899708c79f3304ac191d7f) and a [local model-path whitelist](https://github.com/Routstr/routstrd/commit/dfdcd73c00582534417d6de033b90763d2017dad). [Automatic model-path selection](https://github.com/Routstr/routstrd/commit/40e618f007824b336b591e3f64bb3112d82d838b) is enabled by default. The tag contains these commits, but that does not independently certify attestation. A December 7 [follow-up adjusts client attribution for Nostr-authenticated image requests and limits image downloads](https://github.com/Routstr/routstrd/commit/3ee56760c0aa2d75270bfe6b7898251e9cce99c3), source progress after 0.6.0. [Routstrd 0.6.1](https://github.com/Routstr/routstrd/releases/tag/v0.6.1), tagged December 8, follows source changes for [CLI image-model prompts](https://github.com/Routstr/routstrd/commit/d9027ccad684e49d17937d40c45dcaf82e3d2430) and [revisiting unresolved provider top-ups](https://github.com/Routstr/routstrd/commit/e27b79e93f14d21f37cc6bac89079c834d77fecd). The release notes provide a comparison link without enumerating changes.

### Nostur {#nostur-com-nostur-ios-public}

iOS and macOS Nostr client [Nostur v1.36.1](https://github.com/nostur-com/nostur-ios-public/releases/tag/564), tagged December 5, adds optional proof of work to posts, reactions, chat, reposts, votes and DMs. Relay Autopilot is on by default, and legacy relay settings have their own editor. The release improves unread navigation and feed position, syncs reading progress and notification badges across devices, and shows notification counts on account avatars. Year in Review is listed as available starting December 11, not on the tag date. App Store delivery is unverified.

### Bitchat {#permissionlesstech-bitchat}

Bluetooth/Nostr messenger Bitchat's iOS and macOS [2.1.2](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.2) favors reachable mesh peers over relays and replays missed group-key rotations; [2.1.3](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.3) improves relay recovery, preserves chats across transport switches and publishes offline feed posts when an uplink returns. Later main merges [extend gift-wrapped inbox sync](https://github.com/permissionlesstech/bitchat/pull/2301), [separate delivery/receipt state by identity](https://github.com/permissionlesstech/bitchat/pull/2388) and [send pending relay deliveries when the Mac wakes or app regains focus](https://github.com/permissionlesstech/bitchat/pull/2358); not documented as part of 2.1.3. Version 2.1.3 also restores the iOS app-switcher privacy cover by default. Two December 9 main merges [correct Nostr DM delivery status, media delivery and offline push handling](https://github.com/permissionlesstech/bitchat/pull/2448) and [fix iOS crashes in push-to-talk, image export and share imports](https://github.com/permissionlesstech/bitchat/pull/2458). Neither is confirmed in a tagged build.

### ehagaki {#lokuyow-ehagaki}

Nostr web client [eHagaki v1.35.0](https://github.com/Lokuyow/ehagaki/releases/tag/v1.35.0) (December 6) lets users of the web and PWA versions [authenticate to relays with Nosskey](https://github.com/Lokuyow/ehagaki/pull/636). Users can choose [encrypted, unencrypted or nonpersistent storage for their secret key](https://github.com/Lokuyow/ehagaki/pull/624). Passkeys protect and authorize access to stored keys in compatible WebAuthn environments. Separate tabs can use different accounts. The client [automatically refreshes profile, relay, follow and emoji lists](https://github.com/Lokuyow/ehagaki/pull/640) on startup or return after at least 12 hours. It also loads more post history from relays while the user scrolls. After v1.35.0, main gained [audio-file upload and posting](https://github.com/Lokuyow/ehagaki/pull/669). Two later main merges add [NIP-57 zap sending](https://github.com/Lokuyow/ehagaki/pull/676) through Lightning invoices and WebLN. Nostr Wallet Connect payments are pending. The second merge adds [zap notifications and receipt views](https://github.com/Lokuyow/ehagaki/pull/677) showing senders, amounts and comments. Receipt validation checks the signer when LNURL metadata is available. Older receipts may disappear after a wallet change.

### iris-kit {#mmalmi-iris-kit}

The shared Iris app toolkit’s [runtime v0.2.25](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.25) (December 6) turns on shared login by default across Iris web app origins, with encryption and decryption handled through the signer bridge. [Runtime v0.2.31](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.31) releases @iris/identity 0.6.0. It offers shared login with a local key, a remote signer or a browser extension, global sign-out that keeps keys, and multi-account selection for each app. [Runtime v0.2.24](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.24) introduces @iris/nostr-content 0.1.0. It provides shared helpers for event references, mentions, media metadata, custom emoji and content tokenization. Iris Client, the social feed, enables [shared login.iris.to sign-in by default](https://github.com/irislib/iris-client/commit/3f3eb7a5) and [npub and nprofile @mentions](https://github.com/irislib/iris-client/commit/fa3bbd79) in source. Discussion client Nostreddit adds [shared login](https://github.com/mmalmi/nostreddit/commit/4ad7ac2c) and [the same mentions](https://github.com/mmalmi/nostreddit/commit/610439ef). The Iris Meet calls app enables [shared login by default](https://github.com/irislib/meet/commit/df9cc418) on Dec 6 and [adopts a shared calls implementation](https://github.com/irislib/meet/commit/12b7f774) with better WebRTC recovery and mobile video layout on Dec 8.

### Sidecar {#dmnyc-sidecar}

Nostr publishing browser extension [Sidecar v1.20.0](https://github.com/dmnyc/sidecar/releases/tag/v1.20.0) (December 7) [lets users publish a profile and a chosen relay list during onboarding](https://github.com/dmnyc/sidecar/pull/771). Suggested open relays are spread across a starter pool. The extension [checks account relays periodically](https://github.com/dmnyc/sidecar/pull/773) and flags relays that have not answered in 12 hours. It also refreshes relay lists when other clients change them. The release [tightens signing confirmation for deletions, zap requests, logins and replaceable lists](https://github.com/dmnyc/sidecar/pull/764). Relay authentication can remain silent on previously connected sites. Draft images stay on the device until the post is published. December 9 source merges add [Memeify](https://github.com/dmnyc/sidecar/pull/785), a local caption, crop and rotate editor for staged images, [fix extra newlines in published notes](https://github.com/dmnyc/sidecar/pull/784) and [simplify Lightning payment errors](https://github.com/dmnyc/sidecar/pull/783). The [1.20.1 preparation PR](https://github.com/dmnyc/sidecar/pull/786) merged, but no tagged release was collected.

### nostr-social-graph {#mmalmi-nostr-social-graph}

Social graph library [nostr-social-graph v4.3.0](https://github.com/mmalmi/nostr-social-graph/releases/tag/v4.3.0) (December 8) tracks report and deletion events separately and adds follow-churn tracking to the graph server. It also adds a filter for bridge accounts that have a substantial share of follows in overmuted neighborhoods. The filter covers the Rust and TypeScript code and the graph.iris.to worker. [nostr-social-graph v4.3.1](https://github.com/mmalmi/nostr-social-graph/releases/tag/v4.3.1) refreshes the bundled snapshot from the signed v4.3.0 graph, so it includes report tracking and the new filtering. [Version 4.4.0](https://github.com/mmalmi/nostr-social-graph/releases/tag/v4.4.0) (December 8) defaults to personalized PageRank with propagation-policy filtering for Rust and TypeScript ranking, adds subgraph-build progress display and refreshes the graph snapshots. A later [source commit moves the graph.iris.to web app to a standalone repository](https://github.com/mmalmi/nostr-social-graph/commit/dc7f78ea5d9432420f7126938fce02e039bb4036). No new web deployment verified.

### fips2go {#fr34aky-fips2go}

[FIPS](/en/topics/fips/) Android app [fips2go 0.17.0](https://github.com/fr34aky/fips2go/releases/tag/v0.17.0) discovers and [verifies signed Nostr updates](https://github.com/fr34aky/fips2go/pull/148), [fetching from user-configured mesh mirrors](https://github.com/fr34aky/fips2go/pull/149) if GitHub and Zapstore's CDN fail. [0.18.0](https://github.com/fr34aky/fips2go/releases/tag/v0.18.0) adds [Share app](https://github.com/fr34aky/fips2go/pull/154), which passes the installed APK to Android's share sheet for offline delivery to a phone without fips2go. It also adds [reproducible pinned-container builds](https://github.com/fr34aky/fips2go/pull/155); the maintainer reports all four published APKs match rebuilds plus their signatures. A later main merge [adds the publisher's mesh mirror by default](https://github.com/fr34aky/fips2go/pull/160); the two released versions have no default.

### Napplets web packages and Kehto {#napplet-web}

The [napplet](/en/topics/nip-5d/) web applet libraries’ December 6 [@napplet/core 0.46.0](https://github.com/napplet/web/releases/tag/%40napplet/core%400.46.0) and [@napplet/nap 0.45.1](https://github.com/napplet/web/releases/tag/%40napplet/nap%400.45.1) releases [align package behavior](https://github.com/napplet/web/pull/372) with the merged NAP-INC amendment. Limits now apply to each channel separately, and shell-internal command topics are removed from the inter-napplet topic constants. The INC wire format does not change. When the buffer of unclaimed handles is full, the binding closes only the newly arrived channel, preserving existing handles. [@napplet/vite-plugin 0.19.0](https://github.com/napplet/web/releases/tag/%40napplet/vite-plugin%400.19.0) can add manifest discovery topics as hashtag tags on Nostr events. A December 3 merge to the Kehto napplet host runtime [stops counting traffic on established inter-napplet channels against the shared permission budget](https://github.com/kehto/web/pull/549). Opening a channel still uses the budget. A December 7 change [aligns with the merged NAP-INC channel semantics](https://github.com/kehto/web/pull/555). An undeliverable message closes the affected channel with a reason. The runtime reports failure when targets are unavailable. Another merged change [lets Svelte 5 napplets mount under the runtime's Trusted Types restrictions](https://github.com/kehto/web/pull/557). No tagged Kehto release is in this inventory. As downstream adoption, noStrudel source [opens quoted napplets as cards](https://github.com/hzrd149/nostrudel/commit/80a277aecfb7ad7ebab909264308a15c5911c6a6) and [requests wallet permissions during Nostr Wallet Connect setup](https://github.com/hzrd149/nostrudel/commit/c42f6567728b7d200f14316e7d76c0ff51dd47b0). No release or deployment was recorded. The standalone [napplet CLI 0.17.0](https://github.com/napplet/web/releases/tag/%40napplet/cli%400.17.0) and [0.17.1](https://github.com/napplet/web/releases/tag/%40napplet/cli%400.17.1) were tagged December 8 after an [installation-aware updater merge](https://github.com/napplet/web/pull/375): standalone binaries verify and replace themselves, while package-manager installs receive reinstall guidance. The [app catalogue snapshot](https://github.com/napplet/web/pull/379) gains a weekly refresh job that retains valid records when a relay misses a query. The later [Kehto merge](https://github.com/kehto/web/pull/561) enables web applet isolation constraints by default, in line with the existing NIP-5D proposal. No corresponding Kehto tag was collected.

### nostr-vpn {#mmalmi-nostr-vpn}

Mesh VPN [Nostr VPN v4.1.24](https://github.com/mmalmi/nostr-vpn/releases/tag/v4.1.24) (December 2) updates [FIPS](/en/topics/fips/) and Nostr Pubsub for mesh routing, relay recovery and signed update verification. It also works better alongside the Linux system resolver and refreshes endpoints more reliably on macOS. [Nostr VPN v4.1.27](https://github.com/mmalmi/nostr-vpn/releases/tag/v4.1.27) (December 6) adds faster mesh and VPN packet paths and immediately promotes confirmed UDP roams. It reduces background wakeups on Android and iOS and lowers idle CPU and memory use on Linux.

### Backchat {#letdown2491-backchat}

Bitchat-compatible Linux client [Backchat v0.3.0](https://github.com/Letdown2491/backchat/releases/tag/v0.3.0) (December 8) updates its wire compatibility to Bitchat 2.2 and counts channels the same way phone clients do. The Linux client adds a location-based channel browser and saves favorite channels. Messages sent to remote channels carry the teleport tag. [Backchat v0.3.1](https://github.com/Letdown2491/backchat/releases/tag/v0.3.1) fixes chat rendering in the packaged app and adds x86-64 Debian, RPM, AppImage and Alpine packages.

### shockwallet {#shocknet-wallet2}

Lightning wallet [Shockwallet v0.3.0](https://github.com/shocknet/wallet2/releases/tag/v0.3.0) (December 3) updates bootstrap and source management and fixes Nostr handles. The change for [handling deprecated bootstrap keys in source and Nostr-client workflows](https://github.com/shocknet/wallet2/pull/650) was initially merged to `test`, then integrated into `main` ([test-to-main integration](https://github.com/shocknet/wallet2/pull/651)). A December 6 main-branch merge [improves Sanctum session refresh across browser tabs](https://github.com/shocknet/wallet2/pull/652) and fixes the ordering of steps when switching profiles. It is not established as part of v0.3.0.

### mls-kmp {#vitorpamplona-mls-kmp}

[MLS KMP v1.6.0](https://github.com/vitorpamplona/mls-kmp/releases/tag/v1.6.0) (December 7) brings the Kotlin [MLS](/en/topics/mls/) engine used by Amethyst to JavaScript and WebAssembly JS targets for browsers and Node.js. The [JavaScript and WebAssembly target PR](https://github.com/vitorpamplona/mls-kmp/pull/30) reports 278 MLS conformance tests passing on both the WebAssembly browser and Node targets. It also reports a passing cryptographic interop test in a JS browser. This is a library release and does not confirm that any app has adopted it.

### grain {#0ceanslim-grain}

Go relay [GRAIN v0.8.41](https://github.com/0ceanSlim/grain/releases/tag/v0.8.41) came out December 2, after the previous newsletter's cutoff. It restores Linux startup on older CPUs and distributions, including Debian 12 and Ubuntu 22.04, and fixes its Docker base image. The maintainer says operators who were not affected do not need this update.

### Hashtree {#mmalmi-hashtree}

Hashtree, the Nostr-linked content-addressed storage system, adds [NIP-50 catalog search](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.60) and [parallel event queries, indexed seeking and cancellation](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.62) to its TypeScript runtime. [CLI 0.5.13](https://github.com/mmalmi/hashtree/releases/tag/v0.5.13) adds issue/PR browsing and comments, [Blossom](/en/topics/blossom/) quotas and prepaid [Cashu](/en/topics/cashu/) leases; [0.5.17](https://github.com/mmalmi/hashtree/releases/tag/v0.5.17) adds repository metadata to [NIP-34](/en/topics/nip-34/) push announcements. [Runtime 0.5.75](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.75) upgrades relay pooling, event verification and filters; [CLI 0.5.20](https://github.com/mmalmi/hashtree/releases/tag/v0.5.20) improves index merging and mirror recovery. A later [single-binary nostr-index sync daemon](https://github.com/mmalmi/hashtree/commit/e106c477e1b57cc8234d89769f0e7f87ed3a9759) is source-only.

### mesh-llm {#michaelneale-mesh-llm}

Distributed AI inference system Mesh-LLM’s December 5 [v0.81.0-rc.2 prerelease](https://github.com/Mesh-LLM/mesh-llm/releases/tag/v0.81.0-rc.2) [checks that the mesh identifier in a discovered Nostr listing matches its signed invitation](https://github.com/Mesh-LLM/mesh-llm/pull/3267). Nodes now reject listings where the two disagree. The same fix appears in the December 3 [v0.81.0-rc.1 release candidate](https://github.com/Mesh-LLM/mesh-llm/releases/tag/v0.81.0-rc.1). No stable release is recorded.

### NoorNote {#77elements-noornote}

Nostr client [NoorNote 2.0](https://github.com/77elements/noornote/releases/tag/v2.0.0) replaces fixed features with workspaces; hiding features is intended to stop background relay traffic. It adds [NIP-22](/en/topics/nip-22/) reply threads on reactions, suspected-spam review and relay-list import consent. [2.0.1](https://github.com/77elements/noornote/releases/tag/v2.0.1) skips unavailable relays during QR login, [2.0.2](https://github.com/77elements/noornote/releases/tag/v2.0.2) adds up to three custom workspaces, [2.0.3](https://github.com/77elements/noornote/releases/tag/v2.0.3) and [2.0.4](https://github.com/77elements/noornote/releases/tag/v2.0.4) publish new-account lists, preserve local follow, mute and bookmark edits across background sync, and sync not-spam decisions. [2.0.5](https://github.com/77elements/noornote/releases/tag/v2.0.5) adds DM uploads, emoji and GIFs. [2.0.6](https://github.com/77elements/noornote/releases/tag/v2.0.6) checks for fewer than two write or DM inbox relays and suggests additional relays. The default-on beta reachability check runs every 30 minutes and suggests replacements after seven days of failure. Onboarding verifies relay reachability before finishing.

### Amber {#greenart7c3-amber}

Amber, the Nostr signer, adds large Android [NIP-55](/en/topics/nip-55/) request/reply streaming, bulk profile refresh, bunker-request deduplication and Windows Hello authentication in [7.0.0-pre7](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre7); [7.0.0-pre8](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre8) disables icon downloads optionally. Later unreleased merges [revise desktop Unix-socket login](https://github.com/greenart7c3/Amber/pull/803) under the draft convention, [proxy signing via a remote bunker](https://github.com/greenart7c3/Amber/pull/418) and [add parser fuzz tests/fixes](https://github.com/greenart7c3/Amber/pull/804). Both tags are prereleases. A later source commit [adds approve and deny actions to Android bunker notifications](https://github.com/greenart7c3/Amber/commit/c2655ac578cc0fc51dfb656a52c0772cd6c58bee). No new release recorded.

### NosTube {#flox1an-nostube}

Nostr video client [NosTube v0.2.100](https://github.com/flox1an/nostube/releases/tag/v0.2.100), released December 7 as desktop installers, [checks the extension account before signing](https://github.com/flox1an/nostube/commit/30e6905662dc92cbdabc37459307671c3f6107f5). It validates the returned signature and public key before publishing or authorizing an upload. A changed extension account requires another login. The video list now shows it is loading until relay queries finish.

### Brezn {#dabena-brezn}

Location-based social client [Brezn build 142](https://github.com/DaBena/Brezn/releases/tag/build-142) includes the December 6 [in-app geohash map](https://github.com/DaBena/Brezn/commit/d57493a743c5233cbc1a55015f5bfa8714d3f3ae). Users can pick a map cell manually without GPS. The app explains which data reaches the external map tile provider. Raw GPS coordinates are not included in Nostr event tags, but the selected geohash is still public.

### Satori {#letdown2491-satori-android}

The Nostr social client's [Android 1.5.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.5.0) (Dec 3) fetches messages and notifications incrementally and limits extra relay connections. The maintainer reports idle data use on Home fell from 325 to 55 MB per hour on one Pixel 9a. [Android 1.5.2](https://github.com/Letdown2491/satori-android/releases/tag/v1.5.2) restores notification backfill after restarting and adds whole-word mutes. [Android 1.6.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.6.0) (Dec 7) offers Tor before connecting during initial account setup and lets users message people outside their follows. It improves group-message recovery and wallet-response verification. The separate [desktop 0.16.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.16.0) (Dec 2) fills timeline gaps during refresh; [desktop 0.17.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.17.0) (Dec 7) aligns the Android and desktop interfaces and syncs muted threads. It shows pinned posts and verified [NIP-05](/en/topics/nip-05/) addresses.

### Peridot {#nogringo-peridot}

[Peridot 1.8.0](https://github.com/nogringo/peridot/releases/tag/v1.8.0) (Dec 7) adds Android background connectivity at boot to the cross-platform Nostr signer, optional biometric or device-lock protection for opening or copying keys, and password-encrypted backups of accounts, apps and rules. It handles nostrconnect links across platforms, follows remote signer relay changes and improves pending-request notifications. New apps require approval to replace sensitive lists or wallet settings; existing rules carry over and should be reviewed.

### Fire Wisp {#mptfire-wisp}

The Nostr client's [Android 1.3.8](https://github.com/mptfire/wisp/releases/tag/v1.3.8) (Dec 2) adds optional Bitcoin block-height tags to public events, related to the [block-height timestamp proposal](https://github.com/nostr-protocol/nips/pull/2568), not an adopted NIP. [Android 1.3.9](https://github.com/mptfire/wisp/releases/tag/v1.3.9) fixes Amber and bunker sign-in and reconnection; [Android 1.3.10](https://github.com/mptfire/wisp/releases/tag/v1.3.10) extends tagging to zap requests and improves live chat delivery and stale-stream filtering. [Android 1.3.11](https://github.com/mptfire/wisp/releases/tag/v1.3.11) excludes anonymous and private zaps from tagging. [Web source](https://github.com/mptfire/firewisp-web/blob/587a3b4e0cf0158f742be0c5a33832f9037833fa/README.md) on Dec 6 and 7 adds a [Blossom file browser](https://github.com/mptfire/firewisp-web/commit/5a184ad) across compose, live chat and DMs, [media server failover](https://github.com/mptfire/firewisp-web/commit/5360498ae050f64bd3ac5de89b1d42983a7198ac), and [WebRTC/WHEP playback with HLS fallback](https://github.com/mptfire/firewisp-web/commit/ab40b6e). The deployed web revision is unverified.

### Staircase {#opensauce-staircase}

The Cordn-based chat client's [0.1.50–0.1.52 changes](https://code.relay.tools/opensauce/staircase/-/compare/v0.1.49...v0.1.52) (Dec 3 to 6) page long chat catch-up on [Cordn](/en/topics/cordn/) 0.6.0 or newer and add privacy-conscious diagnostics across coordinators. [Version 0.1.51](https://code.relay.tools/opensauce/staircase/-/blob/v0.1.52/CHANGELOG.md) simplifies account key cleanup and fixes false account holds after restoring a backup. [Version 0.1.52](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.52) opens chats without waiting for unavailable coordinators, reduces startup relay queries, retains backoff across short lookups, reconnects when the network returns and separates Android screenshot blocking from app lock.

### nsite Gateway {#hzrd149-nsite-gateway}

The [nsite Gateway 3.9.0 release](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.9.0) (Dec 3) enables Brotli or gzip HTTP compression by default when serving compressible nsite files, as allowed by [NIP-5A](/en/topics/nip-5a/). Verified compressed copies are cached alongside originals, while range responses stay uncompressed.

### Iris Chat {#irislib-iris-chat-rs}

The Nostr Double Ratchet messenger's [native v2026.12.3](https://github.com/irislib/iris-chat-rs/releases/tag/v2026.12.3) adds Call Protocol v4 and Opus DTX to reduce bandwidth during silence. [Native v2026.12.6.1](https://github.com/irislib/iris-chat-rs/releases/tag/v2026.12.6.1) improves Wi-Fi and Bluetooth discovery and recovery while reducing background resource use. Web Iris Chat source adds [the same call changes](https://github.com/irislib/iris-chat/commit/4455c0db) on Dec 3 and [shared Iris Login signer support](https://github.com/irislib/iris-chat/commit/d2d83a15) on Dec 6.

### Equinox {#newrizen-equinox}

The Android Nostr client for films, series and anime adds custom Lightning zap amounts and [Nostr Wallet Connect](/en/topics/nip-47/) integration in [version 1.7.4](https://github.com/newrizen/equinox/commit/b53d05d714cf023a70b54b08723f16a0ffce8d46) and zap totals and donor lists in [version 1.7.5](https://github.com/newrizen/equinox/commit/485fea7bba82ce234de3ee7a2f1e0f0f0c990fd6). [Version 1.7.2](https://github.com/newrizen/equinox/commit/32109f333bfb6bd6116133f2e8c6da43788eed96) adds suggestion DMs over [NIP-17](/en/topics/nip-17/).

### Pages by Form* {#formstr-hq-nostr-docs}

Encrypted Nostr document editor Pages by Form* 1.1.0 adds page layouts and Word import/export, alongside PDF export. Large pages and imported documents or images now live in encrypted [Blossom](/en/topics/blossom/) files with references in Nostr events. Checks on live collaborator permissions are also stronger ([release announcement](https://njump.me/nevent1qqs0j27md5ypvu3gtxmuj5v28tfshay47wmjrtglgksg0w6lxpmm0lsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsqw0xcx664020ac2nzcfehxfea5rz4dfcqsa3l0u8zklegaf65l4ss8vn7g)).

### Camelus Maps {#camelus-hq-maps}

Friend-curated map app Camelus Maps published a signed Android 0.8.3 package after it merged its [Zapstore release setup](https://github.com/camelus-hq/maps/pull/19). The new distribution path is the main milestone ([signed release event](https://njump.me/nevent1qqsgfn2vmgfsvhtt0zpc45k9k85f4yvr2hnlaecq3c5axllu3hlga7cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgswtdvw9vuq7tzujdu0sgdaad7fcwmwrcaxcf39xh92qcrnstnyt3cckfs0u)). The listing describes friend reviews on Nostr and end-to-end-encrypted location sharing ([README](https://github.com/camelus-hq/maps/blob/83b434f4ec7f8a26becb06a9875378d2b3267ee3/README.md)). A [signed Android 0.9.0 release](https://njump.me/nevent1qqstzppzsacazzv4hra2s33kn5j78c3cfljs3lzdvp9fevhl8e9lzrqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgswtdvw9vuq7tzujdu0sgdaad7fcwmwrcaxcf39xh92qcrnstnyt3cclfjck) followed on December 9. Release notes are empty.

### Postilla {#isolabellart-postilla-android}

Android Nostr media and social client Postilla [2.0.25](https://njump.me/nevent1qqs0q8g04qdquqlrg9g67666z0pls7a6sh2s3728fzh278tgv64f4ccprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsg47tg83vxsayucw3xrg8qqmel20jtag92s8e37rcz045yulcvpjqg7pqze) builds a catalog of [Blossom](/en/topics/blossom/) references found in reachable public event history and can mirror or delete server copies. Automatic loading over cellular is off by default, and scans and mirroring require Wi-Fi ([v2.0.25](https://github.com/isolabellart/postilla-android/releases/tag/v2.0.25)). Earlier, 2.0.21 added local spam feedback and [NIP-56](/en/topics/nip-56/) reporting ([v2.0.21](https://github.com/isolabellart/postilla-android/releases/tag/v2.0.21)), and 2.0.18 added [NIP-49](/en/topics/nip-49/) encrypted backups ([v2.0.18](https://github.com/isolabellart/postilla-android/releases/tag/v2.0.18)). [2.0.26](https://njump.me/nevent1qgsg47tg83vxsayucw3xrg8qqmel20jtag92s8e37rcz045yulcvpjqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsqe62mp0dmyquxwdsnd703nc0r7yhudqjzfvnggjmw4ccqg3jnu4crwjjug) makes Nostr Wallet Connect backup recovery clearer by identifying the originating Nostr account, app when known, date, wallet relay and Lightning address when resolvable. The encrypted NIP-78 backup format stays compatible; connection secrets remain protected and existing backups are not republished. [Postilla 2.0.27](https://github.com/isolabellart/postilla-android/releases/tag/v2.0.27) fixes the compose button inset with Android’s three-button navigation.

### LibreTag {#jooray-libretag}

LibreTag [0.17.0](https://njump.me/nevent1qqsgncvexzatyxgvh9ml8xk8p4cdn9lfvgakv68czq6vw7uk5xsfanqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd4dkxqewy8xum47ctpu0ltgxxsfemeewpjkdyzk9ddfcg286s0ds4rf6lt) previews the incompatible LT3 tracker report and bridge format. Operators must update the tracker firmware, bridges and apps together; the Nostr event format stays the same. [0.17.1](https://njump.me/nevent1qgsd4dkxqewy8xum47ctpu0ltgxxsfemeewpjkdyzk9ddfcg286s0dsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs9k2n2tprxmqw8a7zx2zncup7pgt0g4efmrak2aewm79wc7upg4cca0zt6j) installs supported LoRa tracker firmware directly from Android over USB and recovers reports missed while the phone or computer sleeps. Existing firmware 0.11.0 and the Android/Python bridges from 0.17.0 remain compatible.

### Ambulando {#humansinstitute-ambulando-android}

NStack-based team and agent workspace Ambulando 0.9.118 adds Inbox captures that are saved locally, plus Chief of Staff options. Inbox needs a compatible NStack and a configured agent host ([0.9.118 release](https://njump.me/nevent1qqs0zglpsjj0du8ws0ehvy9h4meenua84pn3ep8jmeq3kjl4r4am63cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfgg2lg25kxdwg0l9eazq6pwak9wd8j4geuyyu7hua9mmpw6qlvgshdlaw0)); live operation has not been verified. In 0.9.128, workspace owners or managers approve NStack schema updates, which then go through checksum and readback checks ([v0.9.128](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.128)). A separate repository with the Ambulando CLI and operating skills landed December 8 and supports six agent harnesses ([ambulando-skills README](https://github.com/OtherStuffAI/ambulando-skills/blob/04a6b69ae267f51312fff5f7b8e804670c5b8de4/README.md)). [0.9.130](https://njump.me/nevent1qgsfgg2lg25kxdwg0l9eazq6pwak9wd8j4geuyyu7hua9mmpw6qlvgsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs97ps978ayny4lkqaulhl5gwt4u6dhz8jgylsm53u6e2wz5c0fvns43ssu5) stores Chief of Staff topic corrections in private NStack tables, replacing the old file snapshot. [0.9.131](https://njump.me/nevent1qgsfgg2lg25kxdwg0l9eazq6pwak9wd8j4geuyyu7hua9mmpw6qlvgsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqspustqu3svva9kevh9m0wa2qfgujhpml7g43syurn3pryjxyygs7ql7sacw) opens the last verified Daily Briefing offline. [0.9.132](https://njump.me/nevent1qgsfgg2lg25kxdwg0l9eazq6pwak9wd8j4geuyyu7hua9mmpw6qlvgsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsxn7v2fe96u48fe5flg3f4v3hcequgzsw8t2x59lsjdc5u2t4fzvq4gggwk) opens workspaces from a successful access check within the last week, refreshes access in the background and closes the workspace if access has been removed. Chief of Staff and Topics refresh incrementally.

### Nostr Navigator {#imattau-ncc-browser}

Nostr web browser Nostr Navigator [0.48.20](https://njump.me/nevent1qqs2ycxwlhxyx5c24gl4hwk58x0wevpp8nhu5mfp007cu8jjgjt5p3gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgstt56wahra37qua2j76dmmtgk4xnhff8awp3dt8whq54m25ar4e0cemhlny) can save a normal website, a Nostr site or an NCC site as an Android home-screen shortcut that opens in a full-screen webview. Offline PWA support is not included, and the Android app is still alpha ([v0.48.20](https://github.com/imattau/ncc-browser/releases/tag/v0.48.20)). An earlier release, 0.48.17, restored the White Noise background session ([versioning commit](https://github.com/imattau/ncc-browser/commit/43bad384243caeffa56a2eaa8e4269abb480f6a7)). The subsequent Android alpha 0.48.21 fixes downloads ([android-v0.48.21](https://github.com/imattau/ncc-browser/releases/tag/android-v0.48.21)).

### GitWorkshop {#gitworkshop}

Nostr Git collaboration client GitWorkshop [4.5.0](https://njump.me/nevent1qqswe62qlct558pw5u9f8qhh7rg2yka4hp9yr4erm3sr9y5jt7gac2gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vng26gpkl) adds expandable diff context and lets reviewers browse the exact revision under review. Proposals stay focused on changes relative to their target. In [4.5.1](https://njump.me/nevent1qqsgzwmct3nm6e9xa005eu8sgwu5vqx3gqmwxulq2n6hsmfp63gpassprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vng5m2nm9), checking issue and PR status takes fewer relay requests and cache reads; the maintainer reports a five-relay replay dropped from 12.2 to 3.6 seconds.

### Labradorite {#labradorite}

Phone client for remote coding agents Labradorite [0.19.0](https://njump.me/nevent1qqs826r6408uz8kfg2mc9ktnrk3xlmqysu8qfpwxeclcf20ha2hfkscprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxg82v26e) transfers files to the phone using ephemeral relay events, and [0.19.1](https://njump.me/nevent1qqsfl59jtrhk56k5kgx92tk4sy5znqplyxw2etzsnf0xwx0qfurn3pqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxgr4pf0c) adds integrity checks. [0.17.6](https://njump.me/nevent1qqsvyqk8qnxnrgg60k7rykrzdm3lw4n9hrun8m6tt023tcsmc3chg7sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxgkl2crk) handles private relay URLs more safely and [0.17.4](https://njump.me/nevent1qqstp357tz7t30w45xcthw9n8udapfgkcer7x447hweylp059qw53gsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxgvp8plv) strengthens authorization for paired-device messages. [0.20.0](https://njump.me/nevent1qgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsgwqkfuvj579jweqrg4vmupamv7u3etsqjw8guyz63nq096nuzxccmsxpdv) adds home-screen session search and filters by status and harness. [0.21.0](https://njump.me/nevent1qgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsguy5gt0dmefpr0wetpy8rnkezvy7x42cma4dkr524vjqpwk5sftgpk6ec0) adds default-harness selection and lets users select a harness and model in Recap.

### Nostrautica {#jooray-nostrautica}

Nostr conference and meetup app Nostrautica 0.18.8 moves event chat to MDK/MarmotKit 0.22, and the developer says chats open faster when relays are unavailable. On first launch it migrates the chat database, and downgrading afterward is not supported ([android-v0.18.8 release](https://github.com/jooray/nostrautica/releases/tag/android-v0.18.8), [release announcement](https://njump.me/nevent1qqsxds5e7e7ah0vl3lhzl22ahgsw8g8r4ll9hfmmtd09nnvkpvuhtysprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd4dkxqewy8xum47ctpu0ltgxxsfemeewpjkdyzk9ddfcg286s0dss4vz7m)).

### Emanator {#jooray-nostr-emanator}

Multi-account Nostr posting and response manager Emanator [1.6.0](https://njump.me/nevent1qqsg8ldwdr09t3jlflkdkl72lxwkzc5y7g00aejsn34c0smjmu0h3esprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd4dkxqewy8xum47ctpu0ltgxxsfemeewpjkdyzk9ddfcg286s0ds4camql) moves replies, mentions and quotes from people outside the user’s follow and trust network into a collapsed Unknown section. It counts follows across all configured accounts, flags likely spam and remembers when a user marks something as not spam ([android-v1.6.0 release](https://github.com/jooray/nostr-emanator/releases/tag/android-v1.6.0), [README](https://github.com/jooray/nostr-emanator/blob/cec2887ae30c1f3c5d6a716aae176455475ea202/README.md)).

### NOSTRAS {#nostras-app-nostras}

NOSTRAS released Android 1.0.0 on Zapstore on December 7 ([release event](https://njump.me/nevent1qqstzpzqtxm9z9r3c9dhfewe6xt80p6jdxwxdzf4uzgfqaka5n88adgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsqmgdpdxjwdpxskzkp5dcgw9t4uju083tv3f6prw0l0un6afkfpec04w0dh)). The [signed handler](https://njump.me/nevent1qqsfsr3zz0nadyqekvlpe947zu0px7lafwyw84hy7rgndgxsg6p5wqgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsqmgdpdxjwdpxskzkp5dcgw9t4uju083tv3f6prw0l0un6afkfpecjwswxj) describes community posting and voting, marketplace and job listings, paid AI tools and supported Nostr event kinds ([nostras.app](https://nostras.app)). The Android app wraps the [web client](https://app.nostras.app), which also runs in a browser.

### Wormstr {#negr087-worms}

Wormstr [1.0.0](https://njump.me/nevent1qqs9f0d5ys5ad7vsmwrszehqmagg0zdj8ux568mt2h09y6ymvr84z5qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszp55czrt2t7ftq3dduqhthtwfqdkhg8xxs6cqg9wy9dprdlj26tcn32rdx) brings the existing web artillery game to Android. Players can log in with a remote signer or play as guests; Android and web players share online games. [1.0.4](https://njump.me/nevent1qqs2e57q23daq0hqyjr37cd8rlsegc0aand8a7aayhsr2rk9xv2kxgsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszp55czrt2t7ftq3dduqhthtwfqdkhg8xxs6cqg9wy9dprdlj26tc2zs9ah) adds verified Zapstore updates and Nostr-backed custom maps. [1.0.7](https://github.com/Negr087/worms/releases/tag/v1.0.7) fixes game invitation and result-post links. [1.0.9](https://njump.me/nevent1qgszp55czrt2t7ftq3dduqhthtwfqdkhg8xxs6cqg9wy9dprdlj26tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs9p8mg039gzp0kdcesy5u5jxf0pa9gvuq9gc09qwl6kange6sly0sqy5mly) adds online four- or eight-player tournaments with optional sats prizes and clans, with a new online protocol requiring both peers to update. [1.0.11](https://njump.me/nevent1qgszp55czrt2t7ftq3dduqhthtwfqdkhg8xxs6cqg9wy9dprdlj26tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqswuypafyxq75st56d66yxlj03s8skxkwzlz5el79fc8ewrlnanhwgl553nd) shows clan members and lets players zap members with Lightning addresses.

### T-Post {#toddsmith456-t-post}

Nostr media and publishing toolkit T-Post [0.8.13](https://njump.me/nevent1qqsd7qu4m3c4d5lnlng3vleejnnqtjfgr33e8ajhrkvfzxwsd3mwhkcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsgu837lmm9pxu7l3znmq6ep9qtdej4wvratzuf6hms7nu9glxxuzgffllvk) adds media folders that skip duplicate [Blossom](/en/topics/blossom/) URLs. [0.8.14](https://njump.me/nevent1qqsfgtx9uh5sgxxvjttwgnr0h9dk2vj29lw9vj9p6s0ecn0cnwfnkqqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsgu837lmm9pxu7l3znmq6ep9qtdej4wvratzuf6hms7nu9glxxuzgxd062n) brings folders, queued publishing with retry, media attachments and encrypted bridge backup and restore to desktop and Alpine Linux builds.

### Nostr Vault {#btcforplebs-nostr-vault}

Android Nostr client Nostr Vault [3.3.1](https://nostrvault.app/docs/whats-new/) and [3.3.2](https://njump.me/nevent1qqsqsnj04rnrgyckdvp8hyylug89cmuxjghz8z3x6yutfgg4c0lanpqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxr0mepvsfftasxj2uncfk4nmpt0s0enpvh9d44na47mxwlcvtqcs0url48) add [NIP-29](/en/topics/nip-29/) group enrollment and admin, photos and voice rooms, [NIP-42](/en/topics/nip-42/) relay sign-in and outbox-based interactions. Version [3.3.3](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.3.3-b147) adds podcast publishing with a backup and export of each show's key, episode boosts and streaming sats. Later source adds opt-in nearby [FIPS](/en/topics/fips/) networking on [Apple devices](https://github.com/btcforplebs/nostr-vault/commit/f5dbc6783b12ce5ab633c08e3eab098e129fc492) and Android [Wi-Fi Direct](https://github.com/btcforplebs/nostr-vault/commit/b0c622d459bd906e94a4354dd352d1686ac0c963), [hotspot](https://github.com/btcforplebs/nostr-vault/commit/b76fd5fc66eb4f7105e5347c3a12b52224872053) and [BLE](https://github.com/btcforplebs/nostr-vault/commit/e24156e366a98577e716bb5bfac3249824daeeea). New “By person” feeds group followed authors’ recent posts on [Apple](https://github.com/btcforplebs/nostr-vault/commit/04f277f0f1b84152663a0fb66e27791609eaeb44), [Android](https://github.com/btcforplebs/nostr-vault/commit/687323babb40109fc0727cfe60f10df3128bfe09) and [web](https://github.com/btcforplebs/nostr-vault/commit/d38eed2b3ce0ecc3f55005846c4e3ff9d3fe9937). These are not a verified new release.

### Cladonia: Nostr Notifications {#nogringo-cladonia-app}

Nostr hosting notification companion Cladonia 0.5.0 added in-app hosting access review for operators ([v0.5.0 release](https://github.com/nogringo/cladonia-app/releases/tag/v0.5.0)). The 0.6.0 release added Windows and Linux notification clients, [NIP-17](/en/topics/nip-17/) deletion requests and [NIP-56](/en/topics/nip-56/) reporting ([v0.6.0 release](https://github.com/nogringo/cladonia-app/releases/tag/v0.6.0)). Release [0.7.0](https://njump.me/nevent1qqsfc6cyvxym0vp7a2ps5s2l4vpxt7kmtfpfuxv2u93qedy75f2gqmgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsty2cxkpgl653jje4fx39xxnv4ds7uxwnltmxu4k0dz8wugys20usgx0u7t) notifies eligible sponsors when someone they follow requests access ([v0.7.0 release](https://github.com/nogringo/cladonia-app/releases/tag/v0.7.0)).

### Bell {#bell}

Multi-account Android conversation reader Bell 0.21.0 applies Nostr mute lists to activity, conversations and notifications. Release 0.22.0 keeps local blocks when a public mute-list update fails or another relay list arrives, and lets users queue more blocks while signer approval is pending ([release announcement](https://njump.me/nevent1qqs9j09rw7c325tvmhw8vk9kvw9jq7jlz3jg3eqfsfx5vl3sr06k75cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfyuyeh663ehqd3zt6s8uet0dthrywzrm6z0huw8yfdmxsrgud3dsl0ka06), [release announcement](https://njump.me/nevent1qqsgq9rgtljja3gmtz7wlyma3vgmktuwqtysl8zp83kl5h0uth2rkwsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfyuyeh663ehqd3zt6s8uet0dthrywzrm6z0huw8yfdmxsrgud3dse6887v), [Bell repository](https://gitworkshop.dev/npub1jfcfn044rnwqmzyh4q0ejk76hwxguy8h5yl0cuwgjmkdqx3cmzmqm2sqyn/relay.ngit.dev/bell)).

### Allod {#allod}

The signed Allod 0.4.6 release announces an NWC-08 one-click connection flow ([release announcement](https://njump.me/nevent1qqs2vwv70ev2ch4qmk225tar2ssje8vp5mnq5kmmcya93yydezaeqvqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsdknewmny4wz5m4dl7y77cmftcteja8dnuszvt0zzj5ajxldf8zfseam0lh)). The app description says it uses [NWC](/en/topics/nip-47/) to control the user's own Allod Lightning node ([app listing](https://njump.me/nevent1qqsdmc2tf7lq9l0wph08auzy2rmpnycrktvpj0k94z0cf3ecytdtz0qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsdknewmny4wz5m4dl7y77cmftcteja8dnuszvt0zzj5ajxldf8zfsrkk6eg), [Allod repository](https://gitworkshop.dev/npub1md8jahxf2u9fh2mlufaa3kjhshn96wm8eqyck7y99fmyd76jwynq99sxe7/relay.ngit.dev/allod)).

### Noscat {#letdown2491-noscat-android}

Private device-mesh app Noscat’s Android release [0.9.1](https://njump.me/nevent1qqsxqwsls2hwhne7denkrmx3ukqmnv7tcpjqacuew605j63cg4hq8ysprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd4fqmakmgtyfk806yqlmg0juh38x9g0ksyjah0s3d9jzd3r65z5cjmjd7x) is the app's first Zapstore release and uses the same signing key as the earlier app ([Android v0.9.1 release](https://github.com/Letdown2491/noscat-android/releases/tag/v0.9.1)). Release 0.10.0 adds per-device access defaults, services shared on members' networks and ordered backup hosts for its private Marmot-managed mesh ([Android v0.10.0 release](https://github.com/Letdown2491/noscat-android/releases/tag/v0.10.0), [core v0.10.0 release](https://github.com/Letdown2491/noscat/releases/tag/v0.10.0)). Desktop Linux 0.10.0 adds an Access page with service suggestions, local network shares and backup hosts ([desktop v0.10.0 release](https://github.com/Letdown2491/noscat-desktop/releases/tag/v0.10.0)).

### Budabit {#budabit}

Nostr community collaboration client BudaBit Mobile 0.1.8 adds a repository Releases tab for Nostr-signed releases. It verifies release signatures and maintainer authority and links to Zapstore, APKs and desktop file details, but does not hash downloaded files itself. The signing key has changed from development builds, so those builds cannot be updated in place. Preserve data and funds before migrating ([release announcement](https://njump.me/nevent1qqstwxer4avn2q95s9w4kyucu3z3dgw5hnxktm8g87f9xnhxaarp3cqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsq4rkt5jrgcylpapxvtj6ccqkpl5ygpk095fd9q58wj6kc59nd0jq9c6r0l), [BudaBit Mobile repository](https://grasp.budabit.club/npub16p8v7varqwjes5hak6q7mz6pygqm4pwc6gve4mrned3xs8tz42gq7kfhdw/budabit-mobile.git)).

### Outlink {#hsoc-outlink}

Bitchat-compatible Android messenger Outlink 1.1.20 adds a public Location Notes screen for eight-character geohash areas ([v1.1.20 release](https://github.com/hsoc/outlink/releases/tag/v1.1.20)). In the tagged source, the screen reads and publishes kind 1 events with a location topic and a geohash tag, and checks event signatures when they arrive ([location notes source](https://github.com/hsoc/outlink/blob/v1.1.20/src/app/location-notes.tsx)). Public location channels need a network connection ([README](https://github.com/hsoc/outlink/blob/v1.1.20/README.md)).

### Roadstr {#roadstrapp-roadstr-app}

Nostr-enabled navigation app Roadstr 1.5.2 requires compatible MeshCore software for its local bridge API ([v1.5.2 release announcement](https://njump.me/nevent1qqsr7mrv0dnw7cjqgsszx3fgysnpws8nu6quz8pws0x3ehkv3up6stsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfs0qhwr7), [local bridge API](https://github.com/jooray/meshcore-local-api)). Release 1.5.0 fixes relay, Nostr wallet and offline report handling ([v1.5.0 release announcement](https://njump.me/nevent1qqszcn88wcawf673u4whssf0epdtcz7y36ep4mms80xs0m288f0epngprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfscvttzr)). The change affects bridge interoperability, not the Nostr wire format.

### Hopp {#hopp}

Podcast player Hopp 0.5.2, announced December 5, adds chapter-skip sync across devices and live chat rooms. The app description links an optional Nostr identity to encrypted synchronization between devices ([app listing](https://njump.me/nevent1qqsxhd0x7peytuq4x456ajqhcmmwvly29yrlj60leqfqaav5zjyn5fsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfhkuktgm40c3ndxd4427cl32mcrqlfr3ecn26etrdx7e0frepv8sd4uefd), [release announcement](https://njump.me/nevent1qqs0sdttgqv882qxjfh9mynpc467dtn0c62csmmdhr54335kafnstdgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfhkuktgm40c3ndxd4427cl32mcrqlfr3ecn26etrdx7e0frepv8szt3p4h)). [0.5.3](https://njump.me/nevent1qgsfhkuktgm40c3ndxd4427cl32mcrqlfr3ecn26etrdx7e0frepv8sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqs8fk3g27tdzpuy9n387gss7ugwwz6929m95504lx5djxuejd5ysas9897fs) downloads queued podcast episodes over Wi-Fi. It adds playlist shuffle and sorting and updates live chat messages and counters immediately.

### Mialuna {#lwb89dev-mialuna}

Nostr visual social client Mialuna 0.31.0 adds private story replies that quote the story. Release 0.32.0 sends story moon likes through [NIP-17](/en/topics/nip-17/) on both public and close-friends stories. Other Nostr clients receive a full-moon emoji ([release announcement](https://njump.me/nevent1qqs9edg80f4p7msygtkvn90a4v4ckq6ak0vusy97vqaa08c8ct9m25cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfsd5qrzj), [release announcement](https://njump.me/nevent1qqsyfw52ynwwkc9m3mw0ja33fl7mjrkwmax2mfu0dt0je6ntz4n9glcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfs9zq3ve)).

### Pollerama {#formstr-hq-nostr-polls}

Nostr social and polling client Pollerama 2.5.2 shows Mailstr mail in Messages, including subject, body and attachments, and adds a synced read watermark. Release 2.5.3 adds page reading and claim and source checking on Android, and keeps a Lightning mint quote across reloads ([release announcement](https://njump.me/nevent1qqsv9gskszt2jpe4c4d8staf8yw8seyrr94dzd6y3v44lqsj9jmv65sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsqw0xcx664020ac2nzcfehxfea5rz4dfcqsa3l0u8zklegaf65l4sm88n53), [release announcement](https://njump.me/nevent1qqspk70rjru39szd7tzvyte2sqp8w8dq5zd48m0jz2727f5qcc9kqegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsqw0xcx664020ac2nzcfehxfea5rz4dfcqsa3l0u8zklegaf65l4sszlkgq)).

### CustID {#custid}

Mobile Nostr identity vault CustID 1.1.3 warns when most relays listed in a user's [NIP-05](/en/topics/nip-05/) identification are missing from their [NIP-65](/en/topics/nip-65/) write list. It also rechecks temporary NIP-05 failures at intervals and separates unreachable results from rejected ones ([release announcement](https://njump.me/nevent1qqsq9f7026qd0k53m34xn393knradqk2vz0wa9vzd7dfgtq96rx4ygqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgst4xzdkg809agzwcy2qus0grfluve0kcwypd0dvre3dw3qgzqnr6gsdfef2), [CustID repository](https://gitlab.fbo.network/nostr/sistr/custr)).

### My Signet {#forgesworn-signet-app}

Signet identity and signing client My Signet 0.34.0 adds a preview of separate recovery words and encrypted credential backups to configured relays. Users can make backups while the app is unlocked even if Heartwood is offline. The release documents a restore procedure and warns that older encrypted copies may remain on relays ([v0.34.0 release](https://github.com/forgesworn/signet-app/releases/tag/v0.34.0), [release announcement](https://njump.me/nevent1qqswayrzkxm4xel863ysg0zrfw8ypskjp6pew8cmwgx2mfw6lffde4cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gjvdl0e)).

### SkateSpots {#skatespots}

Nostr skate map and crew app SkateSpots 1.7.137 through 1.7.149 add an opt-in Crew Mesh for routing [NIP-17](/en/topics/nip-17/) messages and media. Version 1.7.144 publishes v1 bridge metadata with a signed kind 30078 manifest and hints for [NIP-42](/en/topics/nip-42/) authentication, [NIP-11](/en/topics/nip-11/) relay information, [NIP-77](/en/topics/nip-77/) reconciliation and [Blossom](/en/topics/blossom/) media. Version 1.7.145 builds Android [FIPS](/en/topics/fips/) into the app and falls back to public relays. It has been validated on an emulator, while peer and probe work on physical devices is still pending. Bridge operators can still see connection metadata ([v1.7.144 release announcement](https://njump.me/nevent1qqsxtrd9xkpj88204hkn43n4x9zjc7c5h9w2pt04d6udxz3terwrsasprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszpe7f2dpeuehn3q4tjmlql25t5frdd7cjcqased8zm3rz8w9ukggcd2t0h), [release announcement](https://njump.me/nevent1qqsrxkynclg445rsk9qus6ze5lakaup54fgeahkz9tg86u74gvjcy8cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszpe7f2dpeuehn3q4tjmlql25t5frdd7cjcqased8zm3rz8w9ukgg89k5nd), [release announcement](https://njump.me/nevent1qqsrejxdxamv2ryuux8qxfkyjsy03gust2rtx6qjdlvxdpzl9g80yycprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszpe7f2dpeuehn3q4tjmlql25t5frdd7cjcqased8zm3rz8w9ukgguk6nml), [SkateSpots app listing](https://nostrhub.io/naddr1qvzqqqrhnypzqg88e9f588nx7wyz4wt0ura23w3yd4hmztqrkr95utwyvgachjepqyd8wumn8ghj7emfwsh8x6rpddjhxur9v9ex2tnyd9uj7qq22d4kzar92dcx7arnhyhdwn)).

### Iris Market {#irislib-iris-market}

Nostr marketplace Iris Market’s 0.1.5-alpha.1 prerelease publishes release artifacts for nine platforms ([v0.1.5-alpha.1 prerelease](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.1)) and version 0.1.5 of both Rust crates on crates.io ([iris-market crate](https://docs.rs/crate/iris-market/0.1.5), [iris-market-core crate](https://docs.rs/crate/iris-market-core/0.1.5)). According to the developer, the previous alpha shrank the Android arm64 artifact from 124.69 MB to 33.32 MB ([developer announcement](https://njump.me/nevent1qqsp79hjdy5uuhue8rc73q8nrhgrkqzy3ewf634wyqxmc47had230cgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsrxme3ja3k2lttpej6tdv8vuv73jxumnunj6zjhec7uf4hxd5t9xcuqd28k), [developer announcement](https://njump.me/nevent1qqsrhadq5znrxvhxxt3dxr88zcsg7w99ddlw4yyx3sjqu42zrrl8csqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsrxme3ja3k2lttpej6tdv8vuv73jxumnunj6zjhec7uf4hxd5t9xcleyk2y)). Nostr marketplace listings and encrypted messaging were already part of the app ([README](https://github.com/irislib/iris-market/blob/4f8ed80cb237da1998812a735b440d82b202dc2e/README.md)).

### Armada {#armada}

Encrypted community chat app Armada 0.69.18 loads the current channel first on slow connections and fetches earlier DMs from message relays in parallel. It also keeps saved settings and read marks when users sign in on another device. Release 0.69.17 rearranges the invite and nearby chat screens ([release announcement](https://njump.me/nevent1qqszgs64v34wmwcfrkd44qrj7tzmsj68ng5zjnknnkpjkuexvyv3jsgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs8sxs4yuz47axp7uprpugrs3sfkdz5379tdg9xe2n5qfvz070a4eg50v9dy), [release announcement](https://njump.me/nevent1qqsgn4u0yusj7tp85w9djuvpz6j8swxhcpalkjn3wd4ussnx4nvj7jcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs8sxs4yuz47axp7uprpugrs3sfkdz5379tdg9xe2n5qfvz070a4egrpu6cz)).

### Circolo 40 {#lwb89dev-circolo}

Circolo 40 0.2.0 adds Briscola chiamata for five players, with multiplayer tables over Nostr ([release announcement](https://njump.me/nevent1qqs8ganqpkyl3fzn4utkha9f9yyr4gdqc38z57xe9wp0vx8mglpdqeqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfsfchha5)). Later releases add offline Bluetooth tables ([v0.5.0 release](https://github.com/Lwb89dev/circolo/releases/tag/v0.5.0), [README](https://github.com/Lwb89dev/circolo/blob/035f5d7d3e4aa30b813965b1c2a78c0c422fa1ec/README.md)).

### Robosats {#robosats-robosats}

P2P bitcoin exchange RoboSats’ 0.8.9-alpha prerelease reconnects relays automatically and recovers subscriptions using replacement federation relays. It also fixes stale third-party [NIP-69](/en/topics/nip-69/) orders ([release announcement](https://njump.me/nevent1qqsrx8ql40pz0dy47u4kjd72smdukq2vexq33r0tx8lesqkvzzt4aggprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxg45ph8gx0vdrvtzta6xal7v86frx6jvstsnvhrlvtehmwwh4epqtvsfpf), [pull request 2919](https://github.com/RoboSats/robosats/pull/2919), [pull request 2943](https://github.com/RoboSats/robosats/pull/2943)).

### keyboard {#unsigned-labs-keyboard}

This project is not new; the repository dates from 2024. Unsigned Labs published separate [Linux v1.3.0](https://github.com/Unsigned-Labs/keyboard/releases/tag/linux-v1.3.0) and [Android v1.3.0](https://github.com/Unsigned-Labs/keyboard/releases/tag/android-v1.3.0) releases of its keyboard, which uses a Nostr-signed catalog of packs. The Linux release adds an egui GUI and Fcitx5 support; later source [improves compatibility with the Fcitx5 5.1.7 addon](https://github.com/Unsigned-Labs/keyboard/commit/7842dd4d9ab63fe555f1b11f782a29d0dcdce44e).

### Lab_show {#husseinalemara-lab-show}

Live broadcast tool [Lab show 3.2.3](https://github.com/HusseinALEmara/Lab_show/releases/tag/v3.2.3) improves how attendees are admitted, with [joining by request or without one](https://github.com/HusseinALEmara/Lab_show/commit/b0a76653ef22e4cf4738407ff06a95f293d535a1). The 3.2.x line adds public, Nostr-signed global links for finding broadcasts. Nostr handles only discovery, not media delivery ([README](https://github.com/HusseinALEmara/Lab_show/blob/b0a76653ef22e4cf4738407ff06a95f293d535a1/README.md)).

### Lava89 / Lava89lib {#lkjsxc-lava89}

[lava89 v0.4.126](https://github.com/lkjsxc/lava89/releases/tag/v0.4.126) gives the local-first tiled Nostr client its own app identity. Desktop data migrates on first start; Android users need the publisher’s transfer build to move existing data. The new [lava89lib](https://github.com/lkjsxc/lava89lib/commit/3acb5b03afd17dcdeb8eade88b33b7ee8817676c) wraps its Rust/Wasm engine and is [pinned to corrected v0.4.87 source](https://github.com/lkjsxc/lava89lib/commit/2fc60e137d1d3e9aff94d987b9e10ad86f77975f). Companion [nostr-benchmarks](https://github.com/lkjsxc/nostr-benchmarks/commit/a9270709788038832b1b37793edd66ae1390bab9) publishes browser benchmarks, not independently verified. The December 9 [0.4.144](https://github.com/lkjsxc/lava89/releases/tag/v0.4.144) tag retains the migration notes. [lava89lib 0.2.0](https://github.com/lkjsxc/lava89/releases/tag/lava89lib-v0.2.0) improves relay scheduling and retry backoff, reuses signature-verification tables and restores subscriptions after worker pauses. Source adds opt-in [on-device translation](https://github.com/lkjsxc/lava89/commit/abf801ce4522ba1881e46376a10a22b9d5c89ebe) and [worker restart without a page reload](https://github.com/lkjsxc/lava89/commit/48a56e2b1b224a51b9a6338769291fbf9ff5d14e).

### LetsAssist {#gezza-dev-letsassist}

[LetsAssist 1.0.0](https://github.com/gezza-dev/LetsAssist/releases/tag/v1.0.0) is the first official release of this remote assistance tool. According to the [README](https://github.com/gezza-dev/LetsAssist/blob/8f4ec5845ac17a79745fa78b6fccb433878a514a/README.md), it uses Nostr relays to set up connections, with MQTT as a fallback. Nostr does not carry the media or control traffic.

### marmot_flutter {#codeswot-marmot-flutter}

This Flutter bridge already existed; the repository dates from June. [marmot_flutter](https://github.com/codeswot/marmot_flutter/commit/187adbcc502f3f6b0603083b8a83155d2acbec91) updates its source version to 1.1.0 and wraps marmot-uniffi v0.21.0; package-registry publication is unverified. New [precompiled binaries](https://github.com/codeswot/marmot_flutter/releases/tag/precompiled_303a75f317dcf7302c710fadb2eec37f) are available, as documented in the [README](https://github.com/codeswot/marmot_flutter/blob/425f9dfe6cd34445fa6c2765990e33c20e67f10d/README.md).

### Omarchy Nostr Sync {#imattau-npack-omarchy-nostr-sync}

Omarchy Nostr Sync synchronizes desktop state in encrypted form over a private LAN relay, though the [npack README](https://github.com/imattau/npack-omarchy-nostr-sync/blob/82e2207ba1f04814894421620a0911be5a2e723c/README.md) notes that signed [NIP-34](/en/topics/nip-34/) folder announcements and ref state are plaintext. The two repositories cover the same app. The npack variant adds [folder auto-commit in 0.11.1](https://github.com/imattau/npack-omarchy-nostr-sync/commit/0c82f1da3f72cebff0ce377f418790a13307511c) and [opt-in AI commit descriptions in v0.11.5](https://github.com/imattau/npack-omarchy-nostr-sync/releases/tag/v0.11.5) ([commit](https://github.com/imattau/npack-omarchy-nostr-sync/commit/82e2207ba1f04814894421620a0911be5a2e723c)). The [companion repository](https://github.com/imattau/omarchy-nostr-sync/blob/89a3755c4081670f6e06e40f0778e974fbf9042d/README.md) adds [automatic pairing between desktops using the same npub](https://github.com/imattau/omarchy-nostr-sync/commit/73a08c35a0ef333e3ae9b9307f418681098bf6ee) and [skips conflicting packages during sync installs](https://github.com/imattau/omarchy-nostr-sync/commit/c60622b79ae5a83fa2795322d8ac25c6bebe5852).

### phantombot {#phantomyard-phantombot}

AI agent framework Phantombot’s release [v1.1.531](https://github.com/phantomyard/phantombot/releases/tag/v1.1.531) brings [card-first chats built from OpenUI cards](https://github.com/phantomyard/phantombot/commit/4945a8779e83a1bab245f7171fde03fa2bde61a0) to the Nostr channel used by Phantomchat. They build on OpenUI support that is optional and sits [behind an openui:1 capability gate](https://github.com/phantomyard/phantombot/commit/8a2b4d7fdbaf88ecd370c9bb12f96e3f157b3f39).

### post {#imattau-post}

Post, a desktop suite started in July, published [v0.2.0 as a prerelease](https://github.com/imattau/post/releases/tag/app-v0.2.0). It is an unsigned build covering email-style [NIP-17](/en/topics/nip-17/) messages, calendar, contacts and drive. The [README](https://github.com/imattau/post/blob/4ee08346ebb92d2220bfd7353c495569d51fc168/README.md) describes the suite; the prerelease notes say no auto-updater is configured for this build.

### shirasu {#ikuradon-shirasu}

Shirasu's [source](https://github.com/ikuradon/shirasu/commit/81c919769bec940f8e5abf8708b20a7b66547478) now includes area tags on posts containing Japanese maritime warnings and images. It also [skips corrupted stored warnings](https://github.com/ikuradon/shirasu/commit/f983621c59aa01bfe2e7a6a9b73e79c922e02924) without stopping other posts. Image-service builds were tagged through [images-v5-r11](https://github.com/ikuradon/shirasu/releases/tag/images-v5-r11). Deployment has not been confirmed.

### Torii {#letdown2491-torii}

[Torii 0.39.0](https://github.com/Letdown2491/torii/releases/tag/v0.39.0) rewrites this private outbox aggregation relay in Rust. Development began in July. The publisher says configuration is preserved and stored events migrate on first run. Migration requires roughly as much free disk space as the old event store occupies. [Torii 0.40.0](https://github.com/Letdown2491/torii/releases/tag/v0.40.0), released December 9, follows with security hardening and faster storage, query and delivery. The release notes report six resolved advisories.

### Umbra {#deymosh-umbra}

[Umbra 0.2.0](https://github.com/deymosh/umbra/releases/tag/v0.2.0), a [Tor-routed Nostr Android client](https://github.com/deymosh/umbra/blob/a0f02afa1459c22f5b1b579a324d810964b12ac9/README.md), redesigns the interface and expands NIP support, including improved local account-data handling. The encrypted database changed without a migration: users upgrading from 0.1.0 must reinstall. The release notes say profile and list data return from relays after signing in, but device-local data such as read-later items is lost. [Umbra 0.3.0](https://github.com/deymosh/umbra/releases/tag/v0.3.0) embeds Tor, making Orbot optional, and adds privacy controls. [0.3.1](https://github.com/deymosh/umbra/releases/tag/v0.3.1) fixes a crash when switching Tor, includes the user’s own notes in Following and speeds up loading. Upgrades from 0.2 install over the existing app.

### Veilchat {#zunawetsidsdiky-boop-veilchat}

[Veilchat 1.5.2](https://github.com/zunawetsidsdiky-boop/Veilchat/releases/tag/v1.5.2) is an experimental Android messenger that carries messages over Nostr relays. It was renamed from We-chat in 1.5.0, including a package-ID change that makes Android install it as a separate app. Version 1.5.1 fixed an email-directory security issue and the latest release fixes identity search. The publisher describes it as unaudited and advises against using it for sensitive communications.

### Yawmiya {#nostrnative-yawmiya}

Nostr calendar client [Yawmiya v0.1.15](https://github.com/nostrnative/yawmiya/releases/tag/v0.1.15) speeds up [NIP-52](/en/topics/nip-52/) calendar loading with [batched decryption scoped to the visible view](https://github.com/nostrnative/yawmiya/commit/120511a89e3392966ad5530f81d7db5e475b2f7b) for remote signers. It also broadcasts only missing events, using [NIP-77](/en/topics/nip-77/) where supported. The publisher measured event-title loading falling from 18 seconds to about 3.6 seconds on one remote-signer test account, not a general benchmark.

### Quartz {#vitorpamplona-quartz}

[Quartz v2.34.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.34.0) adds client and server support for local signers over a proposed Unix-socket signing convention, and [v2.35.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.35.0) adds JS and wasmJs targets. Quartz is a separate [Kotlin Multiplatform Nostr library](https://github.com/vitorpamplona/quartz/blob/493548f22bca60966c783255f02368f2d3f5aba8/README.md); the [MLS](/en/topics/mls/) engines live in separate libraries. [Quartz v2.35.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.35.1), released December 8, introduces weak interning on native targets to reduce retained duplicate objects.

### Groundhog {#chebizarro-nostrc}

[Groundhog v0.13.1-alpha2](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.13.1-alpha2), a prerelease of the [native GNOME messenger supporting Marmot groups and NIP-17 DMs](https://github.com/chebizarro/nostrc/blob/5399de531a44fb5107e173e2e8b17ce7bfb423b6/gnome/groundhog/README.md), [includes call support in every package](https://github.com/chebizarro/nostrc/commit/b245cabf35f16651a4f3e2b4a6f3ffd0956d3a3d). The December 8 [alpha3 prerelease](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.13.1-alpha3) [fixes a relay connection bug on Ubuntu 24.04](https://github.com/chebizarro/nostrc/commit/94a6cadb0d06e90606bf941b5671e690690f8d0f) that prevented direct messages from reaching recipient inbox relays and caused group joins and issue reports to fail.

### Marmot KMP {#vitorpamplona-marmot-kmp}

The [marmot-kmp 3.5.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.5.0) library release adds JS and wasmJs build targets using mls-kmp 1.6.0, extending Kotlin Multiplatform [Marmot](/en/topics/marmot/) messaging to web targets. The earlier [3.4.0 release](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.4.0) binds linked-device keys when a device is added.

### Peoples.chat {#peoples-chat-client}

[Peoples.chat v0.1.8](https://github.com/peoples-chat/client/releases/tag/v0.1.8) publishes Android and desktop build artifacts for this experimental [Marmot](/en/topics/marmot/) and MeshCore messenger. Its notes also report uploading macOS and iOS builds to App Store Connect, not an approved store release. Earlier [v0.1.5](https://github.com/peoples-chat/client/releases/tag/v0.1.5) advanced the project beyond its proof of concept. Later source commits add [QR invite sharing](https://github.com/peoples-chat/client/commit/db4ddbb6456d91593759a73436910628f2fcb113) and [reduce release downloads](https://github.com/peoples-chat/client/commit/c5100a3baa9017779804b72fd12d64c2d4172a57).

### Nostr Mail Client {#nogringo-nostr-mail-client}

For the encrypted mail client, a December 5 [source fix in Nmail](https://github.com/nogringo/nostr-mail-client/commit/cfc397bf31b00dcbe94f4dccea1cea9d5265aded) asks the remote signer for permission to sign kind 10013 private relay list events, which are used during account creation and in settings. It no longer asks the user's signer to sign kind 1059 gift wraps, because those use ephemeral keys. [Nmail 0.21.0](https://github.com/nogringo/nostr-mail-client/releases/tag/v0.21.0) (December 8) asks for confirmation before public sends and starts new accounts with a private relay for drafts. A failed public send no longer leaves the normal Send button in public mode. It restores sending via a working SMTP bridge even when other relays are down. [0.21.1](https://github.com/nogringo/nostr-mail-client/releases/tag/v0.21.1) restores sending after the bridge changes its key.

## In Development

### flower-cache {#hzrd149-flower-cache}

The [Blossom](/en/topics/blossom/) cache adds opt-in [BUD-14 inventory snapshots](https://github.com/hzrd149/flower-cache/commit/f4045baf6d5dac0a9627c6718bc0871403b640b0) and [authenticated blob encryption at rest](https://github.com/hzrd149/flower-cache/commit/ac863a5d963de6d256310dcd81f191852e24130e). Version commits mention 0.10.0 and 0.10.1; no tagged release was collected.

### Nostr.watch {#sandwichfarm-nostr-watch}

Nostr.watch merged a [suite of sixteen relay-monitoring applets](https://github.com/sandwichfarm/nostr-watch/pull/1000) into its next branch, including relay and monitor lists, live report globes, network pulse, NIP adoption, latency and hosting-concentration views. These [napplets](/en/topics/nip-5d/), or sandboxed web applets, read [NIP-66](/en/topics/nip-66/) relay monitoring data through host-provided interfaces. A [later merge](https://github.com/sandwichfarm/nostr-watch/pull/1018) loads monitor profiles and hides inactive monitors. Separately, [the JSR publication change](https://github.com/sandwichfarm/nostr-watch/pull/999) reports 19 workspace packages already published at their current versions. The napplet suite has no tagged release or verified deployment.

### Zap Cooking {#zapcooking-frontend}

The Nostr recipe and food community client merged [relay hints and author references for interactions with posts and live chat](https://github.com/zapcooking/frontend/pull/1055), improving the information other clients can use to locate referenced content. Source only, not a confirmed deployment.

### Nostra {#lontivero-nostra}

The F# Nostr implementation Nostra [adds optional WebSocket proxy support](https://github.com/lontivero/Nostra/pull/65), including Tor through a SOCKS5 proxy, while retaining its original connection interface. It also [removes the unnecessary SQLite dependency from its core project](https://github.com/lontivero/Nostra/commit/aa05b8fb7281db3236b803b9b92f033e848b369b). Source changes only.

### BitBlik {#bit-blik-bitblik}

Nostr-based BLIK/Lightning exchange BitBlik [updates coordinator payout handling](https://github.com/bit-blik/bitblik/commit/87e79666157d9432304fd6c751ffb0c1c56a280b) so an expired invoice that was never sent to the wallet fails the payout. The [December 8 merge](https://github.com/bit-blik/bitblik/commit/448ff6e636c348d2d727e05589bab562f404f79b) is source only.

### diVine {#divinevideo-divine-mobile}

Short-video client diVine merged [contact-only DM alerts](https://github.com/divinevideo/divine-mobile/pull/11842) using generic text and encrypted exchange with [Keycast](/en/topics/keycast/) support; disabled by default, they require server rollout. [Account-bound encrypted backups](https://github.com/divinevideo/divine-mobile/pull/11852) restore clips, drafts and C2PA provenance byte-for-byte, while [self-messaging](https://github.com/divinevideo/divine-mobile/pull/11769) shares clips, drafts and text between one account's devices. Other merges [keep quiet relays connected, retire inactive temporary connections and limit repeated video writes](https://github.com/divinevideo/divine-mobile/pull/11603), [check ownership against the session](https://github.com/divinevideo/divine-mobile/pull/11725), add [series episodes behind a disabled flag](https://github.com/divinevideo/divine-mobile/pull/11750), [profile-menu badges](https://github.com/divinevideo/divine-mobile/pull/11810) and [impersonation reports](https://github.com/divinevideo/divine-mobile/pull/11855) subject to backend category mappings. Later main merges [remove search terms from public view events](https://github.com/divinevideo/divine-mobile/pull/11892), [restore compatibility with encrypted DM files from other Nostr clients](https://github.com/divinevideo/divine-mobile/pull/11893) and [play incoming voice messages](https://github.com/divinevideo/divine-mobile/commit/873d3cfe1d692e851a03ecc150d321b531b65d11). [Encrypted creator recap video messages](https://github.com/divinevideo/divine-mobile/pull/11907) use NIP-17. Creator tools [detect rapid flashing and add a warning before posting](https://github.com/divinevideo/divine-mobile/pull/11880), add [manual camera controls on supported devices](https://github.com/divinevideo/divine-mobile/pull/11809) and [reusable effect combinations](https://github.com/divinevideo/divine-mobile/pull/11906). [Shared drafts](https://github.com/divinevideo/divine-mobile/pull/11870) omit source-edit history and retain media with valid content credentials. No release confirmed. Later December 9 merges [load public video coordinates in bulk](https://github.com/divinevideo/divine-mobile/pull/11912), [improve blocklist synchronization](https://github.com/divinevideo/divine-mobile/pull/11914) and [play encrypted voice-message files from other Nostr apps](https://github.com/divinevideo/divine-mobile/pull/11909). These are source changes.

### nostream {#cameri-nostream}

The Nostream relay merged [admission checks on live peer feeds](https://github.com/cameri/nostream/pull/1417), [older peering-payment settlement first](https://github.com/cameri/nostream/pull/1442), [held-invoice rechecks](https://github.com/cameri/nostream/pull/1427), [admission-cache invalidation when members leave](https://github.com/cameri/nostream/pull/1412), [cross-worker trust-graph refresh when contacts change](https://github.com/cameri/nostream/pull/1348) and an [optional pinned identity-verification proxy](https://github.com/cameri/nostream/pull/1341) into main. The rewrite's [proxy port](https://github.com/cameri/nostream/pull/1406), [previously covered signed membership-list port](https://github.com/cameri/nostream/pull/1403) and [schedule README](https://github.com/cameri/nostream/pull/1372) are each development on `rewrite/main`, not yet integrated into `main`. New features move from v3 to v4 on January 1, 2027; v3 receives bug/security fixes through June 30. No rewrite release is established. Further main merges [strengthen peering network checks](https://github.com/cameri/nostream/pull/1444) and [enforce the author's vanish state in database writes](https://github.com/cameri/nostream/pull/1428). The rewrite branch gains [bounded rate-limit state](https://github.com/cameri/nostream/pull/1448) and [storage-directory safety checks](https://github.com/cameri/nostream/pull/1447). These are defensive hardening changes; no deployment or release verified.

### Zeus {#zeusln-zeus}

Lightning wallet ZEUS merged [pending-state handling for unconfirmed NWC payments](https://github.com/ZeusLN/zeus/pull/5028), [user-entered amounts on zero-amount invoices and wallet-reported fees](https://github.com/ZeusLN/zeus/pull/5031), [preserved connection expiry during edits/regeneration](https://github.com/ZeusLN/zeus/pull/5936) and [NWC budget reservations for in-flight Cashu melts](https://github.com/ZeusLN/zeus/pull/5311). These master merges are unreleased. Later master merges [strengthen service authentication](https://github.com/ZeusLN/zeus/pull/5706) and [restrict signing of reserved service-authentication messages](https://github.com/ZeusLN/zeus/pull/5988). [Cashu payment expiry handling](https://github.com/ZeusLN/zeus/pull/5920) preserves pending payments and their NWC budget reservations while awaiting a mint response; [the send screen shows the pending state](https://github.com/ZeusLN/zeus/pull/5977). [Received-payment alerts](https://github.com/ZeusLN/zeus/pull/5842) report only newly issued funds, using the mint’s amount. These are also source-only changes.

### Keep {#privkeyio-keep-android}

Keep's Android signer merged [per-account bunker settings and app authorizations](https://github.com/privkeyio/keep-android/pull/655), so switching accounts preserves grants. [Core integration](https://github.com/privkeyio/keep-android/pull/666) persists and retries revocations, including [older migrated pending revocations](https://github.com/privkeyio/keep-android/pull/662). The [default FROST fallback relays](https://github.com/privkeyio/keep-android/pull/665) change to bucket.coracle.social and nos.lol; [debug logs omit calling app names](https://github.com/privkeyio/keep-android/pull/661). Release signing now requires a [verified tag](https://github.com/privkeyio/keep-android/pull/659) and [matching rebuilt APKs](https://github.com/privkeyio/keep-android/pull/660). These merges are unreleased.

### Dart NDK {#relaystr-ndk}

The Dart Nostr Development Kit merged [cancellation of queued event verification](https://github.com/relaystr/ndk/pull/967) once a subscription closes or times out, which reduces wasted CPU work on the web. A [relay delivery retry fix](https://github.com/relaystr/ndk/pull/966) stops a retry from replacing an already acknowledged event's state with authentication-required. A [follow-up](https://github.com/relaystr/ndk/pull/970) restores master build compatibility after those two merges and the core extraction. The [NDK core extraction](https://github.com/relaystr/ndk/pull/956) is merged to master. No matching tagged release was observed. A December 9 merge [removes unused fetched-range tracking and its API](https://github.com/relaystr/ndk/pull/972), simplifying request handling. Downstream code using those APIs must adjust when released.

### rust-nostr {#rust-nostr-nostr}

The Rust Nostr library merged a [compact immutable tag block with a separate API for building mutable tags](https://github.com/nostrdevkit/nostr/pull/1517). It now [classifies channel metadata kind 41 as a regular event](https://github.com/nostrdevkit/nostr/pull/1533). It also [adds ephemeral gift wrapping](https://github.com/nostrdevkit/nostr/pull/1532) and [percent-encodes bunker URI secrets correctly](https://github.com/nostrdevkit/nostr/pull/1531). Other merged fixes [split external identity providers at the correct delimiter](https://github.com/nostrdevkit/nostr/pull/1534) and [keep branch names intact when they repeat a prefix](https://github.com/nostrdevkit/nostr/pull/1530). Another treats a [negation only when it appears at the start of a relay-monitor tag value](https://github.com/nostrdevkit/nostr/pull/1529). There is no matching GitHub release; these are source changes on master. The December 9 merges add [ISO 3166 country and subdivision identifiers](https://github.com/nostrdevkit/nostr/pull/1536) for [NIP-73](/en/topics/nip-73/) and [HTTP DELETE authentication support](https://github.com/nostrdevkit/nostr/pull/1535) for [NIP-98](/en/topics/nip-98/).

### Jumble {#codytseng-jumble}

Nostr web client Jumble merged a [single publishing workflow for articles and ordinary notes](https://github.com/CodyTseng/jumble/pull/920). Proof-of-work now runs in a Web Worker, and users can cancel before the post reaches relays. The draft is restored if the user cancels or preparation fails. The December 5 [notifications merge](https://github.com/CodyTseng/jumble/pull/910) includes kind 1111 comments that name the signed-in user as thread owner in an uppercase P tag. It also removes duplicates between cached and relay results and limits system alerts to lowercase p matches. Additional merges [send Jumble's app name, URL and icon to remote signers](https://github.com/CodyTseng/jumble/pull/929) during pairing and [query relays where a note was seen](https://github.com/CodyTseng/jumble/pull/914) for replies, quotes and interaction counts. Existing signer sessions do not require re-pairing. These are master merges; no released version is listed. A later [master merge](https://github.com/CodyTseng/jumble/pull/927) supports opening note, reply and notification cards in new web browser tabs while keeping in-app navigation in desktop and mobile apps.

### Gittr {#arbadacarbayk-gittr}

Git collaboration platform gittr’s December 4 source commits [have the server write accepted repository announcements to its relay](https://github.com/arbadacarbaYK/gittr/commit/1edc09a5c0fb4a03e19c25acb677b888d6fc270d). They also [name the repository in the events sent to Amber for signing](https://github.com/arbadacarbaYK/gittr/commit/8a6c2b347ae3933ce93022b6fb7dd1fa6f4fa32b). No new gittr release or deployment is established.

### Grimoire {#purrgrammer-grimoire}

Nostr client Grimoire merged [Concord Roles v2](https://github.com/purrgrammer/grimoire/pull/476) through Applesauce: [restricted/Locked channel reading](https://github.com/purrgrammer/grimoire/pull/496), [writer-address posting](https://github.com/purrgrammer/grimoire/pull/497), [private-channel read keys](https://github.com/purrgrammer/grimoire/pull/498) and [read-only historical access](https://github.com/purrgrammer/grimoire/pull/499). It cannot yet create/deliver history keys. Other merges honor [relay access flags](https://github.com/purrgrammer/grimoire/pull/415), [invite codes](https://github.com/purrgrammer/grimoire/pull/416) and [relay-defined role names](https://github.com/purrgrammer/grimoire/pull/418), show [live messages during history retrieval](https://github.com/purrgrammer/grimoire/pull/413), and [resume subscriptions after interruptions](https://github.com/purrgrammer/grimoire/pull/409). These merges are unreleased.

### Nostter {#snowcait-nostter}

Web Nostr client Nostter merged a [replacement browser remote signer](https://github.com/SnowCait/nostter/pull/2865), with separate credentials and sessions per account and one active signer tab. Existing users must enable it and re-pair. It adds [individual client revocation](https://github.com/SnowCait/nostter/pull/2872), [client metadata](https://github.com/SnowCait/nostter/pull/2877), [client-generated Nostr Connect URLs](https://github.com/SnowCait/nostter/pull/2880) alongside [bunker invitations](https://github.com/SnowCait/nostter/pull/2855), and [diagnostics separating request receipt from relay acceptance](https://github.com/SnowCait/nostter/pull/2884). Source merges only; no tag or deployment verified.

### Nostr Army Knife (nak) {#fiatjaf-nak}

Merged source changes in Nostr Army Knife improve [bunker authentication](https://github.com/fiatjaf/nak/pull/250) and [cancellation of negentropy syncs](https://github.com/fiatjaf/nak/pull/247). They also improve [nsite validation](https://github.com/fiatjaf/nak/pull/240) and [Nostr filesystem handling](https://github.com/fiatjaf/nak/pull/246). The CLI now [accepts raw input when encoding references](https://github.com/fiatjaf/nak/pull/238). It also improves [event publishing](https://github.com/fiatjaf/nak/pull/237) and [relay authentication](https://github.com/fiatjaf/nak/pull/236) when several relays are involved. It also improves [Git repository handling](https://github.com/fiatjaf/nak/pull/245). No tagged release was collected.

### ContextVM SDK {#contextvm-ts-sdk}

Now at [renamed SDK repository](https://github.com/ContextVM/sdk), the [ContextVM](/en/topics/contextvm/) TypeScript SDK merged on December 8 a [transport fix](https://github.com/ContextVM/sdk/pull/123). Unsupported payment interaction values no longer change a session mode that was already negotiated. Requests with such values get an invalid-parameter response, and notifications leave the session as it was. This is source only. A separate Base64 test PR does not change behavior. December 8 merges [validate the amount and expiry of offered Lightning invoices](https://github.com/ContextVM/sdk/pull/126), [limit request processing and inbound work](https://github.com/ContextVM/sdk/pull/121), and [resume relay subscriptions from recent events](https://github.com/ContextVM/sdk/pull/106) to reduce replay of completed work. [MCP SDK dependency 1.30.1](https://github.com/ContextVM/sdk/pull/127) incorporates security fixes. No release was recorded.

### Vector {#vectorprivacy-vector}

Two December 3 master merges adjust raid detection in the encrypted messenger Vector. [An old burst of joins no longer keeps flagging ordinary members](https://github.com/VectorPrivacy/Vector/pull/117). [Newcomers are not preselected for moderation](https://github.com/VectorPrivacy/Vector/pull/118) just because they joined or greeted the group. The merged source applies to the upcoming SDK release; no tag was collected. A December 8 [SDK merge](https://github.com/VectorPrivacy/Vector/pull/119) lets headless bots send camera or screen-share video from media input or generated frames into voice channels. No tagged release was collected.

### Buzz {#block-buzz}

Buzz, Block's self-hostable workspace for humans and agents, merged [relay-managed scheduled sends and deferred-action policy](https://github.com/block/buzz/pull/10036), with signed status events. A [GitHub/PagerDuty webhook framework](https://github.com/block/buzz/pull/10221) posts verified, deduplicated channel messages. [Community-specific membership rules](https://github.com/block/buzz/pull/10170) replace deployment-wide policy, and channels can [limit adding members to owners/admins](https://github.com/block/buzz/pull/10099). The [mobile app and its history move to block/buzz-mobile](https://github.com/block/buzz/pull/9901). Main-branch merges only; rollout unconfirmed. Buzz Beacon’s [self-hosted agent bridge](https://github.com/10Legs/buzz-beacon-agent-plugin) runs Buzz agents on a server the user controls; Dec 6 source adds [personal connection enrolment](https://github.com/10Legs/buzz-beacon-agent-plugin/commit/fb51a76b7008aeec08d0713cf9ef95bada3f7c5b) and [plugin serving](https://github.com/10Legs/buzz-beacon-agent-plugin/commit/05362a6d3c4eb318f6879a2bc402de4859868219). The Dec 8 Buzz Meet Bot [meeting link prototype](https://github.com/RenatoTadeuFigueiredo/buzz-meet-bot) generates Google Meet links in Buzz conversations; its developer [reports an end-to-end Google run](https://github.com/RenatoTadeuFigueiredo/buzz-meet-bot/commit/83128dfc80fdc712f48a633499c70cc867622913). Buzz Vizz is a [read-only relay visualization plugin](https://github.com/block/buzz-vizz) whose Dec 7 source adds [Pulse ridgeline charts and poster export](https://github.com/block/buzz-vizz/commit/0d8f1624625bfb97c0e138ad0b519534c8d4c422). No rollout verified. [Named groups](https://github.com/block/buzz/pull/10103) maintain membership lists separate from chat channels, with [CLI and SDK support](https://github.com/block/buzz/pull/10123); creation remains off initially. A new [activity API](https://github.com/block/buzz/pull/10050) provides unread state and incremental reads, and [per-message read actions](https://github.com/block/buzz/pull/10051) carry earlier unread marks forward on upgrade. Clients can [discover the webhook gateway through NIP-11](https://github.com/block/buzz/pull/10253). The [legacy desktop app was removed from the relay repository](https://github.com/block/buzz/pull/9563) following migration to [buzz-app](https://github.com/block/buzz-app). Main merges, not rollout confirmation.

### Matrix Nostr Appservice {#haven-organization-matrix-appservice-nostr}

The Matrix Nostr appservice added source support for [signing in to its widget through a bridge on another homeserver](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/0c661a42ef2e71844ee10ba0403cafa24c81a593). It also lets [a profile-room owner allow others to post as that identity](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/d4f1a9ccd8c51981e8bba7e395e6ec8294a21f70). The bridge [handles Matrix repost, quote and reply records](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/bbee83a6f8a84b6c48b0c1bdc2b3c06a8670cccf). It also [shows the names of mentioned people](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/c1b5e6748d0a87cead253b3574476bf87606c1af) even when it has not seen their profiles before. A December 9 source commit [converts incompatible videos to MP4 before publishing to other networks](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/afe7837019f3ea08911ee2bcfc1aefb912c98a9d). No release or deployment accompanies these commits.

### Saint Stream {#git-vanderwarker-family-wellbeing-saintstream-android}

Android playback-status app Saint Stream [merged a privacy and signer-compatibility update](https://git.vanderwarker.family/wellbeing/saintstream-android/pulls/3) on December 7 at 22:50 UTC. It improves privacy for encrypted media-status events and refuses to publish when encryption fails. The same merge fixes the saved listening toggle and compatibility with the Amber signer. The collector recorded source changes only.

### Coracle {#coracle-social-coracle}

A PR in the Nostr web client Coracle merged into dev on December 7 [passes the signed zap request as Nostr Wallet Connect payment metadata](https://github.com/coracle-social/coracle/pull/696). Compatible wallets can then identify the payment as a zap. Oversized metadata is omitted so the payment can continue, and WebLN payments are unaffected. The author reports testing with a local relay and wallet service. This is development on `dev`, not yet integrated into `master`. No stable release or deployment is verified.

### Linky {#linky-fit-linky}

Nostr messaging and payments app Linky merged [server-side Expo push delivery](https://github.com/linky-fit/linky/pull/776) on December 6. It followed with [phone registration and inbox and reminder notifications, including tap handling](https://github.com/linky-fit/linky/pull/778). [Mobile performance work](https://github.com/linky-fit/linky/pull/779) speeds up account history loading and chat opening during live relay traffic. [Over-the-air update fixes for the phone app](https://github.com/linky-fit/linky/pull/781) wait for in-flight [Cashu](/en/topics/cashu/) or Lightning work to finish before the app reloads. The [production build and submission configuration](https://github.com/linky-fit/linky/pull/784) now uses the intended Linky identifier. No release was collected this week, so TestFlight or App Store publication is not established. Subsequent merges [remove payment telemetry and its error-tracking dashboard](https://github.com/linky-fit/linky/pull/787) and [decode Cashu NUT-26 payment requests](https://github.com/linky-fit/linky/pull/788), such as Macadamia’s. Linky still emits its existing NUT-18 format.

### Shopstr {#shopstr-eng-shopstr}

Nostr marketplace Shopstr merged [retry queues for unaccepted MCP publications](https://github.com/shopstr-eng/shopstr/pull/767) and [delivery status across ten tools](https://github.com/shopstr-eng/shopstr/pull/790); retries still require the owner to open the web app. Community feeds [honor signed approval retractions](https://github.com/shopstr-eng/shopstr/pull/776) unless another valid approval remains. [Return, exchange and refund requests](https://github.com/shopstr-eng/shopstr/pull/798) appear on matching seller orders, with private buyer copies. Checkout [aligns web and MCP amounts](https://github.com/shopstr-eng/shopstr/pull/748) and [omits free/pickup shipping](https://github.com/shopstr-eng/shopstr/pull/791). [Custom-domain verification](https://github.com/shopstr-eng/shopstr/pull/782) requires Nostr-signed proof. [Storefront pages and enabled merchant policies open on the merchant's custom domain](https://github.com/shopstr-eng/shopstr/pull/819). Deployment remains unconfirmed.

### Haven-App {#mehmetefeumit-haven-app}

Haven, a Marmot-based location-sharing app, merged [relay-list correction](https://github.com/mehmetefeumit/Haven-App/pull/104) without blocking on unreachable removed relays. [Circle-removal handling](https://github.com/mehmetefeumit/Haven-App/pull/109) informs removed members and stops preparing messages for that circle; the same merge refuses oversized invitations, recovers from temporarily unreadable identity storage and tests cross-version messaging. [Location recovery](https://github.com/mehmetefeumit/Haven-App/pull/103) restarts updates after temporary faults. These changes are merged; no beta was released in this window.

### Mostro node, CLI and Bosstro {#mostrop2p-mostro}

Two proposals for the Nostr P2P bitcoin exchange Mostro, reported previously in the Nov 18 issue, have now merged. The node merged [rating-event correction to use the rated party’s trade key](https://github.com/MostroP2P/mostro/pull/1144) without losing existing ratings, [Cashu order safeguards](https://github.com/MostroP2P/mostro/pull/1111) with advertised maintenance state for [Cashu](/en/topics/cashu/) orders, and [prompt restore-session errors](https://github.com/MostroP2P/mostro/pull/1142) (60-second backstop; app currently waits ten seconds). [Durable bond retries](https://github.com/MostroP2P/mostro/pull/1108), [post-settlement resilience](https://github.com/MostroP2P/mostro/pull/961) and [serialized buyer-invoice handling/timeouts per order](https://github.com/MostroP2P/mostro/pull/1143) improve order recovery. These merges are unreleased. The Golazo report dashboard adds [untaken versus incomplete order statistics](https://github.com/MostroP2P/golazo/commit/fd643801d4198dbc387df4e43a396844c3b4481d) and [clearer provisional-month labels](https://github.com/MostroP2P/golazo/commit/975cb883118fe0dabc22206d39b4c70711969686) for signed Nostr reports. Dec 7 Mostro browser-client source improves [trade inputs](https://github.com/fabohax/mostro-www/commit/74ffe01cd69293868e729c70fcf0047f3ddc6d64), [order filters](https://github.com/fabohax/mostro-www/commit/7863d1096ff06b5b14f10f1c21a554af3cc6955f), [trade lifecycle](https://github.com/fabohax/mostro-www/commit/629846053b174f04f0c7ed4989dcfa3ffd6d8153) and [feedback](https://github.com/fabohax/mostro-www/commit/8c31d5e796469a47cb19182fd8939958a470d259). The Telegram order mirror [Pregonero v0.2.0](https://github.com/MostroP2P/pregonero/releases/tag/v0.2.0) adds a deployment option and per-channel order links; later [documentation](https://github.com/MostroP2P/pregonero/commit/3cbc5701074c04360e9a2244286602b3f8d611e8) lists a second public bot. Mostro CLI adds the [admin order-info command](https://github.com/MostroP2P/mostro-cli/pull/270) signed with the admin or solver key. It shows the order state, escrow, payouts and bonds reported by the node, as readable text or structured JSON. Unknown status values are kept as they are so the CLI keeps working with future nodes. The change merged December 4, and no CLI release is established. On December 5, Mostro dispute solver Bosstro merged a [dispute detail view](https://github.com/MostroP2P/bosstro/pull/77) that shows each party's reputation rating and account age, matching Mostrix. The PR includes screenshots taken against a local test node, covering privacy mode and cases with a missing date. No release was collected.

### StableKraft {#chadfarrow-stablekraft-app}

Music and podcast aggregator StableKraft merged [support for the changed Wavlake album feeds](https://github.com/ChadFarrow/stablekraft-app/pull/329). Their redirects now contain naddr identifiers, and the value split is stored once at channel level. The change restores the nightly feed refresh and handles stale value splits. [Chapter AutoBoost preserves each payment split's routing information](https://github.com/ChadFarrow/stablekraft-app/pull/338) and excludes the app's two-sat manual-boost fee. [Boosts honor fee-tagged entries in the feed's own value splits](https://github.com/ChadFarrow/stablekraft-app/pull/339), even when shares sum to more than 100, using proportional shares. The separate Podcast Index API-added fee is excluded for stored blocks. No release or deployment confirmed.

### agora {#maxgfr-agora}

On December 3, the Nostr group-poll and WebRTC prototype Agora merged a [move of its encryption, key exchange and hashing to PQBox](https://github.com/maxgfr/agora/pull/10). A December 6 [follow-up](https://github.com/maxgfr/agora/pull/22) brings the implementation in line with the package's stable integration policy. It aims to keep historical wire and storage formats working. No release was published.

### Nostroots {#trustroots-nostroots}

Nostroots, Trustroots' Nostr hospitality-network migration, merged a [map of events and topic-tagged circle chats](https://github.com/Trustroots/nostroots/pull/342), accessible through browser signing on its restricted relay. It [deprecates Vibe web clients and push components](https://github.com/Trustroots/nostroots/pull/341), preserving downloads and links. A [Radar importer](https://github.com/Trustroots/nostroots/pull/344) converts public calendar events to geographically tagged Nostr events for Trustroots and Nomadwiki relays. Later merges add [NIP-46 remote signer login](https://github.com/Trustroots/nostroots/pull/346), [a common circle sidebar for map and chat](https://github.com/Trustroots/nostroots/pull/370) and [28-day expiration tags on new homepage chat messages](https://github.com/Trustroots/nostroots/pull/359). The homepage distinguishes [personal and Trustroots service signatures](https://github.com/Trustroots/nostroots/pull/358). Squatbridge has a [worldwide Radar import scheduled every two hours when enabled](https://github.com/Trustroots/nostroots/pull/369). The author [verified one imported Amsterdam calendar event on the Nomadwiki relay](https://github.com/Trustroots/nostroots/pull/355); the Trustroots relay rejected it, and its [acceptance change remains open](https://github.com/Trustroots/nostroots/pull/350). Worldwide publishing and homepage deployment remain unverified.

### Calendar by Form* {#formstr-hq-nostr-calendar}

Calendar by Form* merged [support for importing .ics files with multiple events and ZIP archives of calendar exports](https://github.com/formstr-hq/nostr-calendar/pull/217). Users can preview and select events, choose the destination calendar and publish them as a batch with a progress display. Batch import caches the signer's public key, skips unnecessary profile lookups and limits how long it waits for relays. No deployment or release is confirmed.

### nostr-notification-server {#mmalmi-nostr-notification-server}

The Nostr notification server's December 3 source changes [store the social graph more compactly and reuse HTTP clients](https://github.com/mmalmi/nostr-notification-server/commit/bed9e38601afe4db10f62fdc122ba1288dbd0ac4) for Hashtree snapshots and push delivery. An in-memory watch index skips database lookups for events that match nothing. [Caching of verified Hashtree blocks and concurrent prefetching](https://github.com/mmalmi/nostr-notification-server/commit/9a6480788c4dd5a70e9c8b26e45dd466a438a742) speed up loading of graph snapshots. No tagged release is recorded.


### a3web {#a3web}

[a3web's](https://relay.ngit.dev/npub1agyp009nwnge5uyx7wgy0tvrd62m42lpazclnzspjctqkn7kmnrqddeady/a3web.git) Dec 5 commit redesigns its payment-target manager, updates its copy of the spec and adds publishing to the account's own outbox relays. The [payment target manager](https://5tzjs3qjjoky652oxnnxehn80ix4tj1s20y8ocjxaosu7pyt3aa3web.nsite.run/) reads and publishes kind 10133 payment target lists from [NIP-A3](https://github.com/nostr-protocol/nips/blob/master/A3.md). It does not process payments.

### Plebeian Signer {#plebeianapp-plebeian-signer-v3}

The browser-extension Nostr signer's [Dec 8 merged approval redesign](https://github.com/PlebeianApp/plebeian-signer-v3/pull/9), released as [1.5.4](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.4), gives requests plain-language titles and previews and shows which identity will post. Raw event details remain accessible.

### Iris Drive {#mmalmi-iris-drive}

The private file-sync and sharing app's Dec 3 to 8 native source adds [removable guest links](https://github.com/mmalmi/iris-drive/commit/4850e89c), [a linked social profile with no storage authority and revocable identity records](https://github.com/mmalmi/iris-drive/commit/371af2fc), and [shared relay and FIPS publishing](https://github.com/mmalmi/iris-drive/commit/f441ea3c). Web source adds independent [offline view, comment and edit links](https://github.com/mmalmi/iris-drive-web/commit/b2d3e453) and [linked social profiles with revocations and npub invites](https://github.com/mmalmi/iris-drive-web/commit/dd818429).

### 233chat {#gg0st-233-233chat}

[233chat](https://github.com/gg0st-233/233chat), a browser chat project, added [direct WebRTC data-channel transport with Nostr signalling and relay fallback](https://github.com/gg0st-233/233chat/commit/73d61ba1dbf35aabb1efdcf9b9d561f1f15925ef). A [chat header badge shows direct or relay mode](https://github.com/gg0st-233/233chat/commit/c8942cc8236eef5d7a11ff6e55de4d52d67a1674). The repository opened November 30; there is no tagged release.

### AnonChat {#nothingmantr-anonchat}

[AnonChat](https://github.com/NothingManTR/AnonChat) is a browser chat project dating to May 2025. It uses [ephemeral Nostr events for matchmaking and private rooms](https://github.com/NothingManTR/AnonChat/blob/889addbadd5f7d7dd7b47aade54391ab60e8bfd2/README.md). This week it added [quoted replies](https://github.com/NothingManTR/AnonChat/commit/0cc95ea3605a5a185f752e37cc60dd3a8ee88cab), [fixed inflated online presence counts](https://github.com/NothingManTR/AnonChat/commit/889addbadd5f7d7dd7b47aade54391ab60e8bfd2) and made the [mobile voice bar more compact and on-demand](https://github.com/NothingManTR/AnonChat/commit/b006dd711d81daab8584dfca5a6b712def6a9b01).

### Omens / Omens Watch {#danielasaboro-kiroween}

[Omens](https://github.com/danielAsaboro/kiroween) (repository name kiroween) shows public-signal research next to settled prediction markets. Its live readings come from signed Nostr notes and a relay database. This week's source adds [new rules for discovering stories](https://github.com/danielAsaboro/kiroween/commit/fe8a30d6e953af1595c8dd2866bcb85161968bf8) and [onboarding tour changes](https://github.com/danielAsaboro/kiroween/commit/0e7812364d8ffadd2f48d0c7f861aadc8c55c2f6). Its companion tool, [Omens Watch](https://github.com/danielAsaboro/omens-watch), is a read-only monitor that checks how current Nostr logs are across three relays. Its README [reports an outage it caught](https://github.com/danielAsaboro/omens-watch/commit/b1427ddf695cfa63faed46cf96775f18414a11ce).

### notecrumbs {#damus-io-notecrumbs}

Notecrumbs, the Damus link-preview server, now [drops idle hinted relays past a cap of 32](https://github.com/damus-io/notecrumbs/commit/26da1f4f06fd78f679d26afb9dce557670e807c3) and [stops waiting once every relay has answered](https://github.com/damus-io/notecrumbs/commit/4d3831d6b0f2bb5afacb7da559c1df1aa35e04df). It also [batches secondary queries](https://github.com/damus-io/notecrumbs/commit/b58c30ea06b6e0b7f042c4aea769cb356fac2b44) and [fetches profiles from their own write relays](https://github.com/damus-io/notecrumbs/commit/4148edcc5d67d009dda109d83b9983367a297fee). These changes are source only.

### nwc-check {#ajaysehwal-nwc-check}

[NWC](/en/topics/nip-47/) Check merged [#67](https://github.com/ajaysehwal/nwc-check/commit/63d4dc8fc0898b04fe447563816142beae9899b4), which adds a [Tauri desktop backend](https://github.com/ajaysehwal/nwc-check/commit/0364702b3af0da2d9fade1421fd09f3b2e8b8890) and [desktop app documentation](https://github.com/ajaysehwal/nwc-check/commit/999003d83daa1634780bcbe9842cf76132a2c599). The app checks wallet-service conformance to NIP-47. This is a source change with no release.

### openfrost {#open-frost-openfrost}

[OpenFROST](https://github.com/Open-FROST/openfrost/blob/6f60ff0e8955af7f4a64ae7d5e6118beb0e04bd9/README.md) is a newly discovered multi-vendor Bitcoin [FROST](/en/topics/frost/) wallet and signing project. It is separate from ordinary Nostr signers. Its Nostr coordination protocol is a draft and integration into the wallet is planned for a later phase. Recent wallet toolkit work, including [merged #39](https://github.com/Open-FROST/openfrost/commit/6f60ff0e8955af7f4a64ae7d5e6118beb0e04bd9), remains source only. The README warns against putting real funds on its signers.

### payrelay {#giszmo-payrelay}

Source changes in Mammut’s relay sponsorship service Payrelay make [sponsor pools start over and split evenly among few follows](https://github.com/Giszmo/payrelay/commit/8100add04907695490766bf930c341b7c7ca3974). The admin watch view now [shows profile names in place of npubs](https://github.com/Giszmo/payrelay/commit/942c67eab183a6039d6808110d144596732d1fb7), and a review commit [hardens the watcher against misuse against the relay](https://github.com/Giszmo/payrelay/commit/9c65e6ecb0fb62fb1769981de4028784f164be35). The [README](https://github.com/Giszmo/payrelay/blob/8100add04907695490766bf930c341b7c7ca3974/README.md) updates its notes on relays. Later [source changes consolidate sign-in](https://github.com/Giszmo/payrelay/commit/10e04be6eb18180cb858c751eabcc2f21e742e42).

### pocket {#bitoslabs-pocket}

PocketZap, a local-first zap journal started in September, syncs over Nostr. Its source now improves [NIP-46 remote-signer payload decryption and response handling](https://github.com/bitoslabs/pocket/commit/455dac5c44fc4bfd85c8d07bb48b41278f0d8dc3), merged in [#6](https://github.com/bitoslabs/pocket/commit/18d59e1afbb839ba793f94b2d2723fb9320a6c86), along with [calls into its native Rust core](https://github.com/bitoslabs/pocket/commit/13b26a80c4a02c1ed6a441500eeefad3005e1f8e). These are source changes only.

### satnam-v0.2 {#ov1-kenobi-satnam-v0-2}

Nostr identity service Satnam 0.2 source adds [bare-root NIP-05 identities](https://github.com/OV1-Kenobi/satnam-v0.2/commit/0edfc139f150d4d0647167a17f3252781a04d862) and [moves its database layer from Supabase to Neon PostgreSQL](https://github.com/OV1-Kenobi/satnam-v0.2/commit/f7ea5ccf019583af6d4e9d01f76faea5d2b294aa). No release was found in the collection window.

### sip2nostr {#mkettn-sip2nostr}

[sip2nostr](https://github.com/mkettn/sip2nostr/blob/dfd1899fca5dfcf19ab711569e068f566ada47cd/README.md) bridges incoming VoIP SIP calls to Nostr clients through the proposed [NIP-AC](/en/topics/nip-ac/) call-signaling protocol. Its source now [queues several incoming calls and rings the callee one at a time](https://github.com/mkettn/sip2nostr/commit/dfd1899fca5dfcf19ab711569e068f566ada47cd), building on a [call pipeline rework](https://github.com/mkettn/sip2nostr/commit/ee189fae10a697a1d97de95cb7456bd8930f52b8). The repository dates to July and has a [September v0.0.1 release](https://github.com/mkettn/sip2nostr/releases/tag/v0.0.1); these changes are not tagged.

### Vastgoed Network {#s7nc-vastgoed-network}

[Vastgoed Network](https://github.com/S7NC/Vastgoed-Network/blob/b8de3f0479f503a1c3cb9ea6db534b428c01e00f/README.md) is a Ghost-hosted browser client whose property listings are signed Nostr events. The repository opened November 25. Its source adds [listing filtering](https://github.com/S7NC/Vastgoed-Network/commit/b8de3f0479f503a1c3cb9ea6db534b428c01e00f) and [profile badge verification](https://github.com/S7NC/Vastgoed-Network/commit/7610ba5bc4d8fe23635ce9792b5fb3cf311fab6c). There is no tagged release.

### window.nostrdb.js {#hzrd149-window-nostrdb-js}

[window.nostrdb.js](https://github.com/hzrd149/window.nostrdb.js/blob/ea82540f634aa94e737b4dce7e05bff50d420a4a/README.md) is a browser polyfill for local Nostr event storage and queries, first covered here on February 4. Its [v0.8.0 source version](https://github.com/hzrd149/window.nostrdb.js/commit/ea82540f634aa94e737b4dce7e05bff50d420a4a) adds [optional NIP-77 sync and pins a draft browser event-database interface](https://github.com/hzrd149/window.nostrdb.js/commit/f320ee774996cc3c6d7abdef16ae4fdc7dac6356). The [browser database draft](https://github.com/hzrd149/window.nostrdb.js/blob/f320ee774996cc3c6d7abdef16ae4fdc7dac6356/spec/NIP-DB.md) remains an open NIP proposal.

### White Noise {#marmot-protocol-whitenoise-android}

The Android source for the Marmot encrypted group messenger [White Noise](https://github.com/marmot-protocol/whitenoise-android/tree/6ca458024c0abdb2a32b52958d84a7ee9e64a3eb) returns users to a group chat [after sending an invitation](https://github.com/marmot-protocol/whitenoise-android/commit/70da7f5ea33a573cd61704d242ea92a19956fd58), [reduces memory retained by media workers](https://github.com/marmot-protocol/whitenoise-android/commit/4f0022b958395cfbfc193e224398528b5e700314) and [cuts redundant work during Android network changes](https://github.com/marmot-protocol/whitenoise-android/commit/4f151ed7d8b73ba5076ca265a73ea6441f7e8d79). The [iOS source](https://github.com/marmot-protocol/whitenoise-ios/tree/48c9a1806c6eebdf4c4e4583cd137fe45a0ada1d) makes disappearing-message controls [read-only for non-admins](https://github.com/marmot-protocol/whitenoise-ios/commit/efd0937e4e35966135a41339b1518250e5a6e1ef), stops [automatically presenting device approval sheets](https://github.com/marmot-protocol/whitenoise-ios/commit/8bfe6186fc27452729734f6002eedfda50c3886f) and [pins MarmotKit 0.23.0-rc.1](https://github.com/marmot-protocol/whitenoise-ios/commit/399a66e6cfad0dcdce5c4f6946cadb9f34a3ac56). The cross-platform [Linux desktop source](https://github.com/marmot-protocol/whitenoise-linux/tree/139a27717b1fac4944ec5666b2317e7913af17aa) [reopens recent chats from a cached page](https://github.com/marmot-protocol/whitenoise-linux/commit/4d506bc4362147a27ff679d70423548d699faf26) and [waits for catch-up before enabling devices](https://github.com/marmot-protocol/whitenoise-linux/commit/40b33a003c569c79a0bc448c1894a7125167c77b). The separate, early-stage [native macOS client](https://github.com/marmot-protocol/whitenoise-mac/tree/e9a45cb16f5288c69e500b56cc1c9628f945924d) has a [redesigned shell, chat, composer, inspector and settings](https://github.com/marmot-protocol/whitenoise-mac/commit/68ed505a4d3034d8d04bc0c9d38022280aab7cc9). These are source updates, not releases in this period. Later develop commits [add chosen-agent composer and session-title support](https://github.com/marmot-protocol/whitenoise-android/commit/5c22bc71cda3579148f9a82f42e74a28d057e183), [name linked-device blockers for administrators](https://github.com/marmot-protocol/whitenoise-android/commit/114a9d713191c5f2f673647ca2134a57bd5c53d6) and [reuse native clients during cold worker visits](https://github.com/marmot-protocol/whitenoise-android/commit/7ead7d746484d521e8b4200794dd4e9f1e5dd75d). These are source changes only.

### Pacto {#covenant-gov-pacto-app}

[Pacto](https://github.com/covenant-gov/pacto-app/tree/ffe425d4b3663165a838943c44e31cabaf8285ce), a community organizing platform that uses Nostr for messaging, [adds multi-choice and ranked ballots to squad polls](https://github.com/covenant-gov/pacto-app/commit/a3b0df3e8f644a55c0ecb98779bd2065c254232c) in source. This is not a tagged release or a claimed [Marmot](/en/topics/marmot/) migration.

### kernl web {#kernlize-web}

[kernl web](https://github.com/kernlize/web/tree/9c2361b8003823176049a263007e5bf69d965ebe) is an alpha shell for sandboxed applets. Its source [updates kehto](https://github.com/kernlize/web/commit/6078f372c6f5b783fda0d5d577ee7737b94c359e) and [improves compatibility with applet Trusted Types policies](https://github.com/kernlize/web/commit/5f2c1751780a89db9cda9b60ad784a0daa7fb143). This is applet-shell work. A [later source merge](https://github.com/kernlize/web/commit/1749ed15cd998f69d132c9774f6e7f57721edf30) scopes outbox cache replay to the identity and source relay.

### few.chat {#941design-few-chat}

The [few.chat](https://github.com/941design/few.chat/tree/853ed6a91868cfb8a54dc33276f01e0085f4c3fb) web messenger now [keeps the sender’s own DMs across a reload until the relay acknowledges them](https://github.com/941design/few.chat/commit/5a4528fdaac9507baa7c333611372307209b3535). Source updates also move [mobile group member actions into a menu](https://github.com/941design/few.chat/commit/983ac6feac98ed3331fa15dd02f370043216b522) and [clarify the warning about another open tab](https://github.com/941design/few.chat/commit/cd3363f83213d840f32f5432a4b3546f46c25aba). There is no tagged release.

### Bucket {#coracle-social-bucket}

The in-memory Nostr test relay switches to [nostr-wasm signature verification](https://github.com/coracle-social/bucket/commit/bf5b08d8fdab14fe07782391feb16db5f28da05b), reported about six times faster than its previous JavaScript verifier. Another [source commit](https://github.com/coracle-social/bucket/commit/00be6895fcd19a06d863de41e3a9be5fc12a59d9) raises the payload limit for NIP-46 requests and introduces connection and message limits. No release was collected.

### Backyard Explorer {#hzrd149-backyard-explorer}

Backyard Explorer, a window.nostrdb search app, adds [remote ContextVM key-value storage as an alternative to IndexedDB](https://github.com/hzrd149/backyard-explorer/commit/75ed387ef7567013430fe432da1a78b4fbd3d2b7), [batched remote reads](https://github.com/hzrd149/backyard-explorer/commit/decb8581c96bf722053b9bfd5c23f4688bbb1df2), [Blossom BUD-14 inventory checks](https://github.com/hzrd149/backyard-explorer/commit/9f9ad3802e3e0b71fa3f9a86ac97712b7e352351) before requesting cached blobs, and a [sync dashboard](https://github.com/hzrd149/backyard-explorer/commit/d07829b07ab52540b2fb3c7cf92002e0e6f66e4b) with parallel jobs for each source. The changes are source-only.

## New Projects

### fips-android {#origami74-fips-android}

[FIPS for Android](https://github.com/Origami74/fips-android/commit/0be59fd6df0cbc74272df361a2aa3b806757ea7f) is a standalone Android app embedding a shared [FIPS](/en/topics/fips/) mesh node for other apps. A [later source commit](https://github.com/Origami74/fips-android/commit/c48f134479dc5e8f4fa1cdd775f76ec53935fe23) removes its direct Myco build dependency. No tagged release was collected.

### cvm-kv {#hzrd149-cvm-kv}

The [initial implementation](https://github.com/hzrd149/cvm-kv/commit/4e5e0e0977d50bde3f9034577b423bf8b81d8909) builds a discoverable [ContextVM](/en/topics/contextvm/) key-value server and v1 integration specification. The [KV Inspector applet](https://github.com/hzrd149/cvm-kv/commit/e82836e19959316d3623ce2ca82fbb98e3203a1e) lets users browse, edit, import and export entries through a new [napplet](/en/topics/nip-5d/) client adapter. Source only.

### Kannu {#zululima-kannu}

Kannu's initial [Linux library](https://github.com/zululima/kannu/commit/c81ed99e11b26d45516535be43117b890eefbc5b) uses [Marmot](/en/topics/marmot/) C 0.21.0 for account creation, groups, invitations and read marks in a group messenger. Existing-key sign-in is not yet built; no release was collected.

### Scruple Talk {#scruple-money-scruple-talk}

[Scruple Talk](https://github.com/scruple-money/scruple-talk/commit/5d3893de5628928f0efa99e0d53ce817929e3ab6) is newly discovered source for a Nostr relay and forum. Deployment was not independently verified.

### Nostr Tipbot {#lnbits-nostr-tipbot}

[Nostr Tipbot](https://github.com/lnbits/nostr-tipbot/commit/8d9b97f3965ad51540da09c80b2aeb7e4f53a0974f2d105c22acc1e0e0a0d941) builds a standalone Rust/Wasm extension for Nostr tips. It is source only; no tag was collected.

### Postiz Nostr {#postiz-nostr}

[Postiz Nostr](https://njump.me/nevent1qqsp35da0l503eghevp26xfk7w7w4ld8gnl6y5mtj6vg50rahzjhzlqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzp2w2l82e24ln8sr7ex6v29sefa7hccupy899m82e5hmhd8fn9fqc7567pr), a fork of the Postiz social publishing platform, announced a Nostr channel for long-form articles, mentions, remote signing, Blossom media, configurable relays and analytics sourced from relays on December 9. The signed repository announcement describes these features; release and deployment are unverified.

### Satslodeon {#satslodeon}

Independent-film and animation beta Satslodeon [0.1.6-beta](https://njump.me/nevent1qgstrexgy27swf8tyu7mhvn23xxf075hz9rq9pl3k6drnsqu5xq3khsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsxzcwv3zfuxt6z055vghffw3eqd9u680y9kgt2tgnseqk62y0xkvg728jun) adds video sharing and embeddable players. The publisher's [app listing](https://njump.me/naddr1qvzqqqr7pvpzpv0yeq3t6peyavnnmwajd2yce9l6jug5vq587xmf5wwqrjsczx67qyv8wumn8ghj7un9d3shjtn6v9c8xar0wfjjuer9wcqpjcm0d5hxcet0v9e8getfwfhjuumpw3ekcmmyv4hku9m5gyz) describes a signed Nostr catalog, replicated Blossom video files, peer-to-peer chunk exchange over Wi-Fi and direct Lightning support for creators; current titles are tests. No source repository listed or runtime verification.

### lnurl-rune and zap-faucet {#lnurl-rune-zap-faucet}

[lnurl-rune](https://git.sprovoost.nl/lnurl-rune) is new as initial source on Dec 7. The Core Lightning LNURL-pay server publishes a signed kind 9735 receipt when a [NIP-57](/en/topics/nip-57/) zap invoice is paid. It runs outside the node with a narrowly scoped invoice credential; each address has its own receipt relays and state. [zap-faucet](https://git.sprovoost.nl/zap-faucet), also initial source from Dec 7, is a Nostr bot that validates receipts, checks for duplicate payments and pays a fixed test-chain amount, refusing mainnet. The faucet supports NIP-57 and the draft BOLT12 zap format described in the faucet source.

### FreeGossip {#free-gossip-chrome}

[FreeGossip](https://relay.ngit.dev/npub1wvjwqk55d3n20qv06rq2e2qtvra3a90auv340mc6yzrnq0wsrp0qkdmy82/free-gossip-chrome.git) is a new Chromium extension, source only, from Dec 7. It shows Nostr highlights and threaded comments on web pages. Readers can filter by their follows and their follows' contacts; an external browser signer handles signatures.

### Nostr Event Explainer {#nostr-event-explainer}

[Nostr Event Explainer](https://npub128zea0283qrjw8hnpwnsfddc5eu06ewmvk8dewz6zzee8tcdp47see458q.nsite.lol/) 0.4 animates arbitrary events, explaining their fields, tags, kind, ID and signature checks. The Dec 7 [source repository](https://relay.ngit.dev/npub1t6jxfqz9hv0lygn9thwndekuahwyxkgvycyscjrtauuw73gd5k7sqvksrw/nostr-event-explainer.git) also includes a standalone library and a [napplet](/en/topics/nip-5d/) embeddable in a host app.

### sigport {#sandwichfarm-sigport}

[sigport](https://github.com/sandwichfarm/sigport/commit/c6f8ee3) is new as initial source on Dec 4. It packages Nostr sign-in methods as adapters for [NIP-07](/en/topics/nip-07/) browser extensions, [NIP-46](/en/topics/nip-46/) remote signers, passkeys and wallets, with React, Vue, Svelte and Solid bindings. The [documentation](https://sigport.dev/docs/) says npm packages are not published yet, although the sigport namespace has added [npm](https://github.com/sigport/sigport/commit/3bc04e073265083de64bbd0d036a4fabd1b03cac) and [JSR publishing workflows](https://github.com/sigport/sigport/commit/f6c892ed271c19610beff0c27a1e78075d0fb8d1). A later [package release-preparation commit](https://github.com/sigport/sigport/commit/1478b7cf4ac5ea3101a28fd788a6afa64d660db4) updates core to 0.1.1 and elements to 0.1.2. No tagged release or successful registry publication was verified.

### Maestro {#maestro}

[Maestro](https://npub1ptp9s2c7rkzkcvgmgg8dtj4qyxurle02jr7lcxpqzphrex8mxzhqlrdr2t.nsite.lol/) is a piano-learning game. Its Dec 3 source adds publishing of best scores to Nostr and per-song leaderboards. Dec 6 commits let users optionally share MIDI songs, stored in addressable events ([repository](https://relay.ngit.dev/npub1ptp9s2c7rkzkcvgmgg8dtj4qyxurle02jr7lcxpqzphrex8mxzhqlrdr2t/maestro.git)). Score publishing stays off until a parent picks an identity. The score and song formats are defined by the project.

### Nostr Repo Watch and Friends Watch {#nostr-repo-watch-friends-watch}

[Nostr Friends Watch](https://gitworkshop.dev/npub1xsy99x408tfekjac59zc25ye9jv5lt7lyex94y450qvv0nzs3alsjqaewu/relay.ngit.dev/nostr-friends-watch) is new as initial source on Dec 2. It scans recent kind-1 posts from an account's follows and flags technical ones for editorial review. [Nostr Repo Watch](https://gitworkshop.dev/npub1xsy99x408tfekjac59zc25ye9jv5lt7lyex94y450qvv0nzs3alsjqaewu/relay.ngit.dev/nostr-repo-watch), also Dec 2 source, provides read-only scripts that track the state of Nostr git repositories and changes to the protocol specs.

### Plebeian Arena Auctions {#plebeianapp-plebeian-arena-auctions}

[Plebeian Arena Auctions](https://github.com/PlebeianApp/plebeian-arena-auctions) is a decentralized live-auction prototype using test sats only. [Dec 3 source changes](https://github.com/PlebeianApp/plebeian-arena-auctions/commit/f08442b) move settlement execution to validators. Clients submit signed Nostr events to relays and reconstruct auctions from the facts published there.

### nSTR {#nstr}

Newly discovered nSTR published Android [0.1.0](https://njump.me/nevent1qqs8w3rt6zpm3us96ap53cgsuyynwr9vhuhhe9qshcjthza085lqm6qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsytq6uxm6pm9umeqffsv8j7hvj2ch4xs7klmwaduc2572gquc0yms26cvap) on December 7 and [0.1.4](https://njump.me/nevent1qqst6tpapxses9yqzsxmdzuaksgg3fwkspgjn9lghderrvyxe42ddugprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsytq6uxm6pm9umeqffsv8j7hvj2ch4xs7klmwaduc2572gquc0ymsc0uj5k) on December 8. The author describes a Nostr browser with social, watch, listen, read, market and app-store modes, plus on-device feeds and translation ([nstr.app](https://nstr.app), [December 9 signed repository announcement](https://njump.me/nevent1qqsyenj02tyex27wq7qlf6nz4hexvqh9xrqxf6lz8ttxfpvv0gwmnjqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzq3vrtsm0g8vhn0yp9xps7t6ajftz756r6mldm4hnp2nefqrnpunw76rwwa)). We have not tested it independently. The author published [Android 0.1.10](https://njump.me/nevent1qqsxn3urpvky88a5n3qw8ycpatczjdp2727faza43q3wmeh2t4h65cgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsytq6uxm6pm9umeqffsv8j7hvj2ch4xs7klmwaduc2572gquc0ymsd6rq2c) on December 9, without release notes.

### Fujin Air {#gitraijin-fujin-air}

Newly discovered Fujin Air published Android [0.1.0](https://njump.me/nevent1qqsqnjnp6e4jd4npzgvrnpx9wg7k9fdj9gd8nevd9v3f6m8vm926s9gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxw8ux5030606h5vzy28055wq6u2py5qcjmwjxa3fg2xd3hq3ddccz0at7d) on December 7 and [0.1.4](https://njump.me/nevent1qqsrhcreyd56wfj72sqxc2z0w9pxxp4qqkkc0kne0u80qxqsmu55e3qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxw8ux5030606h5vzy28055wq6u2py5qcjmwjxa3fg2xd3hq3ddcckd26tk) on December 8. The [client](https://github.com/gitraijin/Fujin-Air/blob/830e4692e01d715c85e4135f37dd365a7cc6e803/README.md) supports notes, [NIP-23](/en/topics/nip-23/) articles, [NIP-17](/en/topics/nip-17/) messages and zaps. Source fixes cover [floating livestream playback](https://github.com/gitraijin/Fujin-Air/commit/79975f0674f7f1bec9337dd1b40b063203788289) and [background media playback](https://github.com/gitraijin/Fujin-Air/commit/751af2ac4ff7f0808eced65ce20e899c572365e5). A [first desktop beta in source](https://github.com/gitraijin/Fujin-Air-Desktop/commit/7155a3ddaf081b5a5037efc35d15ecb811716a69) is described as a Rust/Iced client for group chat, direct messages and calls, feeds, streams and signer-app login. No desktop release tag was collected.

### Unchain {#lwb89dev-unchain}

Unchain [0.1.0](https://njump.me/nevent1qqs065tvwt8t6rglaapg62c0np2cu0av8v7ucneufhgwx44nxq3jmdgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfs2v5nsf) is a release from a newly discovered Android app for downloading videos and keeping them in a local library. [Blossom](/en/topics/blossom/) upload, mirroring, verification and deletion are optional, as is publishing to Nostr with [NIP-92](/en/topics/nip-92/) media tags, [NIP-71](/en/topics/nip-71/) video events and [NIP-94](/en/topics/nip-94/) file metadata. It works with [NIP-55](/en/topics/nip-55/) and [NIP-46](/en/topics/nip-46/) signers ([v0.1.0 release](https://github.com/Lwb89dev/unchain/releases/tag/v0.1.0), [README](https://github.com/Lwb89dev/unchain/blob/d39b94a57feb169d8843a6aa71b3efe5b2a65415/README.md)). [0.2.0](https://njump.me/nevent1qgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsdnxshayqn5jnpxhl08l2cqzpptwumkuzhezp8cq8clfeqru47grc3l90h8) adds built-in, Tor-only browsing and web search, with no direct connection fallback or browsing history according to the release notes.

### Kinko {#gitraijin-kinko}

Kinko is a newly discovered Android signer that supports [NIP-55](/en/topics/nip-55/) and [NIP-46](/en/topics/nip-46/), per-app signing policies and [NIP-49](/en/topics/nip-49/) backups ([README](https://github.com/gitraijin/Kinko/blob/0681b8702873fe04484cc6a1091e84ddffa5b916/README.md)). Signed release [0.3.3](https://njump.me/nevent1qqs8cw25n9egy9lj3y38nms72r6etcefclsza7evhe9veygkjd5wujsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxw8ux5030606h5vzy28055wq6u2py5qcjmwjxa3fg2xd3hq3ddccq4v6cw) adds [encrypted backup of keys and app settings, Tor, a PIN and trusted relays](https://github.com/gitraijin/Kinko/commit/b0e5b58590fcaf54f05c7e52b70bd17d628e0a56). Another [source commit](https://github.com/gitraijin/Kinko/commit/81879ecf0dde326fa522d5fef505460a917232cc) lets users restore a backup from the welcome screen.

### Remedy {#derekross-remedy}

Remedy, a hackathon prototype for sharing medicine listings over Nostr, has released signed Android builds 1.0.0 and [1.0.1](https://njump.me/nevent1qqs8h8lu3mrz5gwzcyuv4fhgsrtr06m2h59kks602v0r8n4g245rjmqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszwzatg63th3j2e7vtsh254kj0mq294ndrpuyspnf4g4sx3h9h8zqyrjugt). Users manage their own Nostr identity and can configure relays and media servers. A supporting service uses [NIP-98](/en/topics/nip-98/) HTTP authentication, and the team identity uses [NIP-05](/en/topics/nip-05/) ([v1.0.0 release](https://github.com/derekross/remedy/releases/tag/v1.0.0), [v1.0.1 release](https://github.com/derekross/remedy/releases/tag/v1.0.1), [README](https://github.com/derekross/remedy/blob/ddb991ace54f184ce293074abdae3e96fafe9514/README.md)).

### Avestruz {#glima-avestruz}

[Avestruz](https://github.com/glima/avestruz) is a Nostr client for the COSMIC desktop. Its repository began November 14, so it is newly discovered. The [v0.1.5 release](https://github.com/glima/avestruz/releases/tag/v0.1.5) animates GIFs, caches avatars, accepts pasted web excerpts as highlights and lists the relays where each note was seen. [Avestruz 0.1.6](https://github.com/glima/avestruz/releases/tag/v0.1.6) adds desktop nostr: link handling, web and classified cards, @mention completion and sharing options.

### Blessings {#barrydeen-blessings}

The [first Blessings implementation](https://github.com/barrydeen/blessings/commit/76d76bcd30f0f09f42f95537e3acefdd7e284234) has a server and a Svelte frontend for sending notes and Scruple grains tied to Nostr identities. The [README](https://github.com/barrydeen/blessings/blob/b52066ecaedd7f44c1e08bc19e8ce2dbf1a5e980/README.md) describes an internal ledger with optional signed public appreciation notes, separate from native zaps. Deployment remains unverified for this issue.

### BlueNostr {#silicology1-bluenostr}

[BlueNostr](https://github.com/silicology1/bluenostr) is a Rust/Dioxus Nostr client for Android, desktop and web, with its [first source commit on December 6](https://github.com/silicology1/bluenostr/commit/e309ea50fdf30de00f4624c9de51144269b193a5). It uses [nostr-sdk](https://github.com/silicology1/bluenostr/blob/e309ea50fdf30de00f4624c9de51144269b193a5/Cargo.toml) and has [API hooks](https://github.com/silicology1/bluenostr/tree/e309ea50fdf30de00f4624c9de51144269b193a5/packages/api/src/hooks) for follows, profiles, reactions, notifications and bookmarks. It is source only, with no confirmed working build.

### Certified Handmade {#cert0handmade-certified-handmade-provenance}

[Certified Handmade v1.6.0](https://github.com/cert0handmade/certified-handmade-provenance/releases/tag/v1.6.0) is a source-only release of an artwork provenance toolkit. It signs proofs locally and [publishes encrypted proof payloads to Nostr relays](https://github.com/cert0handmade/certified-handmade-provenance/blob/3ee8f383681ff1a0e8adba3e546fcf9e918861f8/README.md). [Later commits added more native-file parsers](https://github.com/cert0handmade/certified-handmade-provenance/commit/3ee8f383681ff1a0e8adba3e546fcf9e918861f8). The records do not establish an artwork’s authenticity; the implementation has not been independently verified for this issue.

### Chain.cat {#leog-chain-cat}

[Chain.cat](https://github.com/leog/chain.cat) is an experimental mix of email and chat. Its [home server stores signed Nostr events and uses NIP-98 request signing](https://github.com/leog/chain.cat/blob/a237853462ea0e614bf93019009106e9994fdfcd/README.md). The repository opened December 7 and has no tagged release. People outside the app [cannot reply by email yet](https://github.com/leog/chain.cat/commit/a237853462ea0e614bf93019009106e9994fdfcd).

### Deadhop client-go {#deadhop-client-go}

[Deadhop client-go](https://github.com/deadhop/client-go/blob/ed9f7ccbaa23d686d355fcf8712b8329cb47f49c/README.md) is a pure Go client, separate from the service, for creating and checking Bitcoin invoices over Nostr via [ContextVM](/en/topics/contextvm/). [v0.2.0](https://github.com/deadhop/client-go/releases/tag/v0.2.0) adds handling for spam checks returned with capacity errors.

### Conduit Commerce {#conduit-btc-commerce-demo}

[Conduit Commerce Demo 0.1.0](https://github.com/Conduit-BTC/commerce-demo/releases/tag/v0.1.0) pairs a buyer and seller app built from core-commerce templates, with test and real Lightning payment modes. Orders are Nostr events on a local relay, [according to the README](https://github.com/Conduit-BTC/commerce-demo/blob/8ed46ea2d514dce651cde619363c57e34917fc6a/README.md). The demo is not a production marketplace. The shared [core-commerce](https://github.com/Conduit-BTC/core-commerce/blob/2c612ce423a67098a99fa8979b0d26b907b8446a/README.md) library is pre-release and [updated its templates’ payment documentation](https://github.com/Conduit-BTC/core-commerce/commit/2c612ce423a67098a99fa8979b0d26b907b8446a).

### Dripper {#3kz2501-dripper}

[Dripper's first implementation](https://github.com/3kz2501/dripper/commit/3c6606a033743f9c1144509e8fc5f9f790a6b727) filters Nostr feeds and can [publish trained filter recipes to Nostr](https://github.com/3kz2501/dripper/blob/3c6606a033743f9c1144509e8fc5f9f790a6b727/README.md). It is a prototype with no release.

### Ekho {#nerdtyler-ekho}

[Ekho's first implementation](https://github.com/NerdTyler/ekho/commit/ede08b98c6e8fa1f6c480c2b48c31efcee116a0c) copies posts from a source to a Nostr bot and [rehosts their media on Blossom](https://github.com/NerdTyler/ekho/blob/ede08b98c6e8fa1f6c480c2b48c31efcee116a0c/README.md). It is source only and has not been confirmed running.

### Farlo Messenger {#mohamd420-farlo-messenger}

[Farlo Messenger v6.0.0](https://github.com/mohamd420/farlo-messenger/releases/tag/v6.0.0) brings cryptographic, transport and interface changes to this Android messenger. The [v6.0.1 maintenance release](https://github.com/mohamd420/farlo-messenger/releases/tag/v6.0.1) fixes message-selection controls, background calls and Wi-Fi Direct recovery. The [project describes](https://github.com/mohamd420/farlo-messenger/blob/cab17235571f90b6056b2bc61ad2b95da1638d0e/README.md) Nostr relay messaging and offline Bluetooth and Wi-Fi Direct modes. The APK and those capabilities have not been independently tested for this issue.

### Getupcha {#kojira-getupcha}

[Getupcha](https://github.com/kojira/getupcha) is a new browser-room project for live audio and host video. Its [initial implementation uses Nostr relays for encrypted, short-lived signalling, with WebRTC carrying the media](https://github.com/kojira/getupcha/blob/e6d8cd0d7bf06656cdfec14c9c3fd26f821aec6e/README.md). The source landed this week. There is no tagged release, and interoperability has not been tested independently.

### Gitly {#david-jpg123-gitly}

[Gitly](https://github.com/David-jpg123/gitly) is an Android GitHub discovery and social app with Nostr DMs. Its [first public release, v0.6.0, was November 25](https://github.com/David-jpg123/gitly/releases/tag/v0.6.0). The [v0.8.0 feature release](https://github.com/David-jpg123/gitly/releases/tag/v0.8.0) adds signing in with GitHub in the browser and a people discovery view.

### Gruuv {#hardran3-gruuv}

[Gruuv's initial source](https://github.com/hardran3/gruuv/commit/6099d8ca767802e41b1a77163c000d70ddc8282c) is a music sharing and discovery app. It [publishes tracks as Nostr events and mirrors audio to Blossom](https://github.com/hardran3/gruuv/blob/4a31b367e47a1c94926211da8670f098740d93e3/README.md). No release has been verified.

### Hushroom {#hivetalk-hushroom}

[Hushroom](https://github.com/HiveTalk/hushroom/blob/c3637550af99938ef3f400172fe49d6ed8df448f/README.md), formerly Umbra, adopted its new name in [v0.0.5](https://github.com/HiveTalk/hushroom/releases/tag/v0.0.5). It is a [Cordn](/en/topics/cordn/) [MLS](/en/topics/mls/) desktop messenger, not a [Marmot](/en/topics/marmot/) client. [Hushroom v0.0.7](https://github.com/HiveTalk/hushroom/releases/tag/v0.0.7) adds group event cards, a calendar and RSVPs. Its release notes warn that using the same account on two devices or in another Cordn app can break groups. [Hushroom 0.0.8](https://github.com/HiveTalk/hushroom/releases/tag/v0.0.8) migrates the account folder and database name at first start; the publisher recommends a backup before upgrading. It checks for new releases at startup and normalizes Cordn links.

### Imemory {#joejoh4s-imemory}

[Imemory](https://github.com/joejoh4s/Imemory) published a source snapshot of an image-first Nostr app designed around [user-signed posts, comments, likes and follows](https://github.com/joejoh4s/Imemory/blob/40f70046c8ee2d889c055f9900e9edd480b193a3/README.md). The repository includes a Go relay using khatru and PostgreSQL, but the web UI is incomplete and cannot be built or run from the snapshot.

### Kanban by Formstr {#formstr-hq-kanban}

[Kanban by Formstr](https://github.com/formstr-hq/kanban) is a standalone project workspace for public and encrypted boards. Its [README describes reopening existing Formstr boards with the same identity on overlapping relays](https://github.com/formstr-hq/kanban/blob/4518db8250aca9f3f34064d54b7f59e80a5b02ab/README.md). The repository [opened December 3](https://github.com/formstr-hq/kanban/commit/1bdb1556400ed2ddfb024f364655a8d7eeaceb3e), and the [workspace source was merged December 6](https://github.com/formstr-hq/kanban/commit/4518db8250aca9f3f34064d54b7f59e80a5b02ab). No tagged release has been published.

### KChat {#marleys439-kchat}

[KChat 1.3.0](https://github.com/MarleyS439/kchat/releases/tag/v1.3.0) is the first public release of a proprietary KDE Plasma client. It combines nearby BitChat-compatible Bluetooth LE mesh chat with regional Nostr channels, according to the [project README](https://github.com/MarleyS439/kchat/blob/92df7086be1775668b32af0e2edb8d4667975575/README.md). The publisher's notes are the only source for its interoperability claims.

### lightning-identity-startos {#start9-community-lightning-identity-startos}

[Lightning Identity 0.1.4:0](https://github.com/Start9-Community/lightning-identity-startos/releases/tag/v0.1.4_0) is Start9 Community's first community registry release for LND. The [README](https://github.com/Start9-Community/lightning-identity-startos/blob/e64e13af75bc1c2d874c4609e39c8058cdc732e8/README.md) lists [NIP-05](/en/topics/nip-05/) identities, [NIP-57](/en/topics/nip-57/) zap receipts, a built-in relay, and [Nostr Wallet Connect](/en/topics/nip-47/) with permissions and budgets set per connection.

### napplets.bignot.es {#sandwichfarm-napplets-bignot-es}

Source only. On Dec 4 Bignot.es moved its longform composer, reader, listen, and writer-card modules into the standalone [napplets.bignot.es repository](https://github.com/sandwichfarm/napplets.bignot.es) ([separation commit](https://github.com/sandwichfarm/napplets.bignot.es/commit/4f27f54ba07e9dce39ad2383f523fc7e4a4706c6)). The modules are [napplets](/en/topics/nip-5d/) under a proposed NIP-5D. A [developer-signed NIP-89 handler](https://njump.me/6ebf574c0c3f95c2796a80127e24b1c7a4224863c9c567d4db79a95900392c56) corroborates the repository.

### ngit-mcp {#welliv-ngit-mcp}

Source only. [ngit-mcp](https://github.com/welliv/ngit-mcp) is a new MCP connector for git over Nostr. According to its [README](https://github.com/welliv/ngit-mcp/blob/b314ade3b792978a6fdfb8c531833607fdb3c99d/README.md), it uses its own signer and is read-only by default. Recent work adds [onboarding with a NIP-49 passphrase backup](https://github.com/welliv/ngit-mcp/commit/5abb444c198ba08b9a850e066ff4805c19b842ed).

### nosra {#kojira-nosra}

Source-only prototype with no release. [Nosra](https://github.com/kojira/nosra) is an iOS client for public [NIP-28](/en/topics/nip-28/) chat built on a Swift and Rust core. It adds a [nostrdb channel store](https://github.com/kojira/nosra/commit/7dd203e32f3410268158ec76e04395390738ec98) and [relay-cluster selection](https://github.com/kojira/nosra/commit/b574b275ea55f00e78410065afcc16b19f1c2956). December 8–9 source [renames the app to Nosnya](https://github.com/kojira/nosnya/commit/164a9cc0377ed3f6c4a7a5b559c64446bd2a4aae) and adds [remote-signer login](https://github.com/kojira/nosnya/commit/dc2c481383d3e9431d6b45823e91240a17bd2b4e) through [NIP-46](/en/topics/nip-46/), [photo posting](https://github.com/kojira/nosnya/commit/bd92d73fb474e3fda29003e5fc41780c6652953b) through [Blossom](/en/topics/blossom/), [zaps](https://github.com/kojira/nosnya/commit/ea13c572b20e9e2f31116d9c009bab1b215781f5) through [NWC](/en/topics/nip-47/) or a wallet app, and [deletion handling](https://github.com/kojira/nosnya/commit/e9da55d31773801f07137a8bf7660e23754eeddd) for [NIP-09](/en/topics/nip-09/) deletions. No tagged release was collected.

### nostr-bunker-relay {#nogringo-nostr-bunker-relay}

Source only. [nostr-bunker-relay](https://github.com/nogringo/nostr-bunker-relay/blob/e3b83b7012a931c172157bab7c35c13eb2fa14d7/README.md) is a strfry fork that carries only [NIP-46](/en/topics/nip-46/) traffic. Recent commits [configure Docker image publication](https://github.com/nogringo/nostr-bunker-relay/commit/c219d9e2be25258e36211e4837f040189f759db5) and [update the deploy script](https://github.com/nogringo/nostr-bunker-relay/commit/6bf7864787f370fd058563914c74462ed9a54d53). There are no deployment measurements yet.

### nostr-dm-backup-delete {#mattn-nostr-dm-backup-delete}

Source only. mattn's [nostr-dm-backup-delete](https://github.com/mattn/nostr-dm-backup-delete/commit/d77811d68231594af9addea4ad68e8fb2443730b) saves [NIP-04](/en/topics/nip-04/) and [NIP-17](/en/topics/nip-17/) direct messages to a local file and then asks relays to delete them. The [README](https://github.com/mattn/nostr-dm-backup-delete/blob/d77811d68231594af9addea4ad68e8fb2443730b/README.md) is the reference for usage. Relays may not honor these requests, so deletion is not guaranteed.

### nostr-push {#ikuradon-nostr-push}

Source only. [nostr-push](https://github.com/ikuradon/nostr-push) is a draft notification protocol and SDK for Nostr clients built on standard Web Push. Its schemas are described in the [README](https://github.com/ikuradon/nostr-push/blob/6603facee4c43785caf52fbf7742692aca5b09da/README.md). Recent SDK documentation covers [browser lazy loading](https://github.com/ikuradon/nostr-push/commit/7b71cbc966777648c07159ba4ec1db38633455a2) and [timeout handling](https://github.com/ikuradon/nostr-push/commit/b73eaacc63b149a2767470609b6f7b47fab08392). Interoperability and deployment have not been independently confirmed.

### nostr-radio-kit {#smartalb-nostr-radio-kit}

[Nostr Radio Kit](https://github.com/SmartALB/nostr-radio-kit) uses an Android remote to control Internet radio over [NIP-17](/en/topics/nip-17/) messages. The publisher released [v1.1.0](https://github.com/SmartALB/nostr-radio-kit/releases/tag/v1.1.0) with an English and German interface and a signed APK, then [v1.2.0](https://github.com/SmartALB/nostr-radio-kit/releases/tag/v1.2.0) with a home screen widget. A later commit adds an [optional standalone daemon](https://github.com/SmartALB/nostr-radio-kit/commit/298b2a61254e4af4388dd91dddf23eb8cce9d221).

### nostr-verify {#snowcait-nostr-verify}

[nostr-verify v1.0.0](https://github.com/SnowCait/nostr-verify/releases/tag/v1.0.0) is the first release of a WASM library for verifying events in JavaScript and TypeScript ([README](https://github.com/SnowCait/nostr-verify/blob/aff3210255a0b22cf0e7b7ef8d24016bfd55337c/README.md)). The existing [nostr-library-benchmarks](https://github.com/SnowCait/nostr-library-benchmarks/commit/f63e68757899c6e2fa917a25dba81a71743fd684) project now includes it in its comparisons. This entry makes no claim about its speed.

### nostrkey.server.relay.source-code {#humanjavaenterprises-nostrkey-server-relay-source-code}

Source only. The [NostrKey relay](https://github.com/HumanjavaEnterprises/nostrkey.server.relay.source-code/blob/886a89f9ca3bc63d137801a04756b73381c205d2/README.md) is a self-hosted Node.js relay taken out of the NostrKey remote-signing service. It is [private by default](https://github.com/HumanjavaEnterprises/nostrkey.server.relay.source-code/commit/d5c3965b43e71882d316bf9f5cc6c138c1774992) but [still permits public profiles, relay lists and ephemeral events](https://github.com/HumanjavaEnterprises/nostrkey.server.relay.source-code/commit/886a89f9ca3bc63d137801a04756b73381c205d2).

### nostrwire {#darashi-nostrwire}

Unreleased. [nostrwire](https://github.com/darashi/nostrwire) is a Sans-I/O codec that handles Nostr protocol messages for relays and clients without depending on a socket. The [README](https://github.com/darashi/nostrwire/blob/4c4cf21f73c2e6999d04db4441614949c102461a/README.md) lists typed [NIP-01](/en/topics/nip-01/) messages and filters, plus event verification.

### nwc-telegram-paywall {#rolznz-nwc-telegram-paywall}

[NWC](/en/topics/nip-47/) Telegram Paywall is new, source-only code that uses Nostr Wallet Connect to receive Lightning payments and issue one-use Telegram group invite links, as described in the [project README](https://github.com/rolznz/nwc-telegram-paywall/blob/287ec73ff94144ff9ebd0247fa7d6ee68648a5a6/README.md). Recent commits add a [new page design and app icon](https://github.com/rolznz/nwc-telegram-paywall/commit/4a0674e65161a205525d89c781bca2fec5216f11). There is no tagged release yet.

### ona {#galetaire-ona}

[Ona](https://github.com/galetaire/ona) is a newly discovered, email-like [NIP-17](/en/topics/nip-17/) client for Umbrel with an Android companion. Version commits enable [public relays on the Umbrel](https://github.com/galetaire/ona/commit/c61f262caf6239c58c0680b43c66e84a5efa4611) and [your profile name on the phone](https://github.com/galetaire/ona/commit/53c9418baec7d673cee71bdc3589f8ebd2b585ab), and the repository adds [Cc/Bcc](https://github.com/galetaire/ona/commit/c12395a9f3f8c98eed3dced332a2782d3375fbc9). These were source commits; December 9 brought Windows beta installers in [0.1.0](https://github.com/galetaire/ona/releases/tag/windows-v0.1.0), [0.1.1](https://github.com/galetaire/ona/releases/tag/windows-v0.1.1) and [0.1.2](https://github.com/galetaire/ona/releases/tag/windows-v0.1.2), with in-app updates and notification settings. The installers are unsigned.

### open-invite {#jacksondean17-open-invite}

Open Invite is new, source-only code for [serverless, encrypted party invitations over public Nostr relays](https://github.com/jacksondean17/open-invite/commit/311b53512efa8cdfa2e6fdfc1a9981f9f58ffc04). A follow-up commit adds [lasting identities, an invite inbox and personal backups](https://github.com/jacksondean17/open-invite/commit/de9a0e32fa0bb0ac10e175f2d21734e8081d2293). The README links a live site, but its deployment and encryption have not been independently verified for this issue.

### our-nostr-chat {#fernandodeoliveiramd-our-nostr-chat}

Dunas Chat is a new Nostr PWA with a WhatsApp-style text and link interface for closed groups, published in its [first commit](https://github.com/fernandodeoliveiramd/our-nostr-chat/commit/66905436600eb3be288b7efe4fe8942512498803) and [README](https://github.com/fernandodeoliveiramd/our-nostr-chat/blob/66905436600eb3be288b7efe4fe8942512498803/README.md). It is source only and does not show that private groups are secure.

### Plexus {#fixbt703-arch-plexus}

[Plexus](https://github.com/fixbt703-arch/Plexus/blob/ac62efd98efcfa61d4af7df19ffbe158b620ff9c/README.md) is a Windows messenger, new on December 3, that offers relay-based end-to-end encryption and direct WebRTC communication. The publisher's releases through [v1.0.11](https://github.com/fixbt703-arch/Plexus/releases/tag/v1.0.11) add group message avatars, and [v1.0.10](https://github.com/fixbt703-arch/Plexus/releases/tag/v1.0.10) adds group profiles. Its security claims have not been verified.

### print-portal {#hzrd149-print-portal}

Print Portal provides private remote printing through CUPS over [ContextVM](/en/topics/contextvm/) and Nostr. It is a print service, not a relay. Its first release, [v0.1.0](https://github.com/hzrd149/print-portal/releases/tag/v0.1.0), was followed by [v0.2.0](https://github.com/hzrd149/print-portal/releases/tag/v0.2.0), which requires explicit operator ownership, according to the [README](https://github.com/hzrd149/print-portal/blob/5bc6803c0b213c2ddad60e446267e7189b04c1f5/README.md).

### quiet-evidence-garden {#bryanmatthewsimonson-quiet-evidence-garden}

Quiet Evidence Garden is new, source-only code that keeps evidence locally and offers [optional encrypted Nostr and Blossom backups](https://github.com/bryanmatthewsimonson/quiet-evidence-garden/blob/5b7dc4a9f14e7f66b3eae033357e7926c7cc0d19/README.md). Recent commits [split long transcripts into relay-sized parts](https://github.com/bryanmatthewsimonson/quiet-evidence-garden/commit/35863bbfaf250d70b1ca9b8271f1977e669a9f14) and [sync transcripts across restored devices](https://github.com/bryanmatthewsimonson/quiet-evidence-garden/commit/172c10f007131bb3ee17224cb13a50cf798a0a8f). Its legal value and privacy guarantees have not been verified.

### respchat {#juancamp7777-respchat}

Respchat is an early browser prototype for [ephemeral chat by geographic area over Nostr](https://github.com/juancamp7777/respchat/commit/c45c12041c6187d41c257e9904001c5fb5e082a2). It uses kind 20000 geohash groups and, according to the [README](https://github.com/juancamp7777/respchat/blob/5fe439d47abd10954aedabafdf3eda7d74c7a438/README.md), explicitly does not use a Bluetooth mesh. A merged change adds an [Apple-style panel](https://github.com/juancamp7777/respchat/commit/7eb8da533545eb4e66d32ea1f41a64c877e8e946).

### Tipgram {#lnbits-tipgram}

[Tipgram](https://github.com/lnbits/tipgram) is a source-only [LNbits extension for Lightning tips in Nostr conversations](https://github.com/lnbits/tipgram/blob/b5f1f5be50f1173b3195a4d342e4353e484d5aaf/README.md). Its December 8 commit adds [fiat-denominated tips and private receipts for recipients](https://github.com/lnbits/tipgram/commit/b5f1f5be50f1173b3195a4d342e4353e484d5aaf). Later source changes [support up to 16 relays per bot](https://github.com/lnbits/tipgram/commit/fa7110ed75aac09c69826d3b07c9582678daec86), [share relay connections across chats](https://github.com/lnbits/tipgram/commit/ade15a57ce682bef82f9e4940666392120faa27f) and [schedule recovery per relay](https://github.com/lnbits/tipgram/commit/739b0146ad6a38cc42280b5a96a3c30ca5260df6).

### Wubl {#sandwichfarm-wubl}

[Wubl](https://github.com/sandwichfarm/wubl) is an experimental music workstation whose [instruments and effects run as sandboxed applets under the proposed NIP-5D](https://github.com/sandwichfarm/wubl/blob/c61054b292dd739ffb7195ae67582ace94afa937/README.md). Its shell uses [kehto](https://github.com/sandwichfarm/wubl/blob/c61054b292dd739ffb7195ae67582ace94afa937/packages/host/package.json). Development began December 1, and this week brought improvements to the editing interface, including the [minimum viewport handling](https://github.com/sandwichfarm/wubl/commit/c61054b292dd739ffb7195ae67582ace94afa937). There is no tagged release or independently tested installation.

## Protocol and Spec Work

### NIP-81 Proposes Post-Quantum Event Signatures {#nostr-protocol-nips-2575}

[NIP-81](/en/topics/nip-81/), [opened December 9](https://github.com/nostr-protocol/nips/pull/2575), proposes post-quantum event signatures while preserving Nostr’s 32-byte public-key field and self-contained event verification. It describes pure and hybrid ML-DSA signature suites, leaving identity migration and payload encryption to companion proposals. It remains open.

### Marmot Draft Adds Hybrid Account-Identity Proofs {#marmot-protocol-marmot-554}

The December 9 [Marmot](/en/topics/marmot/) [draft merge](https://github.com/marmot-protocol/marmot/pull/554) extends the post-quantum draft with hybrid account-identity proofs. This is specification work.

### Marmot Draft Defines Post-Quantum Welcome Envelopes {#marmot-protocol-marmot-553}

A separate December 9 [Marmot](/en/topics/marmot/) [draft merge](https://github.com/marmot-protocol/marmot/pull/553) defines post-quantum Welcome envelopes within ordinary [NIP-59](/en/topics/nip-59/) gift wrapping. Released client adoption was not established.

### Marmot Draft Updates Push Notifications for Hybrid Group Membership {#marmot-protocol-marmot-555}

The December 9 [Marmot](/en/topics/marmot/) [push-notification v2 draft merge](https://github.com/marmot-protocol/marmot/pull/555) describes hybrid token protection and proofs tied to current group membership. It is a specification change, with no released implementation confirmed.

### Rotatable Identities Proposal Separates Root and Working Keys {#nostr-protocol-nips-2566}

The [rotatable identities proposal](https://github.com/nostr-protocol/nips/pull/2566), opened December 3, separates a long-lived root identity from replaceable signing and encryption keys. Its goal is staged migration that stays compatible with existing [NIP-01](/en/topics/nip-01/) identities. Custody and compatibility choices remain open, and the proposal is not merged.

### Alternative Post-Quantum Proposal Uses a Migration Cutoff {#nostr-protocol-nips-2567}

The [alternative post-quantum migration proposal](https://github.com/nostr-protocol/nips/pull/2567), opened December 3, builds on the incremental account migration proposal. It describes a parallel binary protocol and a planned cutoff after which upgraded clients ignore legacy JSON events from [NIP-01](/en/topics/nip-01/). This is a competing design, not a settled NIP.

### Bitcoin Block-Height Timestamps Proposal {#nostr-protocol-nips-2568}

The [block-height timestamps proposal](https://github.com/nostr-protocol/nips/pull/2568), opened December 3, adds optional block-height metadata. It treats a self-reported height differently from an optional block hash, which sets an earliest possible time for the event. That complements the latest-possible-time attestation from [NIP-03](/en/topics/nip-03/). The proposal excludes private events and anonymous zaps.

### OpenTimestamps Attestation Binding Revision {#nostr-protocol-nips-2569}

The [OpenTimestamps attestation binding revision](https://github.com/nostr-protocol/nips/pull/2569), opened December 4, would strengthen how [NIP-03](/en/topics/nip-03/) timestamp attestations bind to the signed events they cover. The proposal is still open and has not been merged into the specification.

### Opt-In HTML for Rich Notes {#nostr-protocol-nips-2570}

The [opt-in HTML proposal for rich notes](https://github.com/nostr-protocol/nips/pull/2570), opened December 5, defines a restricted HTML format with sanitization rules and a plain-text fallback. The proposal leaves compatibility and a possible separate kind open for discussion. Background on note events is in [NIP-01](/en/topics/nip-01/).

### Relay Information Documents Could Advertise STUN Services {#nostr-protocol-nips-2572}

The [STUN advertisement proposal](https://github.com/nostr-protocol/nips/pull/2572), opened December 6, extends [NIP-11](/en/topics/nip-11/) relay information documents so relays can list STUN services that help set up WebRTC connections. A listed service does not guarantee a working connection. The proposal is not merged.

### Author Archive Relay List Separates Public History From Outbox {#nostr-protocol-nips-2573}

The [author archive relay list proposal](https://github.com/nostr-protocol/nips/pull/2573), opened December 6, lets an author opt in to naming a few public archival relays. These are separate from [NIP-65](/en/topics/nip-65/) read and write relays and from private relay storage. The proposed kind is tentative, and archived history may still be incomplete.

### Torrent Peer Discovery Proposal Differs From Indexing {#nostr-protocol-nips-2574}

The [torrent peer discovery proposal](https://github.com/nostr-protocol/nips/pull/2574), opened December 7, would let users announce that they have a torrent available so others can find direct peers. It uses a SHA-256 profile that does not work with conventional v1 SHA-1 infohashes. [NIP-35](/en/topics/nip-35/) covers searchable index metadata instead. The proposal is not merged.

### Unix Socket Signing Proposal Adds Accounts {#nostr-protocol-nips-2565}

The [Unix socket signing proposal](https://github.com/nostr-protocol/nips/pull/2565), opened December 3, replaces a 2025 draft closed December 2. Local programs ask a signer for signatures over a Unix domain socket. A login selects an account, as in [NIP-55](/en/topics/nip-55/). Every request names that account. The proposal also defines disconnect and ping. The author reports interoperability tests, but the proposal remains open.

### Napplet Intercommunication Draft Makes Channel Limits Explicit {#napplet-naps-162}

The [napplet intercommunication draft](https://github.com/napplet/naps/pull/162) was merged December 6. NAP-INC now requires a channel that reaches a resource limit to close with a stated reason when messages cannot be delivered. Delivered values must be equal under the projection value model. The wire format is unchanged, and the web value model is still unresolved. See [napplets](/en/topics/nip-5d/).

### Napplet Rendezvous Draft Proposes Cross-Shell Live Sessions {#napplet-naps-163}

The [napplet rendezvous draft](https://github.com/napplet/naps/pull/163), opened December 3, proposes a shared live-session interface and a baseline wire profile. Co-editors, whiteboards and games could then connect across independent shells. The shell controls consent and network policy, and local communication stays with NAP-INC. See [napplets](/en/topics/nip-5d/).

### Marmot Draft Adds a Multi-Ciphersuite Profile {#marmot-protocol-marmot-542}

The [multi-ciphersuite profile](https://github.com/marmot-protocol/marmot/pull/542) was merged December 7. Support for the classical [MLS](/en/topics/mls/) suite stays mandatory, and a provisional hybrid post-quantum suite is registered as recommended. Group setup picks a suite that all initial invitees support. This is draft specification work, not a released implementation or a final IANA allocation. See [Marmot](/en/topics/marmot/).

### Marmot Draft Supports External Ratchet-Tree References {#marmot-protocol-marmot-543}

The [external ratchet-tree reference draft](https://github.com/marmot-protocol/marmot/pull/543) was merged December 7. When a Welcome would exceed relay size limits and every invitee advertises support, the ratchet tree can be sent separately in encrypted form. The reference is protected with [MLS](/en/topics/mls/) epoch material, which keeps large hybrid-suite invitations practical. See [Marmot](/en/topics/marmot/).

### Marmot Draft Permits Per-Suite KeyPackage Publication {#marmot-protocol-marmot-544}

The [per-suite KeyPackage publication draft](https://github.com/marmot-protocol/marmot/pull/544) was merged December 7. It gives each logical device extra suite-specific slots, so a device can offer both supported suites without one publication replacing the other. Pairing and private invitation KeyPackages were also revised. See [Marmot](/en/topics/marmot/).

### Marmot Draft Widens Device-Group Components and Adds Recovery Keys {#marmot-protocol-marmot-545}

The [device-group encoding and recovery-key draft](https://github.com/marmot-protocol/marmot/pull/545) was merged December 7. It raises device-group key and signature encoding limits to fit larger hybrid cryptographic material, while keeping the existing small classical encodings. It also defines a new recovery-key draft. Implementations on different draft revisions are not guaranteed to interoperate. See [Marmot](/en/topics/marmot/).

### Marmot Draft Specifies Ciphersuite Upgrades for Existing Chats {#marmot-protocol-marmot-546}

The [existing chat ciphersuite upgrade draft](https://github.com/marmot-protocol/marmot/pull/546) was merged December 7. It defines an [MLS](/en/topics/mls/) ReInit transition that moves ordinary chats into a successor group with authenticated continuity. Device groups are excluded and use reset and relinking instead. No released support for migration is implied. See [Marmot](/en/topics/marmot/).

### Marmot Draft Proposes a Defined KeyPackage Clock Lead {#marmot-protocol-marmot-541}

The [KeyPackage clock lead clarification](https://github.com/marmot-protocol/marmot/pull/541), opened December 4, proposes one shared maximum for how far ahead a device can date its own KeyPackage publication. Implementations would then not need to pick different limits. It is still open, not a merged rule. See [Marmot](/en/topics/marmot/).

## NIP Deep Dive: Media metadata outside relays: NIP-68 and NIP-35 {#media-metadata-outside-relays}

Two draft, optional NIPs describe files hosted outside Nostr relays. [NIP-68](/en/topics/nip-68/) defines picture posts whose images sit on external hosts. [NIP-35](/en/topics/nip-35/) defines torrent listings whose payloads move over BitTorrent. In both cases the signed event holds metadata about bytes stored somewhere else, so a client has to distinguish a signed claim from a verified download. The pinned [NIP-68](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/68.md) and [NIP-35](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/35.md) texts are separate specifications. Each has its own event format.

### NIP-68: picture events that reference hashed external images {#nip-68}

Vitor Pamplona introduced picture-first feeds on 2024-10-27 in [commit 66c5cc6](https://github.com/nostr-protocol/nips/commit/66c5cc637f118add2d2cade2210d21da7e25917b). The [current spec](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/68.md) defines kind 20 for clients where the picture is the main part of the experience. An event has a `title` tag, a description in `.content` and one or more `imeta` tags. Several `imeta` entries mean several pictures shown as one post. An entry can carry a URL, MIME type, dimensions, alt text, an optional SHA-256 `x` hash, `fallback` URLs and `annotate-user` positions. The accepted types are APNG, AVIF, GIF, JPEG, PNG and WebP. The spec also says kind 20 can share a feed with kind 22 short vertical videos from [NIP-71](/en/topics/nip-71/). Kind 20 falls in the regular range of [NIP-01](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/01.md), so it is not addressable. Each post is its own event and does not replace an earlier one.

The public event below was created at 12:40:42 UTC on December 7. It was retrieved from nos.lol, its signature was verified, and it can be viewed on [njump](https://njump.me/nevent1qqszql5kyymw4t2h24rh4zygcx5fyg3x5ysurtrgvdlkzju8xygda5qpp4mhxue69uhkummn9ekx7mqeqp06w). It is reproduced exactly:

```json
{
  "kind": 20,
  "id": "207e962136eaad5755477a8888c1a8922226a121c1ac68637f614b873110ded0",
  "pubkey": "3d5ffa91f5c8c13d0bc82ecfe2e546020b3d51763333589829c9c3fdc24fe74a",
  "created_at": 1796647242,
  "tags": [
    [
      "imeta",
      "url https://alpaca.blossom.band/337fd3d477281fe29fe472f65a616e7cec5f09e8e719ed4c0a0dc28c82bbb748.jpg",
      "m image/jpeg",
      "x 337fd3d477281fe29fe472f65a616e7cec5f09e8e719ed4c0a0dc28c82bbb748",
      "dim 4080x3072"
    ],
    [
      "title",
      "Mialuna"
    ],
    [
      "published_at",
      "1796647242"
    ],
    [
      "t",
      "winter"
    ],
    [
      "t",
      "frost"
    ]
  ],
  "content": "#winter #frost",
  "sig": "57538908c6cc0fdd6a436bdcf4ea6327c0fbb17d202190a4cbe5faa399277281456d07d9573855d92f7a1e96b9891c3ccac3506bdf7d3dd8c569303bfb55f134"
}
```

The single `imeta` entry lists a JPEG URL, a MIME type, an `x` hash and `dim 4080x3072`, and the URL path contains the same hash. The file was downloaded and checked. Its SHA-256 matched the `x` value and its dimensions were 4080x3072, so both agree with the signed tags. The event has no `alt` and no top-level `m` or `x` tags. It also adds a `published_at` tag that the [NIP-68 example](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/68.md) does not include. Clients should expect some metadata to be missing and some to be extra.

The signature covers the event metadata, including the image hash. If the hash matches, the fetched bytes are the ones the publisher described. A match does not show that the host will keep serving the file or who made the image. Relays store the event, not the JPEG. The optional relay URL in `p` tags helps clients find Nostr events, not images. Under the [spec](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/68.md), a careful client checks the event ID and signature, compares the hash before trusting a download, renders only the listed image types and respects `content-warning`. It can also use `dim`, thumbhash or blurhash to hold layout space before the full file loads. Full-size images and `fallback` URLs add bandwidth and extra requests to external hosts.

Three applications show the format in use. [Unfiltered Android](https://github.com/dmcarrington/unfiltered/blob/2094d6d3a541bc418c41309b3c2f15235c251165/app/src/main/java/com/nostr/unfiltered/viewmodel/CreatePostViewModel.kt#L647-L680) publishes a kind 20 event along with a kind 1 note for compatibility, and its feed fetches both. [Zappix](https://github.com/derekross/zappix/blob/026ca3a6ac659ed524657ec8873d515a57e5f18a/src/hooks/useImagePosts.ts#L37-L53) queries kind 20 picture events. [nostr.blue](https://github.com/patrickulrich/nostr.blue/blob/c74fa5031eace823dbc8506ec6a1985e3d171a34/src/routes/photos/home.rs#L368-L451) requests kind 20 for its following and global photo feeds.

### NIP-35: torrent index entries that contain no torrent files {#nip-35}

kieran added the current Torrents text on 2024-04-14 in [commit 824d0b7](https://github.com/nostr-protocol/nips/commit/824d0b7eacceed0dd4ae3d3a4225f6c9722d05c2). Other proposals had held the number before; the [topic page](/en/topics/nip-35/) records Draft Wraps moving to [NIP-37](/en/topics/nip-37/). The [spec](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/35.md) defines kind 2003 as a torrent index with enough information to search for content and build a magnet link. It states that no torrent files exist on Nostr. The tags are a title, an `x` hash, repeated `file` entries with path and size, optional `tracker` URLs, category `t` tags and `i` prefixes such as `tcat`, `newznab` and `imdb`. Kind 2004 comments work like kind 1 and follow [NIP-10](/en/topics/nip-10/) tagging. Both kinds are regular under [NIP-01](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/01.md).

The torrent `x` tag identifies different data from the [NIP-68](/en/topics/nip-68/) image hash. In NIP-68, `x` hashes the image file directly, so a client can check downloaded bytes against it. In NIP-35, `x` is a BitTorrent v1 infohash, the value used in `magnet:?xt=urn:btih:` links described in [BEP 53](https://www.bittorrent.org/beps/bep_0053.html). It identifies the torrent's encoded info dictionary, not any single file inside the torrent.

A valid signature authenticates the listing’s signing key. It does not prove that the names, sizes or categories are accurate, that any peers are online, or that the content is lawful or safe. Relay hints lead to the event and its comments, not to peers or payloads. Opening a magnet link hands control to a BitTorrent client, and the transfer can reveal network metadata to trackers and peers. A client should therefore ask the user before starting it. Following the [spec's model](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/35.md), clients should verify IDs and signatures, check that sizes are plausible, render descriptions safely and consider whether they trust the publisher. Relays store only small metadata events, and the work of transferring files falls on peers.

Two implementations were inspected. noStrudel's [torrent list](https://github.com/hzrd149/nostrudel/blob/51889de6e5a0dbe9b427b5afbfd693a348477b7a/src/views/torrents/index.tsx#L70-L86) requires a nonempty title and hash and filters by category. Its [metadata helper](https://github.com/hzrd149/nostrudel/blob/51889de6e5a0dbe9b427b5afbfd693a348477b7a/src/helpers/nostr/torrents.ts#L19-L70) accepts two spellings of the hash tag, displays file sizes and builds the magnet URI from its own tracker list. Its [row renderer](https://github.com/hzrd149/nostrudel/blob/51889de6e5a0dbe9b427b5afbfd693a348477b7a/src/views/torrents/components/torrent-table-row.tsx#L59-L75) shows the listing and an external link. [Magnetar](https://github.com/Awake-Devel/magnetar/blob/bee655949349b6260aad34d87a391a1d12523eeb/crates/core/src/ingest.rs#L56-L99) checks that events are intact and parseable, then indexes signed torrent listings and related comments with its [parser](https://github.com/Awake-Devel/magnetar/blob/bee655949349b6260aad34d87a391a1d12523eeb/crates/core/src/nip35.rs). Moderation and trust policy are left to each implementation.

### How the two formats relate

Photo feeds use a signed URL and optional byte hash for direct image retrieval. Torrent listings instead identify a separately distributed file collection. Keeping metadata in Nostr and file transfers outside it lets clients choose their own storage and transfer systems, while availability depends on those external systems. The [picture specification](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/68.md) and [torrent specification](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/35.md) leave those transport choices distinct.
