---
title: "Nostr Compass #55"
date: 2026-12-30
publishDate: 2026-12-30
draft: false
type: newsletters
---

**This week:** [NAAN](#dergigi-naan) published its first Linux packages for capturing pages, with options to publish signed capture receipts on Nostr and store copies on [Blossom](/en/topics/blossom/). [Accanto](#detlev-funke-accanto) offers private chat over user-chosen Nostr relays and Bluetooth discovery on Android. [Polaroids](#polaroids) is a web scrapbook for sharing photos in Nostr posts and uploading through Blossom.

## Top Stories

### NAAN {#dergigi-naan}

NAAN debuted x86-64 Linux packages December 27 ([v0.20.0-rc.1](https://github.com/dergigi/naan/releases/tag/v0.20.0-rc.1)), reaching stable [v0.26.0](https://github.com/dergigi/naan/releases/tag/v0.26.0) with an archiving daemon and CLI plus a local dashboard. Starting local-only, nodes store pages or opt into publishing [Blossom](/en/topics/blossom/) copies and Nostr receipts (separate daemon signing key, no availability guarantees). Through [node customization](https://github.com/dergigi/naan/blob/v0.26.0/README.md#customize-your-node), operators pick relays and Blossom servers while reviewing public-archiving scope. Request policy allows the owner (alone or with Nostr follows) or anyone. Dashboard NIP-05 lookup previews and pins the owner pubkey so domain changes cannot silently alter policy.

### Accanto {#detlev-funke-accanto}

[Accanto v0.2.0.204](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.204) adds direct WebRTC video-call send controls (resolution/compression) and Android cross-app picture-in-picture, keeping audio when dismissed. Earlier, Android background reception began [checking other relays](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.190) after drops despite an online replacement and [auto-enabled once](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.198) if disabled, honoring later opt-outs. [v0.2.0.182](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.182) routes web/Android private chat via user-chosen Nostr relays and adds Android [Bluetooth nearby discovery](https://github.com/detlev-funke/accanto/blob/v0.2.0.182/README.md#get-to-know-people-near-you). [v0.1.0.113](https://github.com/detlev-funke/accanto/releases/tag/v0.1.0.113) lists an Android APK with opt-in encrypted contact and group sync across same-account-key devices. Personal data syncs too. Another running device supplies missed data after long offline periods, while requested two-week retention is relay-dependent.

### Polaroids {#polaroids}

The [Polaroids](https://njump.me/1aa439727d4c39d2a3dfebec03ed19f3c592f247960b11bc11b6e16190f97c5e) web scrapbook publishes kind 20 photo posts with [Blossom](/en/topics/blossom/) uploads and albums. Optional sharing targets mutual follows and needs a compatible signer.

## Tagged Releases

### Bookshelf {#decent-newsroom-bookshelf-app}

Bookshelf's tagged [v0.3.0](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.3.0) Android prerelease source covers [EPUB import](https://github.com/decent-newsroom/bookshelf-app/commit/84d7e0ef9f103dfc2d329d889ed3208239629f02) and [reader controls](https://github.com/decent-newsroom/bookshelf-app/commit/cd8acf52662bda977ea3f2d10873c22fe58ca247), listing two source archives only. Confirmed Android assets and a [signed announcement](https://njump.me/nevent1qqswuqwfgftcmjjlm0fx3du9dc83cefal2njfd8qnjp3eufg6tgfl4gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkwknhs) refer to [v0.2.9](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.9), which improves offline opening and refresh for relay-backed books, caches opened books outside My Books under configurable storage limits, and removes the per-book snapshot cap. Earlier, [v0.2.7](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.7) listed a versioned APK and AAB adding default-off signed [kind-1985 personal labels](https://github.com/decent-newsroom/bookshelf-app/commit/22d03ac87d2484f4937e58ac9c4391063f5f9cfa) synced across same-key clients separately from publisher metadata, plus [community bookshelf discovery](https://github.com/decent-newsroom/bookshelf-app/commit/4b19c175a294e74457bdaa9aa3428f4a868b367b) from relay-backed directories with a choice to follow book and chapter relay hints. Subsequent v0.2.8 and v0.2.9 changes refine filtering and resolution of records missing from initially queried relays. Separate merged web/server source in [commit c7c84c7](https://github.com/decent-newsroom/newsroom/commit/c7c84c7600ddb05f5f009f6ef82fcd0392b2be03) and [commit cae3961](https://github.com/decent-newsroom/newsroom/commit/cae3961b13169e4dbb07ad115dfd45069359f412) keeps supported kinds in local Bookshelf state and lets the browser re-fetch missing reader records.

### Kinko-Desktop {#gitraijin-kinko-desktop}

Kinko Desktop [v0.1.0](https://github.com/gitraijin/Kinko-Desktop/releases/tag/v0.1.0) is a beta command-line companion to the Kinko Nostr signer on Linux and macOS. It supports per-app rules and [NIP-46](/en/topics/nip-46/) approvals for remote signing. The release includes Android backup restore.

### Alexandria {#humansinstitute-alexandria-android}

Alexandria shipped its first-party signed, notarized [Mac v0.2.0-build.18](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.18) app. [Build 19 adds one-time private book and shelf snapshots](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.19) for selected follows. Snapshots cover libraries too. The published [v0.2.0-build.20 universal DMG](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.20) lets publishers review private shares by reader and keeps resolving followed profiles after failed batches, with signing not independently verified. The [signed](https://njump.me/nevent1qqsq76lluvglyc6tfx0csmxu26prq3ejl0ce4yehp92ggv8kp36lr6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8ppyrr) Android [v0.7.2 release](https://github.com/humansinstitute/alexandria-android/releases/tag/v0.7.2) sends a private one-time EPUB to a Nostr follow, searching known profile names or public keys to confirm the recipient.

### Kyrn {#libro-society-kyrn-android}

[Kyrn v1.2.0](https://github.com/LiBro-Society/kyrn-android/releases/tag/v1.2.0) ships per-architecture Android APKs with provenance, locally ranked Nostr feeds, updated messaging transport, and opt-in Tor routing. Private extension interoperability and anonymity claims remain unverified.

### nokandro {#betonetojp-nokandro}

In [v0.35.0](https://github.com/betonetojp/nokandro/releases/tag/v0.35.0) and [v0.35.1](https://github.com/betonetojp/nokandro/releases/tag/v0.35.1), the built-in tabbed browser adds per-site [NIP-07](/en/topics/nip-07/) signing permissions. [NIP-46](/en/topics/nip-46/) logout removes saved pairings, while the signer validates incoming requests and preserves previously approved permissions.

### Nostr Vault {#btcforplebs-nostr-vault}

Nostr Vault [v3.5.3-linux](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-linux) and Android [v3.5.3-b169](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-b169) add private bookmarks and [web-of-trust](/en/topics/web-of-trust/) live activity. Linux skips slow relays and requires a bundled-window remote signer (browser-stored keys need manual migration). Development on `release/v3.5`, not yet integrated into `master`, adds optional extra-relay checks, [pre-connect Never Connect](https://github.com/btcforplebs/nostr-vault/pull/4440), and [scoped-relay guards](https://github.com/btcforplebs/nostr-vault/pull/4493). With a [separate web restore safeguard](https://github.com/btcforplebs/nostr-vault/pull/4498) merged there, Recently Deleted keeps a saved copy but prevents web Un-delete from being signed or published for notes marked as previously sent to selected relays, while still restoring ordinary unmarked posts (the marker cannot cover older sends before it existed). On the same branch, web/Apple/Android [link unembedded event codes](https://github.com/btcforplebs/nostr-vault/pull/4494) and collapse muted-word subthreads (hiding muted authors). Emulator-checked Android Amber fixes show signer permissions and keep [pending messages retryable](https://github.com/btcforplebs/nostr-vault/pull/4497), unblocking older text-encrypted ones after decryption denials. Apple/Android's Groups feed reads one chosen relay at a time, sending composed posts only there ([#4484](https://github.com/btcforplebs/nostr-vault/pull/4484), [#4485](https://github.com/btcforplebs/nostr-vault/pull/4485)). Built-in mesh [stops public relay-list announcements](https://github.com/btcforplebs/nostr-vault/pull/4469) with ads disabled and no peer configured. Native FIPS opens .fips sites on non-80 ports ([#4462](https://github.com/btcforplebs/nostr-vault/pull/4462), [#4464](https://github.com/btcforplebs/nostr-vault/pull/4464), [#4465](https://github.com/btcforplebs/nostr-vault/pull/4465)). [List saves](https://github.com/btcforplebs/nostr-vault/pull/4513) try index-relay publishing outside Never Connect (refusals alone cannot decide success) and prevent early lookup completion on copies predating the last local save. A backport lets [open posts on Apple survive thread regrouping](https://github.com/btcforplebs/nostr-vault/pull/4514).

### Groundhog / nostrc {#chebizarro-nostrc}

Groundhog [v0.15.0-alpha1](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.15.0-alpha1) adds opt-in [NIP-17](/en/topics/nip-17/) DM agent activity (in-memory live reasoning and [Marmot](/en/topics/marmot/) group history), keeping Grotto signing past single-relay rejections. Upgrading breaks 0.14.x storage compatibility, so back up earlier stores. In source, Signet [saves opt-in permissions](https://github.com/chebizarro/nostrc/pull/74) only on one-time pairing secrets, excluding later connects. On `master`, paired NIP-46 clients get their configured [replay-cache budget](https://github.com/chebizarro/nostrc/pull/79) without exhausting unpaired callers' budget.

### swarmstr {#chebizarro-swarmstr}

The agent platform Metiq can replicate its memory graph to paired devices over Nostr, including through a remote signer, with desktop pairing and browsing in unsigned Linux-only prerelease [v0.1.0-alpha.13](https://github.com/chebizarro/swarmstr/releases/tag/v0.1.0-alpha.13). Tagged source improves [NIP-46](/en/topics/nip-46/) signer interoperability and adds an interface-bound gateway for [FIPS](/en/topics/fips/), a peer-to-peer network transport ([source diff](https://github.com/chebizarro/swarmstr/compare/v0.1.0-alpha.11...v0.1.0-alpha.13)). That gateway is unverified in packages.

### ngit {#danconwaydev-ngit-cli}

Authorship and maintainer authorization checks in [v3.3.1](https://github.com/DanConwayDev/ngit-cli/releases/tag/v3.3.1) protect how ngit recognizes applied Git proposals, and remote signers work again through authenticated relays.

### Nevermore {#derekross-nevermore}

[Nevermore v1.0.23](https://github.com/derekross/nevermore/releases/tag/v1.0.23) adds user-perspective TrustR ranking for unfamiliar authors and optional [NIP-85](/en/topics/nip-85/) fallback. Cancellable refreshes keep prior coverage. [v1.0.24](https://github.com/derekross/nevermore/releases/tag/v1.0.24)–[v1.0.25](https://github.com/derekross/nevermore/releases/tag/v1.0.25) distinguish fractional from 0–100 scores and reject invalid ranges. Saved rankings load at launch before contact lists return. Post-v1.0.25 main commits add a [personal TrustR discovery column](https://github.com/derekross/nevermore/commit/76b03b7c03169593533f90ad4d89ff6e2239de38) for authors not already followed and [desktop/Android columns](https://github.com/derekross/nevermore/commit/385e66e99b20544d7185428bc7df284862ed44bc) reading complete, TrustR-signed published rankings of people or notes. Each published ranking applies only to its column, supplying those people's posts or those notes.

### Feather {#dergigi-feather-desktop}

Feather Desktop [v0.172.0](https://github.com/dergigi/feather-desktop/releases/tag/v0.172.0) and Feather Android's [signed release](https://njump.me/nevent1qqsdwl790k54jhjm49m6vulcrs4nfqfrg8lga8z9cvg226hgtfz7ahgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkdl47y2) both require a separate confirmation before paying fixed-amount Lightning invoices inside notes through a connected [Nostr Wallet Connect](/en/topics/nip-47/) wallet. Both also let users look up unknown payment outcomes without paying again and reveal suspected spam replies one at a time in threads and notifications.

### Sidecar {#dmnyc-sidecar}

Sidecar [v1.22.0](https://github.com/dmnyc/sidecar/releases/tag/v1.22.0) and [v1.22.2](https://github.com/dmnyc/sidecar/releases/tag/v1.22.2) ship draft-saved [NIP-36](/en/topics/nip-36/) warnings and tags across account relays with redirect-free [NIP-05](/en/topics/nip-05/) checks. The extension keeps wallet and recovery approvals explicit and limits unattended delete signing. Unreleased `main` ([#939](https://github.com/dmnyc/sidecar/pull/939), [#940](https://github.com/dmnyc/sidecar/pull/940), [#941](https://github.com/dmnyc/sidecar/pull/941), [#942](https://github.com/dmnyc/sidecar/pull/942)) adds encrypted Zap Cooking drafts and emoji reactions to identifiable zappers. It [switches resolved posts, including pasted links, between reply and quote](https://github.com/dmnyc/sidecar/commit/aeb38e1641b3b6660a7484a784d7b02c9acbbbda), except in replies with a separate pasted quote.

### NosTube {#flox1an-nostube}

Desktop [v0.0.11](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.11) pairs local folders with Nostr audio. Its local-relay [Negentropy](/en/topics/negentropy/) audio sync keeps queue and playback position. [v0.0.12](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.12) excludes preview-only and paywalled excerpts. Signed [nostube BETA](https://nostu.be) [0.0.7](https://njump.me/nevent1qqs9d0jpqm5tz9kc3rtsy35n070yvxymd56y6wqyal5l9atrd8l7xhcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkz7waez) updates the [Android native package](https://github.com/flox1an/nostube-android/commit/e4bfc3735734c2a0f0218706df0c8b0d57770555) with live-edge stream playback and channel live indicators. It adds zap-highlighted relay chat. Web source [merged into dev](https://github.com/flox1an/nostube/commit/b3139ba49868ca163c6f8bcdfba069d6c1a6977a) and git-tagged [v0.2.115](https://github.com/flox1an/nostube/tree/v0.2.115) adds [NIP-65](/en/topics/nip-65/) outbox routing without a published release or verified deploy. That source includes a publication delivery tracker and inline chat media.

### Cambium {#forgesworn-cambium}

Cambium is the Android companion to the Heartwood hardware signer. [v0.9.2](https://github.com/forgesworn/cambium/releases/tag/v0.9.2) sends requests across paired relays concurrently and updates its approval screen to follow the website's current request.

### Kithmoot {#forgesworn-kithmoot}

Desktop Kithmoot [v0.1.294](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.294) adds rooms for three other npubs without links or snapshots, and [v0.1.295](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.295) defaults to Soapbox [Blossom](/en/topics/blossom/) uploads. Owner-run Wildbloom onboarding arrives in [v0.1.298](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.298). [v0.1.304](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.304)–[v0.1.307](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.307) give older rooms default relays and tolerate silent relays on updates and cleanup. Owner keys renew node access. Android [v0.6.268](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.268) keeps node-room seal keys so new rooms open before background renewal and repairs missing keys on reopen or credential renewal. [v0.6.269](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.269) rate-limits public chat relay floods and stops new profile or attachment fetches for blocked contacts. Previously cached files remain available. [v0.6.270](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.270) brings the public Blossom default to Android and reuses the same signed event to retry an unconfirmed room rekey when changing to approval-only entry while the room stays open. Self-hosted Wildbloom upload setup reaches Android in [v0.6.273](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.273) with per-device admission, and [v0.6.276](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.276) adds an opt-in setting to request storage deletion of the phone's uploads when leaving or removing a room. Deletion retries survive reopening, and waiting messages keep their attachments on leave. Group-mode storage was unit-tested only. [v0.6.280](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.280) announces newly added room relays and confirms the announcement only after an acknowledgement from a relay the room already uses. It also displays room-specific relay status and which old relays did not confirm. [Signed Android](https://njump.me/nevent1qqs240vjejahtyedse5t8aee5z7tzc79lsp6kx9t3yvccatt3ayc3rqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwxjgzv) [v0.6.282](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.282) retries invite retirement when the keeper is online for ended nearby-and-internet rooms that retain records. Earlier removed rooms cannot be repaired. [v0.6.284](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.284) lets keepers share nearby codes alongside links with Bluetooth-gated joins and three-minute host admission. That release was not tested phone-to-phone. [PR #661](https://github.com/forgesworn/kithmoot-android/pull/661) merged into unreleased Android `main` on December 30, recovering nearby-room hosting if Bluetooth restarts during key changes, member removals or room closures. The maintainer reported testing those flows on two physical phones with a signed build. A member must connect before the keeper leaves to receive closure, and no production v0.6.285 tag was observed.

### Amber {#greenart7c3-amber}

In [v7.3.0](https://github.com/greenart7c3/Amber/releases/tag/v7.3.0), the Amber Android signer defaults onboarding to manual approval and identifies [NIP-55](/en/topics/nip-55/) callers by APK certificate. It prioritizes per-kind rules over broad trust and lets users revoke full trust, while queued bunker requests expire after ten minutes and also honor [NIP-40](/en/topics/nip-40/) expiration tags. Desktop adds sandboxed Linux Flatpak packages.

### Hushroom {#hivetalk-hushroom}

Hushroom [v0.1.5](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.5)–[v0.1.6](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.6) isolate identities in encrypted stores without logout, adding configurable [NIP-50](/en/topics/nip-50/) search and direct-join checks. Release [v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.7) ships a signed arm64 [Android alpha](https://github.com/HiveTalk/hushroom/pull/62) with background sync and relay-bearing Amber QR URIs (real-device voice calling unproven), while [ios-v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/ios-v0.1.7) updates its iOS 16+ iPhone preview IPA to unsigned [build 2](https://github.com/HiveTalk/hushroom/commit/8043074fb48b91f5740f29a3861bd2168f25e449), listed in the [project feed](https://github.com/HiveTalk/hushroom/blob/8043074fb48b91f5740f29a3861bd2168f25e449/ios/source.json) for AltStore Classic or SideStore, with a call-audio correction (maintainer-checked via USB install). Desktop [v0.1.8-rc.1](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.8-rc.1) adds group forwarding with attachments, untested end-to-end.

### Ambulando {#humansinstitute-ambulando-android}

Ambulando [v0.9.215](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.215) requires approval each time an installed nsite encrypts or decrypts with a peer under [NIP-44](/en/topics/nip-44/), while keeping self-encryption permissions separate.

### Iris Market {#irislib-iris-market}

Iris Market [v0.1.5-alpha.2](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.2) adds staged alpha order workflows with escrow and courier roles. Those workflows include synced state and encrypted attachments. [v0.1.5-alpha.3](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.3) restores startup past unreadable listings and renders listings without waiting for silent relays.

### Nosnya {#kojira-nosnya}

[Android releases through 0.9.0](https://github.com/kojira/nosnya/releases/tag/android-v0.9.0) ship threads, pins, checked zap receipts, and [NIP-42](/en/topics/nip-42/) auth without push. A [maintainer-operated F-Droid repository](https://kojira.github.io/nosnya-fdroid/) for arm64 Android 10+ supplies an add-repository link and QR code alongside its fingerprint, listing photo-grid patch 0.10.0 as latest. For UnifiedPush, merged [server PR #180](https://github.com/kojira/nosnya/pull/180) adds Web Push without re-signing unchanged registrations (production availability unverified), while open [Android PR #181](https://github.com/kojira/nosnya/pull/181) proposes a receiver without Google push. Author-reported testing covers only ntfy on an Android 13 emulator. In maintainer-identified iOS TestFlight 0.57.6(250), source [prunes LRU cached posts](https://github.com/kojira/nosnya/pull/176) above 80% of 512 MiB to 60% and retains active account fields. Public TestFlight availability is unverified.

### lawalletio/lawallet-nwc {#lawalletio-lawallet-nwc}

Release [v2.13.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.0) refuses private-address NWC relays by default, hardens configured sign-in origins, replaces old paired-card tokens, and recovers missed wallet relay events. Patch [v2.13.1](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.1) fixes first-run setup and confirms account deletion for funded or unreadable wallets.

### Noscat {#letdown2491-noscat}

Noscat [v0.12.0](https://github.com/Letdown2491/noscat/releases/tag/v0.12.0) lets updated peers view or control Wayland desktops and Android devices over encrypted peer-to-peer transport, off public relays, with separate opt-in permissions. Upgraded peers also restrict service names to authorized devices ([desktop](https://github.com/Letdown2491/noscat-desktop/releases/tag/v0.12.0), [Android](https://github.com/Letdown2491/noscat-android/releases/tag/v0.12.0)).

### Satori Android {#letdown2491-satori-android}

Satori Android [v1.11.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.0) collects public Scruple eCash tips that arrived while closed, once the app reopens. [v1.11.1](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.1) fixes original-sender credit and keeps an unresponsive mint from blocking others. [v1.10.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.10.0) strips location and identifying metadata from supported image and MP4/MOV uploads. That release requires relay acknowledgments for private messages and catches up inbox relays independently.

### Satori Desktop {#letdown2491-satori-desktop}

The [v0.22.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.22.0) release of Satori Desktop adds experimental Scruple eCash tips alongside Lightning, queuing tips for receipt collection when the app reopens.

### lava89 {#lkjsxc-lava89}

Releases through [v0.4.283](https://github.com/lkjsxc/lava89/releases/tag/v0.4.283) ship [NIP-88](/en/topics/nip-88/) polls with totals and typed relay/local search, plus pointer-relay quote fallbacks and zap-target checks before posts load. In [v0.4.287](https://github.com/lkjsxc/lava89/releases/tag/v0.4.287), the composer [keeps failed Blossom attachments](https://github.com/lkjsxc/lava89/commit/1c684a517bd4a449187c1858e4f54388e5763c27) with grouped errors and offers retry or a viable alternate server when switching helps. Android installs alongside the old app with password-protected export/import. Desktop copies prior data on first start, and browser storage persists.

### lava89lib {#lkjsxc-lava89lib}

Read-only pages can use [`lava89lib/read`](https://github.com/lkjsxc/lava89lib/pull/7) in [v0.6.0](https://github.com/lkjsxc/lava89lib/releases/tag/v0.6.0) to verify every event without publishing or relay sign-in. Release notes report about 314 kB gzipped startup files versus 463 kB for the full entry.

### ehagaki {#lokuyow-ehagaki}

ehagaki [v1.38.0](https://github.com/Lokuyow/ehagaki/releases/tag/v1.38.0) recovers relay-retained login/signature responses on reconnect. Later npm [keytten](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten) and [keytten-core](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten-core) 0.6.0 rename the signer-relay option and expose signing capability. Both add structured errors. Merged source lets embedded AnyZap [reuse eligible sign-ins](https://github.com/Lokuyow/ehagaki/pull/868) for kind-9734 zap requests with visible Nosskey approval and [pages reaction counts](https://github.com/Lokuyow/ehagaki/pull/865) past batch caps within relay/time limits (posting history unchanged).

### NostrShot {#mariusschober-nostrshot}

NostrShot [v2.0.0](https://github.com/mariusschober/NostrShot/releases/tag/v2.0.0) publishes to all configured relays with per-relay acknowledgments. It also adds optional device authentication before posting and requires verification before backing up keys.

### Marmot Agents {#marmot-protocol-marmot-agents}

The [v0.2.0 release](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.2.0) adopts MDK 0.25, lets owners filter group routing and visibility, and supports Codex files and quoted attachments. It also adds [OpenClaw v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/openclaw-v0.2.0) options and reminders, and it limits [Hermes v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/hermes-v0.2.0) and OpenClaw cross-chat lookups to owner DMs. Merged changes on `master` [encrypt stored state](https://github.com/marmot-protocol/marmot-agents/pull/664) and [include reactions](https://github.com/marmot-protocol/marmot-agents/pull/580). An [open Pi attachment proposal](https://github.com/marmot-protocol/marmot-agents/pull/679) would let Pi agents receive supported images inline and open separately staged chat attachments, with only that chat's files mounted read-only in each container.

### Marmot Protocol (mdk) {#marmot-protocol-mdk}

Stable [MDK v0.25.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.25.0) ships relay-by-relay recovery and reachability diagnostics, requiring coordinated [binding/binary and database-migration upgrades](https://github.com/marmot-protocol/mdk/blob/v0.25.0/docs/integration/0.25.0.md). Staging [v0.26.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.2) extends [v0.26.0-rc.1](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.1) (bounded history with [NIP-77](/en/topics/nip-77/) disconnect stops and unopened-invite pre-network media blocking) via pre-request disconnect unreachability and unified KeyPackage deletion while deferring paused commits ([PR #5141](https://github.com/marmot-protocol/mdk/pull/5141) with [PR #5238](https://github.com/marmot-protocol/mdk/pull/5238) and [PR #5239](https://github.com/marmot-protocol/mdk/pull/5239)). It adds [late-arrival recovery](https://github.com/marmot-protocol/mdk/pull/5251) (skipping imported history) and [linked-device recovery groundwork](https://github.com/marmot-protocol/mdk/pull/5282). [Restricted resumed setup](https://github.com/marmot-protocol/mdk/pull/5243) applies current account relay restrictions to lookup, approved repairs, automatic inbox retries, and destination preview, excluding implicit indexers from later cached bootstrap routes. Unreleased `master` past `rc.2` (client/White Noise UI and `rc.2` delivery unverified) adds trusted-device [group repair](https://github.com/marmot-protocol/mdk/pull/5294) and a default HTTPS [avatar policy](https://github.com/marmot-protocol/mdk/pull/5289). That policy covers accepted chats and followed profiles or cached tap approvals, restricting unfollowed pending/ended ones with encrypted-attachment/HTTPS safeguards intact. On `master`, [PR #5298](https://github.com/marmot-protocol/mdk/pull/5298) and [PR #5300](https://github.com/marmot-protocol/mdk/pull/5300) add consent- and rate-limited bounded auto-repair from a healthy linked device after ordinary epoch-gap repair is exhausted. Swift/Kotlin UniFFI and C ABI expose manual requests and recovery status. CLI commands do too, requiring a running `wnd` daemon. An open draft [kind-479 recovery proposal](https://github.com/marmot-protocol/marmot/pull/574) restricted to linked-device groups would let a healthy sibling authorize stalled-copy recovery, leaving timing and UI to implementers without established conformance.

### earthly {#moogmodular-earthly}

Earthly [v0.2.3](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.3) adds [NIP-32](/en/topics/nip-32/) taxonomy filters and a project-defined Time Map event kind for map presentations, while [v0.2.4](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.4) improves native Story and Time Map framing and scopes overlays to each step.

### worms {#negr087-worms}

Wormstr [v1.0.28](https://github.com/Negr087/worms/releases/tag/v1.0.28) adds optional kind-30078 data to sync campaign progress across devices and mentions all players in published results.

### iolite {#nogringo-iolite}

Android/desktop builds through [v0.2.0](https://github.com/nogringo/iolite/releases/tag/v0.2.0) separate [NIP-17](/en/topics/nip-17/) history and draft/read-state keys, offering invoice/ecash cards, local-signer handoff and one-time bunker prompts. [v0.3.0](https://github.com/nogringo/iolite/releases/tag/v0.3.0) ships [sync/encrypted-file fixes](https://github.com/nogringo/iolite/commit/fab149bc503195a1b2956889fddef97fc7b21876) and searches known chats/follows before Agate with domain-confirmed addresses. New devices restore independently encrypted attachments from two operators (weekly data-loss checks), excluding disappearing messages and unaccepted requests. Outside packaged releases, web build 49 ([Dec 30 11:18 UTC](https://github.com/nogringo/iolite/actions/runs/52735365082/job/163225750989)) [self-hosts Flutter's renderer and fallback fonts](https://github.com/nogringo/iolite/commit/ab9ab357ddd701b9893587afc0ea17f929dcd237), cutting Google CDN reliance in a key-handling client. It [renders public Nostr DM references as cards](https://github.com/nogringo/iolite/commit/1e6678094ad04c9db9d2750d7dbc61de443ccb00) (no auto-fetching from sender-supplied relays, indexer-only known-name lookups). Deliberate action opens cards via the supported app or njump.

### NostrFace {#nostrface-nostrface}

NostrFace [v0.7.0](https://github.com/nostrface/nostrface/releases/tag/v0.7.0) adds a [directory](https://nostrface.co/spaces) and [NIP-5A](/en/topics/nip-5a/) publication path for static Hugging Face Space mirrors with Blossom-served assets, plus a [signed NIP-5A record](https://njump.me/efb63894773078711ba6d258ff80930c78b3f63e42ceb62c7791652cc3c07038) for the Smol Training Playbook.

### Nostur {#nostur-com-nostur-ios-public}

Nostur [1.37.0](https://github.com/nostur-com/nostur-ios-public/releases/tag/1.37.0) adds on-device snapshots keeping restricted posts local and private replies opt-in, plus multi-tag columns with optional web-of-trust filtering. Re-shown posts count as unread across devices and accounts, even where read. Unreleased `main` awaits follow lists before several publishing actions unless queried relays confirm none exists ([#99](https://github.com/nostur-com/nostur-ios-public/pull/99), [#97](https://github.com/nostur-com/nostur-ios-public/pull/97)). When earlier relay-hint resolution fails, [2a421fd](https://github.com/nostur-com/nostur-ios-public/commit/2a421fdad01d468d34f1d229c9e336034ecf638f) uses persisted connection statistics to exclude erroring write relays alongside local or authenticated ones. It favors observed working relays and may omit the hint.

### PhantomBot {#phantomyard-phantombot}

PhantomBot [v1.1.563](https://github.com/phantomyard/phantombot/releases/tag/v1.1.563)–[v1.1.566](https://github.com/phantomyard/phantombot/releases/tag/v1.1.566) move the TypeScript engine to Rust and import desktop PhantomChat sign-in and chats, keeping original state unless the same key verifies. Desktop and CLI prerelease [v1.1.572](https://github.com/phantomyard/phantombot/releases/tag/v1.1.572) lets scheduled jobs and loops delegate via @mentions and manage teammates in intended Nostr-backed groups under existing handoff limits. PhantomBot [v1.1.574](https://github.com/phantomyard/phantombot/releases/tag/v1.1.574) ships public platform binaries with relay-backed group typing presence that indicates ongoing background agent runs.

### Vector {#vectorprivacy-vector}

Vector opens public rewrite beta previews in [v0.6.0-19](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-19) with message search and Forum Channels. Later beta builds through [v0.6.0-22](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-22) add forum polls and a game overlay. They also include slow-signer retries that preserve unreadable messages.

### cordn-kmp {#vitorpamplona-cordn-kmp}

A [v1.9.0](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.9.0) Wasm target lets Amethyst's web app use [Cordn](/en/topics/cordn/) groups. Release [v1.8.1](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.8.1) catches up before sealing and adds an ordered per-group outbox. It also negotiates typing and presence with capable coordinators.

### Marmot KMP {#vitorpamplona-marmot-kmp}

Release [v3.9.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.0) reads White Noise sticker references while handling MDK 0.24 poll withdrawals and same-second vote revisions. It also aligns system rows and direct-chat classification, and [v3.9.1](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.1) pairs Quartz 2.41.0. Earlier [v3.8.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.8.0) exposes outbox updates and resumes deferred device-group work without repeatedly issuing KeyPackages or abandoning owed history.

### Quartz {#vitorpamplona-quartz}

[v2.40.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.40.1)–[v2.43.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.0) add personal inbox, private, [NIP-17](/en/topics/nip-17/), and authenticated [Blossom](/en/topics/blossom/) policies, as well as Kotlin/Wasm [NIP-07](/en/topics/nip-07/) signing and [NIP-70](/en/topics/nip-70/) relay-server protection with replay/idle-close fixes. In v2.42.0, remote signing began [waiting for response subscriptions](https://github.com/vitorpamplona/quartz/pull/234), and in [v2.43.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.1) Quartz [preserves early end-of-stored-events notices](https://github.com/vitorpamplona/quartz/pull/242) arriving before the listener starts, avoiding the initial fallback delay. Tagged [v2.44.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.44.0) implements [Catallax kinds 33400–33402](https://github.com/vitorpamplona/quartz/pull/245) in Quartz for grantless.org, canvasstr.org, and reference-client interop, retaining external fields alongside new crowdfunding goals and arbiter fees, with original-patron term control and role states on authorized arbiter/worker copies.

### Ditto {#soapbox-pub-ditto}

Ditto [v2.46.16](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.16) lets Android cold-start without a working signer and publishes highlight-comment feed/mention tags. [v2.46.17](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.17) [prompts once per file](https://github.com/soapbox-pub/ditto/commit/c4cf21179f4ba1f4edb01141b343d9433270de4b) across [Blossom](/en/topics/blossom/) servers and improves Primal media, adding first-time emoji packs and relay hints on copied event IDs. [Post-v2.46.17 source](https://gitlab.com/soapbox-pub/ditto/-/commit/b52ca3e9ce5417515158da3d72cf03424efb5256) (rollout unverified) clears deleted Monero wallets via empty kind-30078 records and profile-address removal, warning relays may retain encrypted copies.

### BLOCK 21 Launcher {#block-21-launcher}

[BLOCK 21 Launcher](https://gitworkshop.dev/npub1game7p6056vxdqc8vvtcs69fn9mytxye8u4yv4w44629pltmht5qv5956k/relay.ngit.dev/block21-launcher) 1.3.3 publishes an early Linux and Windows release with signed [NIP-82](/en/topics/nip-82/) and separate game rollout records ([1](https://njump.me/nevent1qqs0hpxnuxldt0rhmlpwayvyx6mw8cslfl73ad5qadp7dkhurr7grqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgw9e7vy), [2](https://njump.me/nevent1qqsxjr73qhzrtgy9xs0ldzcky45eccff6mz3ff7cqandvu7wj66rgqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgh6jhkq)). Source verifies part hashes before install or update.

### Fire Wisp {#mptfire-firewisp-web}

Fire Wisp web `main` source adds [Marmot group chats](https://github.com/mptfire/firewisp-web/commit/aa7cc41a60d74fee59fc7bfe4c50cab8275b21ad) (retained multi-member history, Cordn entry point), plus [live-event raids and zap goals](https://github.com/mptfire/firewisp-web/commit/7a600d7f1471c961f02ca4eeadd66025d765a836) with stream-comment threading fixes and NWC waits past relay ACK timeouts. Android's published [v1.3.18 APK](https://github.com/mptfire/wisp/releases/tag/v1.3.18) uses Forums to separate DMs and chat rooms from NIP-7D kind-11 forum threads and NIP-22 kind-1111 replies. It supports relay auth and restricted publication on selectable preloaded or custom relays, documenting opt-in NIP-85 provider assertions. [Releases through v1.3.19](https://github.com/mptfire/wisp/releases/tag/v1.3.19) add optional Scruple eCash tips and arcade bundles with offline [Blossom](/en/topics/blossom/) caching. Newer peer-relay follow-list precedence also prevents stale kind-3 writes. [v1.3.20](https://github.com/mptfire/wisp/releases/tag/v1.3.20) verifies Scruple tips offline, adds a tip notification UI, recognizes feed/profile kind-16 reposts, keeps feeds off dedicated DM relays, and honors read-only preferences.

### Lievik {#jooray-lievik}

Lievik [android-v1.2.0](https://github.com/jooray/lievik/releases/tag/android-v1.2.0) ([signed release](https://njump.me/nevent1qqsps3vdl5e49vx2j3zypu9av30fe9y8ht0q7z8u2ta6nhvckkt4ecsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkc5xenq)) combines a Nostr note and an RSS item about the same underlying item into one card with shared rating and status. A chat announcement for that item merges into the same card.

### Tansu {#oluengo-tansu}

[Tansu v0.5.0](https://github.com/oluengo/tansu/releases/tag/v0.5.0) adds account-activity inspection and signed-event JSONL export, including for read-only accounts. It shows which configured relays keep events, and its Android release allows private-address relays, including supported local and Tailscale setups. [Release v0.5.5](https://github.com/oluengo/tansu/releases/tag/v0.5.5) adds local signed follow-list export and full or missing-only restore. [Release v0.5.7](https://github.com/oluengo/tansu/releases/tag/v0.5.7) reads and writes set-ID Usus multipart backups. It reports interrupted saves as incomplete and excludes leftovers from displayed backups. Replaced copies move to trash first. [Usus v3.19.0](https://github.com/oluengo/usus/releases/tag/v3.19.0) ships the interruption-resistant Nostr backup format that Tansu v0.5.7 consumes. An interrupted write leaves the previous complete backup intact, and Usus versions older than v3.19.0 do not read the new format. In [Tansu v0.5.9](https://github.com/oluengo/tansu/releases/tag/v0.5.9), public zap pages show payer and recipient with the original note. Totals query extra and zap-referenced relays with an incomplete-coverage caveat.

### grain {#0ceanslim-grain}

Grain [v0.9.0](https://github.com/0ceanSlim/grain/releases/tag/v0.9.0) fixes history sync gaps from lost requests and stops duplicate replaceable events deleting stored copies. Retention keeps cached authorization lists during domain outages and skips protected purges when none loaded.

### nosvelte {#akiomik-nosvelte}

nosvelte [v0.6.2](https://github.com/akiomik/nosvelte/releases/tag/v0.6.2) rejects events with mismatched IDs, fixes request-based hooks and components to issue relay subscriptions, and retains only the newest value per key in the relay connection state hook.

### Cashu.me {#cashubtc-cashu-me}

In [0.4](https://github.com/cashubtc/cashu.me/releases/tag/0.4), Cashu.me handles dropped NWC connections and simultaneous requests, consolidates its npub.cash Lightning Address integration, and adds live zap updates.

### diVine {#divinevideo-divine-mobile}

[diVine 1.0.50](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.50) exports series to Android galleries, while its tagged Android source keeps [curated-list descriptions](https://github.com/divinevideo/divine-mobile/pull/12640) in [NIP-51](/en/topics/nip-51/) tags without event-content duplicates and adds [creator proof](https://github.com/divinevideo/divine-mobile/pull/12258) to published series episodes. Unreleased `main` includes default-off `privateVideos` (dev-tested, not production-tested) for creator-only uploads and [restorable clips](https://github.com/divinevideo/divine-mobile/pull/12772), protects [early-load profile/NIP-05 edits](https://github.com/divinevideo/divine-mobile/pull/12827), holds [profile saves](https://github.com/divinevideo/divine-mobile/pull/12786) for all relays against stale kind-0s, fixes [chunked Blossom retries/resume and cancel-on-delete](https://github.com/divinevideo/divine-mobile/pull/12816), and fetches [deletions before videos](https://github.com/divinevideo/divine-mobile/pull/12820). It [retries unpublished follows/unfollows](https://github.com/divinevideo/divine-mobile/pull/12807) online after restart, [reconciles cross-device reposts](https://github.com/divinevideo/divine-mobile/pull/12787) via relay checks/deletions (inconclusive reads can duplicate), and [retries user-list relays](https://github.com/divinevideo/divine-mobile/pull/12780) while open and online, keeping live subscriptions on reconnect. Its [device-identity switches](https://github.com/divinevideo/divine-mobile/pull/12750) preserve readable old keys first, [remote-signer switches](https://github.com/divinevideo/divine-mobile/pull/12753) keep local keys, and [sound and captions stay held](https://github.com/divinevideo/divine-mobile/pull/12777) for newly scheduled videos until publication only on capable relays (unverified in production), otherwise sent on reopen once live.

### njump {#fiatjaf-njump}

njump [v0.3.1](https://github.com/fiatjaf/njump/releases/tag/v0.3.1) cuts missing-profile caching from six hours to one minute and limits visitor-supplied media and relay targets to public addresses while keeping operator-configured relay reachability, with fixed packaging in [v0.3.2](https://github.com/fiatjaf/njump/releases/tag/v0.3.2).

### Avestruz {#glima-avestruz}

Profile views in [v0.1.9](https://github.com/glima/avestruz/releases/tag/v0.1.9) let readers trigger a user-level zap without selecting a note and show a QR code encoding the profile's Nostr URI for key sharing.

### Citrine {#greenart7c3-citrine}

Stable Citrine [v3.4.2](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.2) serves newly added static web clients immediately and keeps them after relaunch. The release also fixes event expiry during storage and cleanup. Unreleased `master` adds [backup controls](https://github.com/greenart7c3/Citrine/commit/c970846bfd9a669203a4992f4562a4b01df77d90) to run database backups daily, with weekly or monthly alternatives, plus optional retention.

### Nalgorithm {#jooray-nalgorithm}

Nalgorithm Android [1.0.5](https://github.com/jooray/nalgorithm/releases/tag/android-v1.0.5) ignores malformed follow-list entries while keeping good ones. It also skips individually invalid interactions.

### XMRadar {#kyc-rip-xmradar}

XMRadar [v0.6.27](https://github.com/KYC-rip/xmradar/releases/tag/v0.6.27) lets people attach MP4 and WebM videos as well as MOV files through [Blossom](/en/topics/blossom/) in the composer. The packaged release also includes quote references.

### Hanami {#letdown2491-hanami}

Hanami's published [v0.14.1 release](https://github.com/Letdown2491/hanami/releases/tag/v0.14.1) updates the [Blossom](/en/topics/blossom/) server to accept both URL-safe and standard base64 authentication tokens. [Hanami v0.14.2](https://github.com/Letdown2491/hanami/releases/tag/v0.14.2) retains that decoder while separately tightening upload and backup authorization and preserving a user's mirrored copy when another owner deletes theirs.

### Linky {#linky-fit-linky}

[linky-v26.12.4](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.4) adds contact mentions, group listing shares, quote jumps, and signed account deletion requests subject to relay discretion. Changes [merged into main](https://github.com/linky-fit/linky/pull/1032) preserve catch-up inbox pages, advance sends on one ack, replace stale sockets, apply late Lightning addresses, and add native iOS signing and verification. An [open PR](https://github.com/linky-fit/linky/pull/1038) proposes draft kind 24141 for Nostr proxy payments, letting contacts inspect and accept an offer before the selected contact receives private bank instructions. Only local synthetic testing is shown, with no real-money run or adoption claimed and [upstream intake](https://github.com/linky-fit/linky/issues/1039) tracked separately.

### Transponder {#marmot-protocol-transponder}

Release [transponder-v0.4.0](https://github.com/marmot-protocol/transponder/releases/tag/transponder-v0.4.0) retries failed APNs and FCM deliveries up to five minutes, keeps ingress and provider queues serving valid triggers under load or interruptions, and validates relay URLs at startup. Upgrading operators should rotate passwords previously included in relay URLs.

### Haps {#mmalmi-haps}

Haps [v0.1.45](https://github.com/mmalmi/haps/releases/tag/v0.1.45) ships default-encrypted, compressed catalog uploads and allows 16 author screenshots. Follow-up [v0.1.46](https://github.com/mmalmi/haps/releases/tag/v0.1.46) (desktop binaries) lets installed zero-audit releases update or roll back under the default threshold, keeping fresh-install, audited-install, stricter-threshold, warning, and muted-publisher checks.

### Equinox {#newrizen-equinox}

Through [v2.1.2](https://github.com/newrizen/equinox/releases/tag/v2.1.2), Equinox adds a notifications feed (unread indicators and source-post links) with in-app/external alerts. Release [v2.1.4](https://github.com/newrizen/equinox/releases/tag/v2.1.4) syncs encrypted app-specific publisher follows on Nostr for reinstalls without deleting relay entries. It retries missed favorites and preserves mid-sync changes.

### Readstr Desktop {#privkeyio-readstr-desktop}

Desktop releases [v0.5.1](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.1) and [v0.5.2](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.2) keep cross-client state syncing by retrying supported event kinds when one is refused and splitting large filters when a relay imposes a cap.

### Granary {#snarfed-granary}

Nostr integrations require the `nostr` extra in [v13.0](https://github.com/snarfed/granary/releases/tag/v13.0). Conversions preserve quoted-post links and map Nostr proxy tags to ActivityStreams canonical proxy links, while follow events use empty content with consistent serialization.

### Tender {#tajava2006-tender}

Tender [android/v0.3.1](https://github.com/tajava2006/tender/releases/tag/android/v0.3.1)–[v0.4.0](https://github.com/tajava2006/tender/releases/tag/android/v0.4.0) improve zaps and resume transfers alongside Lightning invoice/address payments, though incoming invoices need the app running. The [v0.4.1](https://github.com/tajava2006/tender/releases/tag/android/v0.4.1) APK cuts NWC zap prep from ~4s to 0.4s in maintainer testing (Lightning delivery unchanged). Older builds cannot open migrated wallets.

### Staircase {#tools-relay-staircase}

Staircase forge release [v0.1.64](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.64) lets Cordn dissolve a chat across coordinators even without the original local copy, and a key marker identifies members with a confirmed npub binding. December 29 release [v0.1.65](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.65) keeps downloaded encrypted attachments on Android and desktop for 30 days by default, with configurable expiry and clear controls. The web version still fetches attachments on view. December 30 release [v0.1.66](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.66) opens local chats ahead of initial sync and waits for published linked-device state before discarding local state. The update batches Amber approvals and avoids repeat or in-flight prompts.

### LibreTag {#jooray-libretag}

LibreTag, a tag tracking app, makes relay/bridge reporting and alert timing more reliable in [v0.19.0](https://github.com/jooray/libretag/releases/tag/v0.19.0) while preserving tracker history across key changes. In the [signed 0.19.1 release](https://njump.me/nevent1qqszq6c3rph9f4mngmexr5ahdcpdjm5uvug4zdkmrvekkmzv4l569jqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkl0gvq6), firmware erases tag data before unpairing, though the maintainer tested the new unpairing behavior only in simulation.

### Wavestr {#oluengo-wavestr}

Livestream app [Wavestr v0.17.1](https://github.com/oluengo/wavestr/releases/tag/v0.17.1) adds incoming live-event signature checks and a browser-session-only wallet option. Its [signed release](https://njump.me/nevent1qqsdc95rwe4y8l2ztawuefsqjwhukqrypn5ukczuux5qdmk9qp955ncprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjacd0) identifies Android and desktop support alongside web. Android backups omit wallet and remote-signer connection details. To avoid cross-device overwrites, syncing Nostr-backed favourites pulls the relay copy first and three-way merges against the last synced copy. Independent edits and intentional deletions can then survive. Web sync state follows the current Nostr account.

### NYM {#spl0itable-nym}

NYM tagged [v3.76.545+1188](https://github.com/Spl0itable/NYM/releases/tag/v3.76.545%2B1188) without uploaded GitHub binaries. Its source changes cover store-and-forward nearby phone-mesh messages and sealed handoffs to online phones alongside optional Tor/onion relays. A separate December 30 [signed Zapstore release](https://nostr.at/nevent1qqsrvf5ake6q9wanzf50y05gjynzwa4ekk45kswms8v2cca9fkd58mcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfcp9g8) publishes Android 3.76.545 with a matching signed package event and an available APK. Its store version code is 1193, distinct from the GitHub tag label. These sources do not establish a byte-for-byte match to a GitHub build or distribution on other platforms.

### Amethyst {#vitorpamplona-amethyst}

Amethyst's `main` [browser client](https://github.com/vitorpamplona/amethyst/pull/5235) (DMs, groups, calls, uploads) is [live at app.amethyst.social](https://github.com/vitorpamplona/amethyst/pull/5274) with login untested. Unreleased `main` adds user-hosted [Blossom and split-path relays](https://github.com/vitorpamplona/amethyst/pull/5246) plus [edit-safe relay settings and resumable sync](https://github.com/vitorpamplona/amethyst/pull/5230), replacing relay.nostr.com with [relay.nostrcheck.me](https://github.com/vitorpamplona/amethyst/pull/5275) for new DM inboxes. It includes [`amy` scripting and remote-signer pairing controls](https://github.com/vitorpamplona/amethyst/pull/5240), flag-gated [`amy mcp --app`](https://github.com/vitorpamplona/amethyst/pull/5276), and [pre-approval remote-signing consent previews](https://github.com/vitorpamplona/amethyst/pull/5259) using only the matching account's cached data. It renders [Iris Games NIP-82 manifests](https://github.com/vitorpamplona/amethyst/pull/5224), supports [Catallax-compatible bounties](https://github.com/vitorpamplona/amethyst/pull/5286) with NIP-75 goals, and for NIP-34 adds approval-gated [translation PRs](https://github.com/vitorpamplona/amethyst/pull/5280) and saves [NIP-37 Git-issue drafts](https://github.com/vitorpamplona/amethyst/pull/5262) that survive rejected or timed-out signatures and prevent duplicate submission. A zap.stream [standard-HLS fallback](https://github.com/vitorpamplona/amethyst/pull/5283) is in iOS/macOS source only (Apple release unconfirmed). Personal Android prerelease [v1.23.0-personal2](https://github.com/vitorpamplona/amethyst/releases/tag/v1.23.0-personal2) packages responsiveness work (merged source in #53), showing recently responsive DVMs without heartbeats and adding long-press custom zaps.

### Zap Cooking {#zapcooking-frontend}

Untagged frontend `main` (production rollout unverified) adds a [unified composer](https://github.com/zapcooking/frontend/pull/1296) with unsigned-draft [Recipe/Read previews](https://github.com/zapcooking/frontend/pull/1373) and content-preserving [reply/quote switching](https://github.com/zapcooking/frontend/pull/1382). Its [one-minute signing timeout](https://github.com/zapcooking/frontend/pull/1345) unlocks editing and ignores late signatures. [Pantry-only posts/retries skip inbox relays](https://github.com/zapcooking/frontend/pull/1297). Cross-client author-signed [recipe-comment deletion](https://github.com/zapcooking/frontend/pull/1346) preserves replies. An [edit-conflict guard](https://github.com/zapcooking/frontend/pull/1356) checks on open and publish (including after external signing), prompting on newer recipe versions or deletions. It cannot prevent simultaneous writes or see events only on skipped/unreachable relays. Encrypted kind-30078 [wallet backups](https://github.com/zapcooking/frontend/pull/1363) support [Sidecar/Wisp restores](https://github.com/zapcooking/frontend/pull/1274), requiring two relay confirmations and reporting unconfirmed relays. Uncertain one-tap NWC/Spark zaps stay [pending without re-prompting](https://github.com/zapcooking/frontend/pull/1383). An open [multi-wallet proposal](https://github.com/zapcooking/frontend/pull/1377) would keep NWC and Spark connected alongside browser wallets and remember per-account/browser payer selection. It would discover Sidecar and Coaster without a popup. Separately, [PR #1281](https://github.com/zapcooking/frontend/pull/1281) and [commit 2693d5f](https://github.com/zapcooking/frontend/commit/2693d5f342962eba62c86578a261dbde0a72a1f3) cover scheduled Nostr DM renewal reminders for eligible Lightning-paying members (one per membership/end date with failed-run alerts). Source lists four relays. A production migration record reports reminders enabled December 29 at 15:03 UTC, with no first delivered DM independently observed. On [Android](https://github.com/zapcooking/zap_cooking_android), [signed 1.10.3](https://njump.me/nevent1qqsxr98p8x204ametw2amq70d98pqeu44z298h8nlqrrdnuj035ku3qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetklegqtt) restores private-message loading with external signers like Amber.

### Armada {#armada}

[Armada](https://armada.buzz) shipped a [signed release](https://njump.me/nevent1qqs25424qcq904temdf0pv8aa6565wy844vrknapj3hjcg04fj7rc8cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk63v6rk) adding threads, unread markers, subchannels, and join requests, with each feature applying specifically to relay-based servers.

### NoorNote {#77elements-noornote}

NoorNote's [signed releases](https://njump.me/nevent1qqs8vcd3c2vhf04x7kxtx4lg3vhzx83ctelhhungg4h6z6jmyd4u3vsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcqxn8t) add a cross-device ebook library and direct passage quotes into notes. Those releases also include the nostr.build dashboard, and 2.3.2 adds direct ebook uploads for qualifying account plans. Two December 29 signed notes, [one post](https://nostr.at/nevent1qqs95k0vt9l0l8melka0rtl03aqmzrnf6km3dpk5v2vrgu5tuyshn0qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknp0zdf) and a [separate post](https://nostr.at/nevent1qqsqdlxy5ny9reg0u6r2thu7hwuv9kpt8jypz42e97rm8k8l0ftm9rcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk7j93d4), cover Android 2.3.3 and 2.3.4. Android 2.3.3 uses a three-way merge for follows, bookmarks, mutes, and tribes. The merge preserves deletions and applicable private metadata, and it queues edits made mid-sync. Android 2.3.4 filters replies on-device. Followed authors and authors explicitly marked Not spam stay visible, and users can reveal and override hidden replies. GitHub has no matching public release tags for 2.3.3 or 2.3.4, and other platforms remain unverified.

### GitWorkshop {#gitworkshop}

GitWorkshop's [signed release](https://njump.me/nevent1qqsdxz8tvew6u0jjzcms6fwm2gpvm2wn79xq5kdjn2n0rptm9jtx92cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkymclfl) for Nostr-native git lets users compare pull request revisions and reopen the diff a reviewer saw. The release also brings cross-repository reviews and agent replies into the inbox.

### Imwald Android {#git-imwald-eu-silberengel-imwald-android}

Imwald Android's earlier [signed releases](https://njump.me/nevent1qqsqfrd4j2hwxww65z6d45jtwskxz2qshpdvuw4zh3ysuan5qc4k0agprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8e70ns) restore Amber use and add draft note search and embedding plus published kind 30030 emoji packs. Version 0.5.28 removes the previous private-DM surface. December 29 Android [v0.5.31](https://git.imwald.eu/silberengel/imwald-android/releases/tag/v0.5.31) resolves addressable thread roots from A/a coordinates, including Zapstore comments that omit E/e event tags. The release confines public search relays to search and ID lookup by default, and feeds and threads follow inbox and outbox routing. That routing can still use an explicitly listed relay. The [signed note](https://nostr.at/nevent1qqs23f2n67zsg9nuv4gpvdmur0kqea9ecnu2fm75w4zw9kdagjkj9ksprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfrhm06) and Zapstore listing align with the forge release, and runtime behavior remains unverified.

### SkateSpots {#skatespots}

[SkateSpots](https://skate-spots.org) improves backgrounded Nostr group-call acknowledgments and missed-call handling across a 111-build Android [release series](https://njump.me/nevent1qqs868w0mavnx9xtm76gh0tq9ydgv73xg8cm7uutu27g4y5nlhmn38gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkenngxp). The series also improves encrypted room recovery and retires legacy [NIP-17](/en/topics/nip-17/) metadata polling.

### Hopp {#gitlab-com-nodesignal-hopp}

A [signed release](https://njump.me/nevent1qqswe890tdz8qdf9ekmtwd2cnmzxzh45980wv2pmshxu4qq9y6mauesprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk9apx65) of [Hopp](https://gitlab.com/nodesignal/hopp) lets podcast listeners publish a clip under its episode on Nostr. Replays can include original live chat as a timeline and separate view.

### Agora Spot {#gitlab-com-soapbox-pub-agora}

[Agora Spot](https://agora.spot), a Nostr Bitcoin donations app ([official project](https://gitlab.com/soapbox-pub/agora)), ships [signed release 2.12.3](https://njump.me/nevent1qqsqtts93y02kjswsg4t3h39lnlzqysmu3n9uf77aqheh7v9w50s22sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8a0p67). It identifies the zap recipient before payment and counts campaign donations and Bitcoin zaps only after it finds the payment.

### Magnetar {#awake-devel-magnetar}

Prerelease [v0.4.0](https://github.com/awake-devel/magnetar/releases/tag/v0.4.0) resumes interrupted Nostr crawl passes without treating same-second bursts as history's end. It copies Nostr events and relay settings into a new database and cannot start on the old one.

### Dogfight '44 {#smartalb-dogfight-44}

Browser game [Dogfight '44](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/README.md) discovers arenas via a [Nostr lobby](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/docs/MULTIPLAYER.md), defaulting to WebRTC with experimental Nostr-relay gameplay. Tagged [v2.7.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.7.0) ships signed squadron membership workflows and opt-in encrypted logbook sync, extended in [v2.13.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.13.0) to first-login restore and aircraft paint. [v2.9.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.9.0) adds in-match text radio for protected Nostr and squadron audiences. [v2.11.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.11.0) brings the public Ready Room (guest reading, signed-in posting) and private NIP-17 arena invites. [v2.14.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.14.0) expands the arena and links the existing [nsite](/en/topics/nip-5a/) mirror. Production deploys gain bounded per-server single-worker retries for both Blossom providers ([v2.15.2](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.2)) and daily replica verification and repair ([v2.15.3](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.3)). Outside tagged gameplay and the production mirror, merged `main` CI ([PR #144](https://github.com/SmartALB/dogfight-44/pull/144), [PR #149](https://github.com/SmartALB/dogfight-44/pull/149)) provisions one Blossom nsite preview per eligible feature/bugfix branch once checks pass, keeping the last passing one.

### nostrface-relay-startos {#bitcoinismoral-nostrface-relay-startos}

nostrface-relay-startos [v0.4.0_10](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_10) (packages inspected, no live StartOS install) limits Gitea discovery to connected-account repos. Public mirroring defaults off while private publishing requires opt-in and topic (upgrades reset both off without retracting events). [v0.4.0_9](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_9) synced past failures with published-only records and health-check error reporting.

### relayscout {#jxck-s-relayscout}

Release [v0.1.5](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.5) preserves completed discovery reads when slower sources time out, following [v0.1.4](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.4), which gives each source one connection and its own memory budget.

### iris-kit {#mmalmi-iris-kit}

Hashtree adds two default relays supporting replaceable-event retention and Negentropy sync in [runtime-v0.2.62](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.62) and [runtime-v0.2.64](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.64). Shared Nostr helpers sanitize article image URLs, and Hashtree tooling serves potentially active content as downloads.

### nostr-pubsub {#mmalmi-nostr-pubsub}

TypeScript transport release [nostr-pubsub-ts-v0.5.56](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.56) stops relay reads until the time a relay reports and recognizes the wording used by Damus's relay.

### Plebeian Signer {#plebeianapp-plebeian-signer-v3}

Plebeian Signer [v1.6.0](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.6.0) names the site or relay in plain-language approval prompts and saved permissions, and lets authorized Plebeian nodes raise status alerts and close them when reporting recovery.

### Bouquet for Android {#kengirie-bouquet-android}

Bouquet for Android reads [NIP-5A](/en/topics/nip-5a/) sites, fetching signed manifests from Nostr relays and files directly from [Blossom](/en/topics/blossom/) servers. Its [v0.3.0](https://github.com/kengirie/bouquet-android/releases/tag/v0.3.0) update, [signed on Zapstore](https://njump.me/nevent1qqsy4a07g6qxmhzkl7dkk05lmw63m4gc98r9h9dknlhl8ldejlw4fegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkt52tkv) December 30, keeps a website available in the system browser with a foreground service that stops after 10 minutes of inactivity.

### Voca {#zapstore-voca}

Voca published packaged Android [v1.10.0](https://njump.me/47403782a94f89a3af2126b04eaa15d7bd8e059a555ab3e9df99b0f460191cae) in Zapstore, adding an encrypted local database to store its subscription inbox of full-text [Nostr articles](/en/topics/nip-23/) alongside RSS and Atom. The release also includes Nostr relay handling fixes.

### Nix Relay {#satstack-nix-relay}

Nix Relay's tagged [v0.2.0](https://github.com/satstack/nix-relay/releases/tag/v0.2.0) release publishes a NixOS strfry operator flake.

### Nymbot {#spl0itable-nymbot}

Nymbot's [developer-signed Android 1.0.11](https://nostr.at/nevent1qqsplpn05hettl5r4d8p63hzz5l0ft2e3kz2lt7paflyhplxvf0fzpsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkxavy0a) syncs edits across devices. It deduplicates replies from two routes and guards against duplicate scheduling. Repository and research tasks continue on the service after the app closes unless disabled. Team tasks do the same.

### OnlyBoosts Radio {#reedbtc-onlyboosts-radio}

The OnlyBoosts Radio alpha [1.0.0-rc30](https://github.com/ReedBTC/onlyboosts-radio/releases/tag/1.0.0-rc30) Android APK supports manually sending Nostr boost notes compatible with the web client. It also includes optional wallet-funded auto-boost preferences synced to Nostr.

### Randooom {#sixcy-26-randooom}

Randooom's public [Android v2.4.1](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.1) APK ships chat report/block and audio messages. It adds local/wire/backup message expiry without third-party relay guarantees. [v2.4.0](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.0) adds signed kind-1 replies from an optional public in-feed assistant. Firebase accounts and LiveKit calls stay separate from Nostr messaging.

### rIRC {#sixcy-26-rirc}

[rIRC v1.0.4](https://github.com/Sixcy-26/rIRC/releases/tag/v1.0.4) for Android supports legacy [NIP-04](/en/topics/nip-04/) direct messages when the recipient's public key is known. The release also shows message send status after relay acknowledgement and adds explicit relay management.

### Nek.uno {#iami-earth-nekuno}

[Nek.uno](https://nek.uno/) [v7.2.0](https://github.com/iami-earth/nekuno/releases/tag/v7.2.0) packages separate browser HTML and Android APK assets from [source](https://github.com/iami-earth/nekuno/commit/c876205b92e97e576adf1f5db4313cc441aebe81) with invitation-code matching, default group-only visibility and an optional standalone limited Nostr board relay for peer discovery where public boards are blocked. Prior [v7.0.0](https://github.com/iami-earth/nekuno/releases/tag/v7.0.0) shipped HTML/Android shared-light temporary relay sync alongside MQTT and direct peer links. Android [v3.0.0](https://github.com/iami-earth/nekuno/releases/tag/v3.0.0)–[v4.0.0](https://github.com/iami-earth/nekuno/releases/tag/v4.0.0) used signed Nostr discovery, MQTT and WebRTC, while [v3.0.1](https://github.com/iami-earth/nekuno/releases/tag/v3.0.1) added persistent profiles.

### PosterChan {#posterchan}

Android 1.0.2800 release notes on the [Zapstore app listing](https://zapstore.dev/apps/place.poster.chan) report that trending and post lookups stay on selected relays and that discovery retains its relay choices across reconnects. The [signed release event](https://njump.me/nevent1qqs8f30v3ghpv5gpnhzk4h9jerft3u94ww3xsxdwwg2rpzgths68lygprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsyk44m7swf9evxazyj0t9h3qmwkj0jkxzqs8hc2f39eautul2kh4strfmfl) identifies that exact release.

### Brezn {#dabena-brezn}

Brezn Android [build 146](https://github.com/DaBena/Brezn/releases/tag/build-146) [opens shared Nostr note links](https://github.com/DaBena/Brezn/compare/build-145...build-146) and [uses secure relay hints](https://github.com/DaBena/Brezn/commit/3dfdee60ca78da76733471f8920704adb4aba25c) to find the note or thread. [Build 150](https://github.com/DaBena/Brezn/releases/tag/build-150) accepts [NIP-96](/en/topics/nip-96/) upload file URLs on subdomains of the configured upload server [only when scheme and port match](https://github.com/DaBena/Brezn/commit/ef4199a425f8366b4d49e8a8fdd0980de08c7afa).

### Scroop {#scruple-money-scroop}

Scroop's tagged [v0.2.1](https://github.com/scruple-money/scroop/releases/tag/v0.2.1) arm64 Android APK ships forum Scruple zaps (including [#34](https://github.com/scruple-money/scroop/pull/34)) and retains the mainnet eCash support that began in v0.2.0. It restores eCash balance and history from a 24-word phrase alongside SeedQR import/export and adds opt-in [encrypted relay seed backups](https://github.com/scruple-money/scroop/pull/40) that publish to user Nostr relays only on request, with stored-copy confirmation and account-key decryption. Relays may retain replaced copies.

### FolioSteward {#lonniev-foliosteward-mcp}

[FolioSteward v0.1.0](https://github.com/lonniev/foliosteward-mcp/releases/tag/v0.1.0), tagged on Dec 29, is an MCP server for estate administration. The [README for this release](https://github.com/lonniev/foliosteward-mcp/blob/229b76ef328df35e56242bd66df18b48e82e8b05/README.md) describes Nostr npub sign-in and a contact roster keyed by npub with optional NIP-05. It also documents signed decisions sent over Secure Courier, with the response event ID retained.

### Witchat {#barefootjoey-witchat}

[Witchat v0.2.0](https://github.com/BarefootJoey/witchat/releases/tag/v0.2.0) ships private groups that interoperate with iPhone Bitchat and can use Nostr relays when Bluetooth peers are out of range. The maintainer tested group creation across Witchat and iPhone, though the out-of-range Nostr path was not tested in the release notes. The Windows executable is unsigned.

### Streets {#eyemono-moe-streets}

In [Streets v1.30.0](https://github.com/eyemono-moe/streets/releases/tag/v1.30.0), the post menu provides copyable HTML for embedding Nostr posts on other websites. A [December 29 production deploy](https://github.com/eyemono-moe/streets/actions/runs/52556331280/job/162612091209) matching the release tag shipped the update to the live site at [streets.eyemono.moe](https://streets.eyemono.moe).

### Postilla {#isolabellart-postilla}

Postilla [v2.5.0](https://github.com/isolabellart/Postilla/releases/tag/v2.5.0) ships a signed Android APK. It follows Nostr reference hints and authors' published relay lists beyond configured relays. Opt-in per-account marketplace search via All queries temporary connections without changing saved relays, remembering useful external sources for a limited time. Discovery does not establish payment support. Android removes Anonymous mode and the NIP-29 Communities interface. Tor stays a separate setting.

### Disgus {#carlitoplatanito-disgus}

[Disgus v0.2.6](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.6), an update to the Nostr comments widget for websites, keeps newly pasted signing keys in memory and removes previously persisted pasted keys on load. Its NIP-05 badges now require the claimed domain to confirm the commenter's key.

### ClipRelay {#tajava2006-cliprelay}

In [ClipRelay Android v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/android/v0.3.2), the Nostr clipboard synchronizer now retains bunker (remote-signer) sign-in across restarts and scans pairing QR codes without Google Play services. Both the Android update and [ClipRelay desktop v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/desktop/v0.3.2) end a stalled sign-in after 60 seconds.

### nostr-login {#tsukemonogit-nostr-login}

[`@konemono/nostr-login` 1.18.0](https://registry.npmjs.org/@konemono%2fnostr-login/1.18.0) on npm ([`v1.18.0` tag](https://github.com/TsukemonoGit/nostr-login/releases/tag/v1.18.0)) sends the site origin and icon in [NIP-46](/en/topics/nip-46/) connect metadata so users recognize the requesting app on bunker approvals. It also sends the app name (defaulting to the hostname unless integrators set it), which applies to Nostr Connect URLs.

### Kilowallet {#kilombino-kilowallet}

The stable [v1.8.6](https://github.com/Kilombino/kilowallet/releases/tag/v1.8.6) release lists an Android APK on GitHub and adds safeguards to Nostr-relay-coordinated Kilojoin rounds. Signing is now restricted to the reviewed transaction and signing window, and v6 member signature records are persisted immediately so crash recovery respects the reservation. Published notes say the existing Kilojoin protocol remains unchanged.

### tendrl {#limina1-tendrl-engine}

In [Tendrl Engine v0.28.0](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.0), the composer generates per-kind `d` and `published_at` defaults and locks them until explicitly edited. New NIP-54 wiki identifiers resolve wikilinks, and renaming a published address leaves the old event intact. [Release v0.28.1](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.1) filters the publication feed to authors with profiles by default. The current user and assistant always appear, as do configured authors. Users can change that preference, and their local timeline stays unfiltered. Both releases include public Android and server builds.

### Hashtree {#mmalmi-hashtree}

[Hashtree v0.5.39](https://github.com/mmalmi/hashtree/releases/tag/v0.5.39) publishes cross-platform binaries, updates older Haps compatibility, and keeps the default audit threshold. Its fallback requires unaudited installed and target versions matching the pinned publisher and version, stopping on dependencies, warnings, mutes, or missing data. Newer clients determine eligibility. Packaged `git-remote-htree` [preserves existing branches](https://github.com/mmalmi/hashtree/commit/d6552228d16159ce3454ad253c1c89a14f75947e) during multi-ref pushes and retries on concurrent branch changes. [Live Nostr mirroring](https://github.com/mmalmi/hashtree/commit/ff9aee5ef84c98799006c402535d8f0a84ac3c12) stays active with queued events during profile transaction lock contention and awaits a successful initial snapshot before the configured startup history pass.

### ApiForge {#zer-0ne-apiforge}

ApiForge, a desktop API client, published its first stable release, [v0.1.0](https://github.com/Zer-0ne/apiforge/releases/tag/v0.1.0), on December 28. GitHub lists an x86_64 Linux tarball and an x86_64 Windows ZIP for the release. The [v0.1.0 README](https://github.com/Zer-0ne/apiforge/blob/v0.1.0/README.md) notes that the client can share workspaces as signed [NIP-78](/en/topics/nip-78/) kind-30078 events on public Nostr relays. A share with no recipient encryption is public plaintext.

### Postr {#app-postr}

Android Nostr composer [Postr](https://gitworkshop.dev/npub1qwkd5wzftcxquuhtkcg0xn9ed7evksluuppf7qdmdh34ywe9uncs5uqfvl/postr) published signed release [1.4.0](https://nostr.at/nevent1qqsw00f4uruc68cyf53sc7z8vggke686pykzqta8am7naeaqk9h9frsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkf0dcty) on December 29, referencing commit 949d5de0d3863ec624202a224b847f47f0031584. The release opens relay connections while Amber requests approval. Relays can see the connection address, and the client sends no note data beforehand. Postr signals success after verifying the exact signed post returned by the first relay. Other relay deliveries continue in the background, and Last post lists per-relay outcomes. Live posting was not tested.

### Allod {#allodme-allod}

We covered the [NIP-47](/en/topics/nip-47/) fee-cap proposal in the August 26 issue. While the NIP draft in [PR #2444](https://github.com/nostr-protocol/nips/pull/2444) remains open, Allod has now shipped wallet-side support in [nightly-20261230-1039](https://github.com/allodme/allod/releases/tag/nightly), published December 30 from [master merge 4450381](https://github.com/allodme/allod/commit/44503816c339f6f375b4b8b87b5cfc53cf573aad) as a prerelease build that the forge labels untested. In this build, the wallet honors optional `max_fee` on Nostr Wallet Connect `pay_invoice` and reports `FEE_LIMIT_EXCEEDED` when its route search finds no route within the requested cap. Stable [v0.8.5](https://github.com/allodme/allod/releases/tag/v0.8.5) points to `fe45893` and does not include this change.

### Mado {#oluengo-mado}

[Mado](https://github.com/oluengo/mado/blob/v0.14.0/README.md) generates a self-hostable static website from the author's [Nostr articles](/en/topics/nip-23/) and notes. Its tagged December 28 [v0.13.0](https://github.com/oluengo/mado/releases/tag/v0.13.0) release pages each relay independently and counts [NIP-57](/en/topics/nip-57/) receipts signed by the author's Lightning server. Release [v0.14.0](https://github.com/oluengo/mado/releases/tag/v0.14.0) renders profile mentions as names linked to their Nostr profiles, and GitHub lists a prebuilt static-site ZIP whose downloaded bytes match its published digest.

## In Development

### Sovereign Podcaster {#sovereign-podcaster}

[sovereign-podcaster](https://gitworkshop.dev/npub1v25jqj332n630klwtqeqxgyrjl4alw4phmluhu2x6lcxzwy9m03suqexw3/nostr.sprovoost.nl/sovereign-podcaster) documents an operator-reported Castopod-to-Nostr move for two shows, retaining live RSS and [Blossom](/en/topics/blossom/) redirects. Draft episode events using [NIP-F4](/en/topics/nip-f4/) are not yet on public relays, and production agent publishing is untested.

### YourSpace {#yourspace}

[YourSpace](https://yourspace.live) separates [phone and desktop layouts](https://gitlab.com/soapbox-pub/yourspace/-/commit/26abf4fee4cc42c45df1ab49bde3c7b6471257f8) for Nostr-backed widget homepages. Publishing writes a named [NIP-5A](/en/topics/nip-5a/) nsite and viewer under the user's key for compatible gateways to serve independently. A separate main-branch commit adds [visitor widgets](https://github.com/soapbox-pub/yourspace/commit/519ebb328a8f1b316c0f1e6086a95191679d9a28) for no-login [NIP-5D](/en/topics/nip-5d/) mini apps and [NIP-88](/en/topics/nip-88/) polls alongside owner [NIP-99](/en/topics/nip-99/) listings. Checked source leaves the live widget revision undetermined.

### nostr-vpn {#mmalmi-nostr-vpn}

Source [merged into dev](https://github.com/mmalmi/nostr-vpn/commit/5898a3cfc16ddf1799711ba3f2d13df1a6748e6d) extends the v2 roster with DNS settings and custom IPs while adding subnet routes and cross-platform access controls for traffic routed over FIPS. Signed Nostr VPN [4.2.0](https://njump.me/nevent1qqsqqzd3l6cky9ag9h0kadxfkj8emq82myee68hdyuennuwjr7ep0scprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk2n8fsn) provides an Android ARM64 binary for its mesh, which uses Nostr for peer discovery and signaling.

### Edufeed {#edufeed-app}

Merged [edufeed-app](https://njump.me/nevent1qqsgr4pkwwjwzv849v9pnt4j6g6g99930wfqsrz7gdssnpclv9tfkjqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcg8fmf6) source adds relay hints to kind 16 [NIP-18](/en/topics/nip-18/) reposts, trims copied emoji-pack URLs and uses one h tag per community on calendar events, with registry-of-kinds tag-builder tests.

### Bigbrotr {#bigbrotr-bigbrotr}

On unreleased `dev`, Bigbrotr adds an authenticated read-only archive WebSocket, [HTTP and CLI audit queries](https://github.com/BigBrotr/bigbrotr/pull/2781), and restart-free queuing, while [sightings checks](https://github.com/BigBrotr/bigbrotr/pull/3040) run before event bodies. Discovery uses [bounded batches](https://github.com/BigBrotr/bigbrotr/pull/3042) with missed-discovery status, and CLI and HTTP statuses [report failed archive statistics and pending retries](https://github.com/BigBrotr/bigbrotr/pull/3018) separately from discovery failures. Census reads [cap memory](https://github.com/BigBrotr/bigbrotr/pull/3044), and view, policy, or limit edits [skip re-collection](https://github.com/BigBrotr/bigbrotr/pull/3039). A [storage-layout update](https://github.com/BigBrotr/bigbrotr/pull/3006) requiring a fresh `dev` record dates NIP-77 absence and separates mid-audit session ends. The branch also [deduplicates census retries](https://github.com/BigBrotr/bigbrotr/pull/3009), provides [cheaper known-event-ID lookup](https://github.com/BigBrotr/bigbrotr/pull/3049) for NIP-77 sync, and runs [hourly collector reprobes](https://github.com/BigBrotr/bigbrotr/pull/3032) when a new relay probe has no event IDs and provenance is enabled, keeping weekly retries otherwise.

### nostream {#cameri-nostream}

Development on `rewrite/main` serves configured peers [NIP-77](/en/topics/nip-77/) negentropy after [NIP-42](/en/topics/nip-42/) auth and adds a read-only seller-ledger inspector. It keeps deletion requests targeted by later deletions and coordinates same-author publishes with an active [request to vanish](https://github.com/cameri/nostream/pull/1717) so vanishing refusal persists. Replacement [DVM workers](https://github.com/cameri/nostream/pull/1699) await cleanup and child exit with bounded dispatch/recovery queues. Separately, `main` source [confirms stored slots](https://github.com/cameri/nostream/pull/1607) before acknowledging no-insert replaceable writes.

### Matrix Nostr Appservice {#haven-organization-matrix-appservice-nostr}

Merged into dev, Matrix Nostr Appservice attaches [NIP-30](/en/topics/nip-30/) emoji tags with images to notes and replies. An off-by-default Matrix profile-connection switch, admin-driven for existing profiles, also exposes a ghost's verified Nostr name or npub ([294792a](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/294792a7362df93e5ee76e54b53141ae20e620f1), [4251806](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/4251806439fb11aa636ab4d89e4b392b20d1b024), [72b0785](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/72b078500385d46ad753bce5450557b0c64a35ea)).

### Nostru {#i2dor-nostru}

Nostru's GitHub Chrome ZIP [v0.1.16](https://github.com/i2dor/nostru/releases/tag/v0.1.16) (Web Store availability unverified) adds DM quotes, post sharing, older profile/following recovery across relevant relays and optional watch-only Silent Payments. [v0.1.15](https://github.com/i2dor/nostru/releases/tag/v0.1.15) extended [NIP-46](/en/topics/nip-46/) [phone signing](https://github.com/i2dor/nostru/commit/339e0ccccb8356996cbc6d14b00656b04091f694) to relay auth and explicit DM handling (no extension keys, in-memory plaintext until lock). Earlier releases added NIP-84 [highlights](https://github.com/i2dor/nostru/releases/tag/v0.1.14) (auto-highlighting off) and opt-in NIP-22 [page comments](https://github.com/i2dor/nostru/releases/tag/v0.1.10) risking disclosure. [v0.1.8](https://github.com/i2dor/nostru/releases/tag/v0.1.8) stripped photo metadata before send-time upload (rejecting unscrubbable files) and allowed multi-server Blossom replication. [v0.1.7](https://github.com/i2dor/nostru/releases/tag/v0.1.7) set per-account relay configs (separate zap-receipt list) and could initialize imported accounts from published relay lists. Prior commits added local-account migration and signed nostru.net name-release claims.

### nostr-double-ratchet {#irislib-nostr-double-ratchet}

Sync changes [merged into dev](https://github.com/irislib/nostr-double-ratchet/commit/a195090d5e73c12bb5e737ff0ea243787ca7a825) let a device recover messages sent from the same user's other devices and establish sender device subscriptions from incoming writes. They also separate synced history from new activity.

### Nostr Emanator {#jooray-nostr-emanator}

In backend code merged into dev, nostr-emanator adds image and video uploads from its posting API and MCP server to an account's [Blossom](/en/topics/blossom/) servers and supports independent multi-account re-pairing ([`14c1597`](https://github.com/jooray/nostr-emanator/commit/14c1597401bdf6a72fdc2434983f64ef5158659d), [`9eb77b3`](https://github.com/jooray/nostr-emanator/commit/9eb77b31d5c9605abc97fc4a45ff1bd8abadc7fe)). Pairing sessions also bind to user and account along with purpose ([`89206c5`](https://github.com/jooray/nostr-emanator/commit/89206c53202cd321efd4b69e0d69caa44e2ba565)).

### web {#kernlize-web}

Merged into main, kernlize/web [#197](https://github.com/kernlize/web/pull/197) prompts on Nostr writes by default with time-limited grants for ordinary writes that clear on window close or account switch. Deletions and address replacements require separate approval.

### Elixir Echo {#leag1234-elixirecho}

Elixir Echo merged information channels with owner and moderator roles into its [default branch](https://github.com/leag1234/elixirecho/commit/503753cd5fe0593ab94d779ebdba4754349c61d0) ([commit 5e4b9b2](https://github.com/leag1234/elixirecho/commit/5e4b9b23e09d1c4dadb5be08d74ebc1715aa6f7a)), adding invite links plus public directory and search updates. There, linked personal devices sync pins and archive state for chats and channels through Elixir Echo's private Nostr relay channel, with [channel archive state persisted](https://github.com/leag1234/elixirecho/commit/8d0c9918bd8dd511edd922246c6766f4228d0216) after restarts. Further main-branch commits ([commit 0a62472](https://github.com/leag1234/elixirecho/commit/0a624722f0292474907ff69de0c286e95f20fd44), [commit 51435f8](https://github.com/leag1234/elixirecho/commit/51435f8936a6c26031b858bf7fe4fc9c586693f4), and [commit 44b7dd4](https://github.com/leag1234/elixirecho/commit/44b7dd4dab6877631b9892983686bb8ae1a80c88)) add reliability updates. A newly linked device receives the conversation's push targets so its messages can wake recipients, and Echo probes and replaces stale relay sockets on Android resume. Per-conversation storage retains a previous readable copy and can refill later messages from relays, while deployment and release remain unverified.

### Nostra Desktop {#lontivero-nostra}

Unreleased `master` adds bookmarks, relay reconnection, [NIP-17](/en/topics/nip-17/) DMs with [NIP-42](/en/topics/nip-42/) auth, and [followed articles](https://github.com/lontivero/Nostra/pull/81) ([NIP-23](/en/topics/nip-23/)). It tracks relay-dependent [outbox-routed interaction counts](https://github.com/lontivero/Nostra/pull/95) and renders [valid embedded-event reposts](https://github.com/lontivero/Nostra/pull/93) without fetched targets. The unreleased branch also adds a [live relay-traffic panel](https://github.com/lontivero/Nostra/pull/96), editable [local CEL spam rules](https://github.com/lontivero/Nostra/pull/97) with no cross-client format, and [draggable, reorderable side-by-side columns](https://github.com/lontivero/Nostra/pull/99) for feed, threads, authors, and sidebar pages. New public events carry default [NIP-89 client tags](https://github.com/lontivero/Nostra/pull/100) with per-account opt-out, excluding DMs and relay auth.

### White Noise Android {#marmot-protocol-whitenoise-android}

White Noise Android's [build 33 merge](https://github.com/marmot-protocol/whitenoise-android/pull/6513) draws selected `develop` code as development on `master`, not yet integrated into `develop` (no public release verified). It drops [Blossom](/en/topics/blossom/) backups and recovery-word restore (uploads remain), adding batched member removal and in-flight poll revisions. Unreleased `develop` [merges](https://github.com/marmot-protocol/whitenoise-android/pull/6466) add Orbot/Tor/SOCKS5 routing (bypassable by Firebase push), local recipient typing, relay-repair previews, mobile-data-gated [arrival-time media downloads](https://github.com/marmot-protocol/whitenoise-android/pull/6584), [busy-group catch-up](https://github.com/marmot-protocol/whitenoise-android/pull/6568) retries, and [background maintenance](https://github.com/marmot-protocol/whitenoise-android/pull/6566) for newly linked phones. HTML opens as [sanitized in-app text](https://github.com/marmot-protocol/whitenoise-android/pull/6547) without scripts, network, files, or external opening/forwarding. [Marmot agent setup](https://github.com/marmot-protocol/whitenoise-android/pull/6550) requires an always-on Linux or Apple silicon host. Open [PR #6603](https://github.com/marmot-protocol/whitenoise-android/pull/6603) would show and limit optional directory relays before account/signer setup, risking missed records. Open [PR #6592](https://github.com/marmot-protocol/whitenoise-android/pull/6592) would add AI Agents Settings with shared-chat agents' self-reported rights, full-key comparison, and a non-syncing local own-agent mark that changes no permissions.

### White Noise macOS {#marmot-protocol-whitenoise-mac}

On unreleased `develop` (installed version unverified), White Noise macOS merges private-conversation [Read Aloud](https://github.com/marmot-protocol/whitenoise-mac/pull/1579) accessibility, Lockdown Mode suppression of automatic received-media processing, Touch ID or Mac password app lock, cross-profile disappearing-message cleanup and local [Marmot](/en/topics/marmot/) chat-replacement state updates ([#1431](https://github.com/marmot-protocol/whitenoise-mac/pull/1431), [#1428](https://github.com/marmot-protocol/whitenoise-mac/pull/1428), [#1469](https://github.com/marmot-protocol/whitenoise-mac/pull/1469), [#1464](https://github.com/marmot-protocol/whitenoise-mac/pull/1464), [#1525](https://github.com/marmot-protocol/whitenoise-mac/pull/1525)). Open proposals would run bare-domain and `name@domain` NIP-05 lookups in New Chat, New Group and Add Members only on explicit request, not while typing or pasting ([#1576](https://github.com/marmot-protocol/whitenoise-mac/pull/1576)), and add per-chat All Messages or Only Direct Mentions modes surviving timed mutes ([#1575](https://github.com/marmot-protocol/whitenoise-mac/pull/1575)).

### Agora group client {#maxgfr-agora}

The Agora group client prototype (distinct from Agora Spot) merged into its default branch an offline queue that publishes groups and vouches as well as admissions once Nostr relays return, plus opt-in encrypted group backups on chosen storage for a second device (PRs [#47](https://github.com/maxgfr/agora/pull/47) and [#48](https://github.com/maxgfr/agora/pull/48)).

### NostrPC {#mnpezz-nostrpc}

[Merged into dev](https://github.com/Mnpezz/NostrPC/commit/13a3e38b455c6e0236a98edd8c4c13e43e69b8a0), NostrPC adds [NIP-46](/en/topics/nip-46/) and QR remote sign-in with saved bunker reconnection, plus explicit public drive and folder modes with public PC URLs separate from encrypted storage ([`359cc05`](https://github.com/Mnpezz/NostrPC/commit/359cc05f116aa1bb3249ff92820cdf4ad709a8a3), [`404ded2`](https://github.com/Mnpezz/NostrPC/commit/404ded20d024dbde325d582ea3df62aae199c305)).

### nostr-push-server {#nogringo-nostr-push-server}

Changes [merged into dev](https://github.com/nogringo/nostr-push-server/commit/76e79e054b3e6810f3db8368c47c1548691339cb) encrypt push notifications when a subscribing app supplies device keys, while existing keyless subscriptions keep their previous behavior.

### Bitchat {#permissionlesstech-bitchat}

Unreleased `main` [hardening](https://github.com/permissionlesstech/bitchat/pull/3097) hides Stealth Mode auto location presence and binds location actions to full signing identities, splitting gift-wrap publish/inbox Tor circuits and defaulting DMs to bundled-Tor relays. Stealth Mode halts Tor [geohash subscriptions](https://github.com/permissionlesstech/bitchat/pull/3122) (explicit channels remain). [Blocking](https://github.com/permissionlesstech/bitchat/pull/2756) purges queued DMs and suppresses read receipts (in-flight sends unretried). [Stopping bridging](https://github.com/permissionlesstech/bitchat/pull/3107) drops public-mesh-to-Nostr queues. [Group auto-media/Nostr startup](https://github.com/permissionlesstech/bitchat/pull/2979) requires invite-sender auth (legacy groups manual), while iPad gains [native split-view and keyboard shortcuts](https://github.com/permissionlesstech/bitchat/pull/3129).

### Grimoire {#purrgrammer-grimoire}

Grimoire's `main` adds distinct Scruple P2P order and receipt event cards, plus review cards and a readable kind 10022 draft tip configuration card ([#548](https://github.com/purrgrammer/grimoire/pull/548), [#549](https://github.com/purrgrammer/grimoire/pull/549), [#550](https://github.com/purrgrammer/grimoire/pull/550)).

### Scruple Talk {#scruple-money-scruple-talk}

Merged into `main`, Scruple Talk adds forum-server support for protected tips on forum posts and enables mainnet eCash admission in the forum codebase ([#18](https://github.com/scruple-money/scruple-talk/pull/18), [#19](https://github.com/scruple-money/scruple-talk/pull/19)). Both changes cover merged `main` source with no verified live deployment.

### @twig apps {#tami1a84-message}

@twig Message PR [#28](https://github.com/tami1A84/message/pull/28) defers automatic NIP-05 verification fetches and custom emoji images for unknown correspondents until they are added to contacts or replied to, keeping them active for the user's own identity and existing contacts. On `main`, four @twig repos add a hidden [NIP-07](/en/topics/nip-07/) or [NIP-46](/en/topics/nip-46/) first-sign-in option and relay-backed kind-10000 block lists: [Message](https://github.com/tami1A84/message/pull/18) publishes and consumes them, [Calendar](https://github.com/tami1A84/calendar/pull/16) and [Invitation](https://github.com/tami1A84/invitation/pull/16) filter requests, and [Emoji](https://github.com/tami1A84/emoji/pull/12) filters discovery. [Twig Post](https://github.com/tami1A84/post/pull/96) replaces 14-day startup fetches on `main` with incremental per-relay follow-feed resumption, overlapping the last cursor and advancing only after end-of-stored-events.

### @twig Invitation {#tami1a84-invitation}

@twig Invitation merged source changes letting hosts attach [NIP-88](/en/topics/nip-88/) polls ([#7](https://github.com/tami1A84/invitation/pull/7)). That polls change is verified by source tests only. In an unrelated main merge with no deployed build confirmed, PR [#23](https://github.com/tami1A84/invitation/pull/23) adopts the same end-of-stored-events cursor advance and two-day overlap scheme as [Calendar #25](https://github.com/tami1A84/calendar/pull/25), applying separate relay/query cursors to invitations, RSVPs, and deletions.

### @twig Photo {#tami1a84-photo}

On unreleased `main`, Photo's new link-viewable shared-album entries use public, Invitation-compatible Nostr events (member-only additions), leaving existing encrypted albums private ([#15](https://github.com/tami1A84/photo/pull/15)). [Invitation #17](https://github.com/tami1A84/invitation/pull/17) displays those albums in Photo for organizers and eligible respondents. With listed hosts unavailable, uploads use default [Blossom](/en/topics/blossom/) hosts ([#21](https://github.com/tami1A84/photo/pull/21), [#23](https://github.com/tami1A84/photo/pull/23), [#26](https://github.com/tami1A84/photo/pull/26), [#28](https://github.com/tami1A84/photo/pull/28)). Album/library readers track per-relay end-of-stored-events cursors for incremental reads and apply deletions ([#30](https://github.com/tami1A84/photo/pull/30)).

### @twig Post {#tami1a84-post}

On main, @twig Post adds kind 30023 article composing, previewing, publishing and editing (retaining other tags), plus video uploads stripping embedded capture metadata before sending ([#93](https://github.com/tami1A84/post/pull/93), [#94](https://github.com/tami1A84/post/pull/94), [#95](https://github.com/tami1A84/post/pull/95), [#75](https://github.com/tami1A84/post/pull/75), [#81](https://github.com/tami1A84/post/pull/81)). A main merge pools separate read filters onto one WebSocket per relay (distinct from #96 per-relay read cursors), queuing requests and backing off on relay subscription refusals ([#97](https://github.com/tami1A84/post/pull/97)). In maintainer 200-follow/15-relay runs (unit tests and simulated relays only), pooling cut opens from 32 to 15 on reconnect and 34 to 15 fresh. Another main merge checks quoted zap invoice amounts and avoids immediate retry on uncertain payment status ([#98](https://github.com/tami1A84/post/pull/98)).

### @twig Relay {#tami1a84-relay}

@twig Relay merged source updates to back up signed public events locally as JSONL and selectively republish them to new relays before changing relay lists. It also expands combined archive browsing with deletion requests and adds secondary bunker or browser-extension sign-in ([#22](https://github.com/tami1A84/relay/pull/22), [#26](https://github.com/tami1A84/relay/pull/26), [#30](https://github.com/tami1A84/relay/pull/30)).

### Nostr Spring Boot Starter {#theborakompanioni-nostr-spring-boot-starter}

Untagged `devel` branch work adds configurable SQLite/PostgreSQL event storage with PostgreSQL cross-process live delivery, plus example-relay and allowlist [NIP-62](/en/topics/nip-62/) request-to-vanish handling ([#275](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/275)) that, when enabled, [skips subscriber forwarding for handled events](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/ecea25ceb00cd4958a219e778ed79fc2d94a85e0). It includes an experimental [relay plugin API](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/284) (decisions, publication, custom commands, reads), example-relay [rate limits](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/286), and an opt-in [operator-only loopback connector](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/5983414d5483213e71cb924a6ffe12a2090529e3) recognizable to plugins. When database-backed, an opt-in pubkey allow/ban plugin [applies changes across processes](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/f8855b4499ad6579fb9aa27f53ebef6c95046f92) without in-memory refresh, though table migration requires re-adding existing allowlist entries. The relay [serves NIP-11 metadata](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/82126c00b2c5b175e5e2e15b2bd3a9ecb87aba76) under Spring context paths, while relay AUTH [keeps one successful NIP-42 reply](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/fcfe7b76254df949e19d172c199a5b3323dad03a) if an application listener fails afterward.

### Safebox Acorn {#trbouma-safebox-acorn}

With changes [merged into dev](https://github.com/trbouma/safebox-acorn/commit/5fe862eda9358ad10f40e9c416ed241407a2fccd) ([`64ae210`](https://github.com/trbouma/safebox-acorn/commit/64ae2103056b9d8fd27f1924c6a0786644c0a004)), Safebox Acorn verifies standalone application records before updating the index and allows migration from previous snapshots. The last good version survives interrupted saves. On the default main branch, an [unreleased commit](https://github.com/trbouma/safebox-acorn/commit/daf0c06b87110f2b41886683835450e674f21315) consolidates eligible Clear records after payment while preserving sat balances and customer change. It writes an encrypted relay-backed checkpoint and verifies the replacement record before retiring the originals.

### BitBlik {#bit-blik-bitblik}

Changes [merged into dev](https://github.com/bit-blik/bitblik/commit/60ee49e2f35f262db8cf11407dffbf906f6cef26) make dispute and deposit chats look further back for [NIP-17](/en/topics/nip-17/) timestamp offsets and query relays on manual refresh. The dev branch also keeps disputed offers accessible until a maker refund and adds Nostr build-publication tooling ([`08bc8b9`](https://github.com/bit-blik/bitblik/commit/08bc8b938eb6bf0652a4e59742a564bd8ce9f518), [`bfe13bf`](https://github.com/bit-blik/bitblik/commit/bfe13bf54ca98f5d04a3a4b484c6dbdd812c7640), [`16ed2a7`](https://github.com/bit-blik/bitblik/commit/16ed2a79f421c5043540d2f77c9b9efe1bb86add)). Separately, BitBlik published four signed Linux x86_64 coordinator and dashboard releases: [0.14.1](https://njump.me/nevent1qqsyxpl267nml29ltdwg3c7ht9uql2t3jc536e0zjyy4npthajhwd0spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq9v09hs) and [0.14.2](https://njump.me/nevent1qqs0gm56ruu5g4v79hxhdarg9ctdwgfmakad5tyugka36l34qhhqhwspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq640z94) add coordinator and NWC relay reachability fallback without changing advertised relay lists, [0.14.3](https://njump.me/nevent1qqswfl6plme4k6c0uy0nh4c4ecc6h84pw7cynse3xf6znmym28atn8spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq2xadnh) reconciles delayed BOLT12 payouts and resumes stuck offers, and [0.14.4](https://njump.me/nevent1qqs0dthv0x5kdqsx8aaag28yp3ynvhg20ps4n4tv7y0e8xhy2ksdyhspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtquya97f) asks capable wallets to enforce the BOLT11 fee cap through the open NIP-47 fee-cap extension. Fee-cap enforcement requires wallet support.

### Buzz {#block-buzz}

Buzz tagged [relay-v0.5.0](https://github.com/block/buzz/tree/relay-v0.5.0) without a GitHub Release, though [Compose/Helm defaults](https://github.com/block/buzz/pull/10695) confirm its published GHCR relay image (hosted gateway and production rollouts unverified). [Release history](https://github.com/block/buzz/pull/10694) notes Compose tested, Helm untested, 0.3.0 upgrades requiring 0.4.0 first, and pre-upgrade cleanup on stores ever below 0.3.0. The tag drops OpenSearch Serverless, pages [HTTP search](https://github.com/block/buzz/pull/10682) past inaccessible hits, and expands [deletion plans](https://github.com/block/buzz/pull/10577) deployment-wide with deadline-bound identity-provider retries. It adds a source-only NIP-98 [operator CLI](https://github.com/block/buzz/pull/10684), owner-role [agent removal](https://github.com/block/buzz/pull/10561) with last-owner transfer, and webhook [`p`-tags and thread keys](https://github.com/block/buzz/pull/10467) plus [authenticated indexed name lookup](https://github.com/block/buzz/pull/10675) for eligible listed channels on cold bindings (older relays may need retries). Its NIP-98 [signed self-role query](https://github.com/block/buzz/pull/10671) (NIP-SR) returns the caller's kind 39012 staff role without granting authority or enumerating staff. Companion [Buzz App v1.0.24-preview.5](https://github.com/block/buzz-app/releases/tag/v1.0.24-preview.5) is a prerelease. Separately, `main` [pins a resolved channel](https://github.com/block/buzz/pull/10630) in opt-in webhooks, [tracks group-DM thread-reply unreads](https://github.com/block/buzz/pull/10648), [keeps owners' read positions](https://github.com/block/buzz/pull/10655) on agent-relayed posts, and [publishes group discovery](https://github.com/block/buzz/pull/10649) before member notices, while development on `fix/put-user-discovery-before-notice`, not yet integrated into `main`, [orders each notice before later joins](https://github.com/block/buzz/pull/10659).

### ContextVM SDK {#contextvm-sdk}

[ContextVM](/en/topics/contextvm/) SDK merged source updates to its Nostr transport that verify incoming requests come from authorized senders and confirm responses target expected recipients ([#137](https://github.com/ContextVM/sdk/pull/137), [#138](https://github.com/ContextVM/sdk/pull/138)).

### Swarm {#hivetalk-swarm}

Server changes merged into main ([#96](https://github.com/HiveTalk/swarm/pull/96), [#103](https://github.com/HiveTalk/swarm/pull/103)) advertise upload support and align authorization checks across upload routes. They also accept both current base64url and legacy encodings.

### Iris Chat {#irislib-iris-chat-rs}

In protocol-engine source [merged into dev](https://github.com/irislib/iris-chat-rs/commit/9ad219a8ba58321b612bbe9cbfecdb3926179666), own-device sends target one device without queuing for unreachable targets, and unapproved sister devices no longer need to receive that sync response.

### White Noise iOS {#marmot-protocol-whitenoise-ios}

White Noise iOS merged source updates that surface relay reachability and info warnings with proposed repairs in settings. The updates also send KeyPackage deletion requests to relevant relays without retention guarantees and clear messages deleted for everyone during cache cleanup ([#1640](https://github.com/marmot-protocol/whitenoise-ios/pull/1640), [#1698](https://github.com/marmot-protocol/whitenoise-ios/pull/1698), [#1692](https://github.com/marmot-protocol/whitenoise-ios/pull/1692)). Open proposal [#1800](https://github.com/marmot-protocol/whitenoise-ios/pull/1800) would resolve public Nostr notes and articles shared in chat and open native preview cards in an inline reader where remote images wait for explicit user consent.

### MiniPod {#minipodnet-minipod}

In the clip app MiniPod, source merged into dev enables [notifications for every signed-in Nostr account on the device](https://github.com/MiniPodNet/MiniPod/commit/4f8dd9e049eaf9eedb91a86ab5250724bcd37a9e) alongside private-message updates across Android and iOS as well as web. It also includes only-me clips and deletion of one's own private clips ([commit 47a9679](https://github.com/MiniPodNet/MiniPod/commit/47a9679c08c13e6f3dd27d396fe77edc96779c79)).

### Mostro {#mostrop2p-mostro}

Maker-bond-enabled Mostro operators keep a bond attached when a maker rotates identity in [a change merged into main](https://github.com/MostroP2P/mostro/pull/1198). Separately, [an open startup-check pull request](https://github.com/MostroP2P/mostro/pull/1217) would require a configured token when admin RPC is enabled on a non-loopback address. Local loopback and disabled RPC remain supported.

### nostr-tools {#nbd-wtf-nostr-tools}

In merges on `master` with package delivery and client deployment unverified, [PR #619](https://github.com/nbd-wtf/nostr-tools/pull/619) makes [NIP-29](/en/topics/nip-29/) group-metadata subscriptions send requests and [PR #620](https://github.com/nbd-wtf/nostr-tools/pull/620) honors app-provided `fetch` on relay-info lookups. Separate changes [preserve address-identifier colons](https://github.com/nbd-wtf/nostr-tools/pull/621) and [keep compatible search terms in merged filters](https://github.com/nbd-wtf/nostr-tools/pull/623), while [PR #625](https://github.com/nbd-wtf/nostr-tools/pull/625) declares export paths for existing [NIP-40](/en/topics/nip-40/), [NIP-47](/en/topics/nip-47/), [NIP-55](/en/topics/nip-55/), and [NIP-77](/en/topics/nip-77/) modules. Other `master` merges let [pending NIP-46 signing](https://github.com/nbd-wtf/nostr-tools/pull/627) finish after relay switches and [close aborted pool subscriptions](https://github.com/nbd-wtf/nostr-tools/pull/628) across relays without dropping shared connections. Open [PR #630](https://github.com/nbd-wtf/nostr-tools/pull/630) clears the stale stored-events completion timer when a relay subscription closes, preventing post-close firing and preserving NIP-42 AUTH retry after slow signing. [Two regression tests](https://github.com/nbd-wtf/nostr-tools/pull/630/files) exercise both branches, though a signer that never responds can still require explicit caller cancellation.

### Nostr Mail Client {#nogringo-nostr-mail-client}

On unreleased `main` (live deployment unverified), Nostr Mail Client [splits publication defaults](https://github.com/nogringo/nostr-mail-client/commit/636cbaee18c81c49a3f7742cb57e5547d4989607) from settings suggestions for new accounts. Each gets three default servers per list: public relays, DM relays, and [Blossom](/en/topics/blossom/). For existing accounts, startup [list resending](https://github.com/nogringo/nostr-mail-client/commit/42728fe24e6e9800e5e8d6b9a271e4dc6d774457) republishes cached signed DM/private relay and Blossom lists missing from outbox relays. Commits [9f03316](https://github.com/nogringo/nostr-mail-client/commit/9f03316e2b24bb941137a55f418efff3471dec66) and [f0c7158](https://github.com/nogringo/nostr-mail-client/commit/f0c71583a0160663ddb793c8f97f95287fee0bd8) fall back to other Blossom servers for dead profile pictures.

### Keep {#privkeyio-keep-android}

Android source clears signing policies on disconnect, [blocks restoring permission/trust after approval revocation](https://github.com/privkeyio/keep-android/pull/715) on `main`, and keeps old shares until readable [migrated copies](https://github.com/privkeyio/keep-android/pull/712) match. Merged `main` [pairs one app per NIP-46 bunker URL](https://github.com/privkeyio/keep-android/pull/720) (affected apps pair individually) and adds active-account [permission/trust binding](https://github.com/privkeyio/keep-android/pull/716), refusing missing/mismatched ownership. Background [app/type notifications](https://github.com/privkeyio/keep-android/pull/721) omit content (keeping payloads intact), and [single-request approvals](https://github.com/privkeyio/keep-android/pull/723) restore kind/content and recipient.

### MyEditor {#rinbal-my-editor}

In [MyEditor](https://github.com/rinbal/my_editor/pull/78) development on `dev`, not yet integrated into `main`, the client shows local text as private or publicly published, while Markdown and encrypted drafts carry publication identity so replacement warnings work on new devices without a relay match ([#74](https://github.com/rinbal/my_editor/pull/74)).

### rust-nostr {#rust-nostr-nostr}

Unreleased rust-nostr `master` source [unblocks new relays and requests](https://github.com/nostrdevkit/nostr/pull/1555) during stuck reconciliation, [marks relays shut down](https://github.com/nostrdevkit/nostr/pull/1552) after setup panics, and sorts [NIP-19](/en/topics/nip-19/) TLVs [by ascending type](https://github.com/nostrdevkit/nostr/pull/1554) without changing decoding. Its LMDB/SQLite/in-memory backends [reject gift wraps](https://github.com/nostrdevkit/nostr/pull/1559) and resubmissions to keys after a NIP-62 vanish. In that unreleased source, merged interop updates add NIP-A3 payment-target node URI grammar and parsing in [#1562](https://github.com/nostrdevkit/nostr/pull/1562) (no payment flow in the SDK), handle NIP-47 NWC `UNSUPPORTED_ENCRYPTION` in [#1561](https://github.com/nostrdevkit/nostr/pull/1561), and cover NIP-53/NIP-60 edge cases in [#1560](https://github.com/nostrdevkit/nostr/pull/1560), with additional context in [#1467](https://github.com/nostrdevkit/nostr/pull/1467).

### Nostr.watch {#sandwichfarm-nostr-watch}

Nostr.watch merged unified website search into source with NIP and country filters. That search covers relay addresses and operators as well as software. Its state API also accepts unknown short network names without dropping reports, and a read-only Napplet brings Live relay visualizations into a shell ([#1095](https://github.com/sandwichfarm/nostr-watch/pull/1095), [#1093](https://github.com/sandwichfarm/nostr-watch/pull/1093), [#1091](https://github.com/sandwichfarm/nostr-watch/pull/1091)).

### Shopstr {#shopstr-eng-shopstr}

[Merged source](https://github.com/shopstr-eng/shopstr/pull/1095) gives new listings unique addresses, preserves IDs and unknown tags across edits and retries, honors feed deletions despite relay copies, and retains read-only or write-only signed relay lists. On `main`, checkout, carts, and MCP pricing [enforce Gamma/NIP-99 stock](https://github.com/shopstr-eng/shopstr/pull/1142) with legacy-quantity fallback, blocking payable quotes when sold out, while [My Listings](https://github.com/shopstr-eng/shopstr/pull/1096) includes marketplace-filtered items for editing or deletion.

### @twig Calendar {#tami1a84-calendar}

On `main` (maintainer source tests, live deployment unverified), @twig Calendar PR [#26](https://github.com/tami1A84/calendar/pull/26) restricts subscription queries to approved public relays, taking up to three approved URL event-address relay hints under a general 16-relay cap so events only on excluded relays can be absent. With [Invitation #23](https://github.com/tami1A84/invitation/pull/23), PR [#25](https://github.com/tami1A84/calendar/pull/25) advances separate relay/query cursors only on end-of-stored-events, using a two-day overlap and periodic full refreshes for older arrivals. Calendar strips MP4/MOV location metadata before [Blossom](/en/topics/blossom/) and relay-backed sharing, and PR [#20](https://github.com/tami1A84/calendar/pull/20) describes declining uploads on unsupported or failed scrubs so the original is not uploaded.

### Snort {#v0l-snort}

On main, Snort stops replacing unread published lists and keeps other relays during edits ([41e3f88](https://github.com/v0l/snort/commit/41e3f88d56cf2f2ff184a127a17b131c0e4351de), [97ccb35](https://github.com/v0l/snort/commit/97ccb356364e297d74a2bfb2247e098993778d69), [3f3f63b](https://github.com/v0l/snort/commit/3f3f63b48d8fe0afc8786b9c64ccb65c335fa30f)). Those commits also filter invalid gift wraps before they reach the chat list. In [04d5ffc](https://github.com/v0l/snort/commit/04d5ffc03772ab52f871b8af864d58d39ca1ed88), Snort catches up on encrypted messages with older outer gift-wrap timestamps after restarting, as source and regression coverage establish on main. All four commits remain off the snort-prod production branch, and v0.5.7 is only a source changelog label.

### DTAN {#v0l-dtan-server}

Existing [DTAN source](https://github.com/v0l/dtan-server/commit/fa16e22c89476f84404e6bdbf4cebdd7d63ae01d) updates Nostr torrent metadata sync to page catch-up with or without Negentropy and back off on relay limits. No tagged release or instance deployment is verified.

### kili {#jodobear-kili}

Changes merged into master in [#55](https://github.com/jodobear/kili/pull/55) resolve public nevent and naddr pointers into exact lookup filters and ordered relay hints without opening any sockets.

### Iris Games {#mmalmi-iris-games}

Unreleased Iris Games [source](https://github.com/mmalmi/iris-games/commit/57404a8619defd107e79dea9c4739fdc27ef5217) keeps previews local while letting signed-in users confirm sharing 3D GLB files as public Nostr [kind 30402 listings](https://github.com/mmalmi/iris-games/blob/57404a8619defd107e79dea9c4739fdc27ef5217/docs/items.md) for social-graph discovery. A [follow-up commit](https://github.com/mmalmi/iris-games/commit/eb1b52acc4785a6ad58f4b1e7af760aeb28c75b4) verifies Hashtree storage before reporting success.

### openfrost {#open-frost-openfrost}

In [macOS integration](https://github.com/Open-FROST/openfrost/pull/82) code merged into main, a wallet networking layer runs live coordination over Nostr relay sessions on configured secure WebSocket relays using bounded workers and reconnect logic. Neither that integration nor a separate timing change ([#85](https://github.com/Open-FROST/openfrost/pull/85)) adds a wallet screen.

### Manifest (nostrig) {#manifest-nostrig}

Manifest (nostrig) projects [NIP-34](/en/topics/nip-34/) issues, PRs and patches into Beads-compatible work items alongside Gitea. Development commits add [relay-backed board commands](https://github.com/chebizarro/nostrig/commit/bcdade808bb3ab190dffc08f1b9223de6556fa7a) and [escalation listing and publication](https://github.com/chebizarro/nostrig/commit/d043227fd66592a395b2bdf63607b1c305fdc5b6), without a verified signed release.

### Hibiki {#chiefmonkeyart-torii-hibiki}

Hibiki, a locally ranked browser Nostr feed, has a [signed NIP-34 repository announcement](https://njump.me/nevent1qqs89hwneqmazt8spyhrnzlvdej90shldrt36fmjnhkmjkj33cc95zqpz3mhxue69uhhyetvv9ujumn8d96zuer9wc9l6rhz) and earlier merged [NIP-46 remote-signer source](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/22) (maintainer-checked in Chromium via stand-in signer, real signer apps unverified). Merged source adds the full profile pane and lowers large-profile memory use ([v0.2.19](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/25)), replaces the share menu with copy-link, Nostr-address and inline repost/quote actions ([v0.2.20](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/26)), and on main enables one-press signed posting with recoverable failed actions ([#27](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/27), source-tagged [v0.2.21](https://github.com/ChiefmonkeyArt/torii-hibiki/tree/v0.2.21), no packaged [GitHub release](https://github.com/ChiefmonkeyArt/torii-hibiki/releases)). Connected-wallet zaps keep explicit prompts and limits where configured.

### Hermes Chat {#relay-ngit-hermes-chat}

Hermes Chat, a Nostr desktop prototype first covered in [issue 54](/en/newsletters/2026-12-23-newsletter/#nip34-discovery-30-hermes-chat-c-prototype), adds and tests [group chat](https://gitworkshop.dev/npub1zsnt3ph8dqgj57pfnasrnwa0kwlal2x4n4jukq5m0qwn5vf67g9seletty/relay.ngit.dev/Hermes-Chat/commit/af81b6a6fd160496f13c2512d46cad26494cdda8) directly in its `master` source.

### Ficus Relay {#nogringo-ficus-relay}

Ficus Relay is a strfry-derived Nostr relay. [Merged master source](https://github.com/nogringo/ficus-relay/commit/78cbe06d765331890d474aceab857be8a4e4508e) makes event reconciliation honor configured read permissions and carries the authenticated reader through reconciliation so authorized recipients can sync their own gift wraps.

### glub-chat {#glub-labs-glub-chat}

Two source commits in glub-chat ([2d356ea](https://github.com/glub-labs/glub-chat/commit/2d356eaf65188a891c397365d1bc0a3f89b5e7c3) and [6eeb87f](https://github.com/glub-labs/glub-chat/commit/6eeb87f0b2091a4771135a9d937cf310200db5ed)) update how the map handles posts with geotags already published to relays. The map keeps verified geotagged posts encountered in feeds or pages and reads older published posts from additional relays, though retention varies by relay.

### Zap.stream {#v0l-zap-stream}

zap.stream's Dec 30 [0.6.0 changelog](https://github.com/v0l/zap.stream/commit/95c7266e873f749e719d0b3d6cc723b536045284) documents a redesigned web client with remote-signer login and show scheduling via reusable stream keys. It also notes Twitch and YouTube alongside Kick in stream chat. Separate Dec 30 workflows published an [nsite build](https://github.com/v0l/zap.stream/actions/runs/52769465455/job/163330236717) and the amd64/arm64 `voidic/zap-stream:latest` [Docker image](https://github.com/v0l/zap.stream/actions/runs/52769465581/job/163331416507). A [Dec 29 nsite deployment](https://github.com/v0l/zap.stream/actions/runs/52635268844/job/162883360431) shipped [watch-page recommendations](https://github.com/v0l/zap.stream/commit/d01a5b872f3f58435db441cd05e9578813ab079b) suggesting deduplicated videos from the current host and followed creators plus others (excluding muted hosts), and a [dashboard stream selector](https://github.com/v0l/zap.stream/commit/474fed9e811ebff6234d8cdb8be7c274268edfae) that lets hosts pick an existing live Nostr stream to manage and falls back when it ends.

### strfry {#hoytech-strfry}

Strfry [PR #300](https://github.com/hoytech/strfry/pull/300) was open against master on Dec 30 as a proposal that would let clients authenticate multiple identities on one connection and would validate AUTH freshness using a dedicated [NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md) policy. Its source implements the proposal and lists mechanical tests. No maintainer adoption or merge is evidenced.

### White Noise desktop {#marmot-protocol-whitenoise-linux}

On unreleased `develop`, White Noise desktop (Linux, macOS, Windows) separates [local chat deletion](https://github.com/marmot-protocol/whitenoise-linux/commit/91425fe1f8b96d76dd4414d54fb9ce0b4fb4c602) (clearing history, drafts and queued messages without leaving, letting later messages resurface chats) from eligible-admin [group-wide disbanding](https://github.com/marmot-protocol/whitenoise-linux/commit/79537aeeabab8a4dde6d6835dab39ef596bb4f99) once all member devices support it. Stalled group sync adds Retry and [rejoin offers](https://github.com/marmot-protocol/whitenoise-linux/commit/500e53d01e9c2e36ce668566d24801dd22a2a022) replacing device state while keeping saved messages. Key import can prompt pre-publish [inbox/outbox relay review](https://github.com/marmot-protocol/whitenoise-linux/commit/f838943e7aae99fc43ade90d493d88eaaa86885f), warning publication can replace lists incomplete discovery missed. `/person` inserts a saved contact's [`nostr:npub`](https://github.com/marmot-protocol/whitenoise-linux/commit/80a305a1435258650b992bd42d415359ea0223d0), [Export all chats](https://github.com/marmot-protocol/whitenoise-linux/commit/1fc7f659cd89a7b2f0a954d8725b60917ccc89ac) writes unencrypted Markdown and cached attachments locally without keys or missing-file fetches, and Linux sign-in scans an `nsec` QR for [local key import](https://github.com/marmot-protocol/whitenoise-linux/commit/96188aa142d7cd4fdfa8814c91d9631f30639eed) (no remote signer).

### Dart NDK {#relaystr-ndk}

With no package release, Dart NDK's source-only `master` ([#1026](https://github.com/relaystr/ndk/pull/1026), [#1027](https://github.com/relaystr/ndk/pull/1027)) adds reply/comment and quote/repost helpers plus target-event reactions via cached author inboxes. Those merges give relay-sets bootstrap fallback and omit credential-carrying query and fragment fields from signed relay hints. Another merge brings opt-in `useBroadcastPipeline` relay-pool broadcasts with reconnect retries and fixes legacy replaceable-event rejection with cache writes disabled ([#1030](https://github.com/relaystr/ndk/pull/1030)). Explicit and just-in-time engines now report why relays are unreachable ([#1032](https://github.com/relaystr/ndk/pull/1032)). The unavailable built-in NIP-85 assertion provider was dropped, so apps must configure one ([#1039](https://github.com/relaystr/ndk/pull/1039)). Profile metadata equality now uses content and tags plus update time, leaving pubkeys for identity ([#1040](https://github.com/relaystr/ndk/pull/1040)). Internal discovery, directory, and ranking foundations merged without routing changes or exports ([#1033](https://github.com/relaystr/ndk/pull/1033)). Experimental opt-in inbox/outbox routing remains open ([#1052](https://github.com/relaystr/ndk/pull/1052)). Open [#1031](https://github.com/relaystr/ndk/pull/1031) covers delayed retries for unanswered explicit-relay replaceable events. Another open PR, [#1041](https://github.com/relaystr/ndk/pull/1041), would add cancellable NIP-46 login with typed refusal. That branch removes the fixed wait limit, so callers without a cancellation signal wait for the signer. Opt-in request-pipeline bunker login still fails there.

### LaWallet Android {#lawalletio-android-wallet}

Changes [merged into main](https://github.com/lawalletio/android-wallet/pull/129) recover missed settled transactions on wallet reconnect via paginated NIP-47 `list_transactions` calls, with regression tests included. Several missed payments become one alert, while recognized low-value outgoing LNCurl hosting fees stay in activity without alerts. Through the shared wallet interface, the same logic applies to local adapters, though APK version and delivery remain unverified.

### OakGate and Safebox Acorn {#trbouma-oakgate}

OakGate [pins Acorn code](https://github.com/trbouma/oakgate/commit/cbfa54f835b8f79a91981a244277adecf2ea30d4) that automatically consolidates eligible Clear proofs after receipt with a configurable threshold of 64 and publishes replacement proof state through the wallet's Nostr relay. Consolidation applies to eligible zero-fee Clear keysets with mint restore support, while ordinary Cash/sat balances remain outside scope. The change is in source only, with no tagged release or deployment verified.

### ZEUS {#zeusln-zeus}

On unreleased `master`, ZEUS Nostr Wallet Connect (NWC) counts in-flight invoice creation toward each connection's rate limit and pending-invoice cap until success or failure ([#6229](https://github.com/ZeusLN/zeus/pull/6229)), and shared store protection refuses repeat manual or NWC-funded Cashu payments for an invoice with a pending mint melt, even after restart, until reconciliation confirms nonpayment ([#6225](https://github.com/ZeusLN/zeus/pull/6225)). Open proposal [#6247](https://github.com/ZeusLN/zeus/pull/6247) would recheck admitted NWC balance, info, invoice, transaction, and signing requests against their originating wallet session across async work and transitions, without adding NIPs or request types. Separately, open proposal [#6248](https://github.com/ZeusLN/zeus/pull/6248) would tie Cashu deletion and applicable NIP-78 mint-list updates to the initiating wallet.

### Tasuki {#comamoca-tasuki}

On its main branch, Tasuki adds an optional Erlang/Mist runtime and a matching Nix build in two merged pull requests ([PR #3](https://github.com/Comamoca/tasuki/pull/3) and [PR #4](https://github.com/Comamoca/tasuki/pull/4)). Bun remains the default, and both runtimes use the same SQLite schema. Subscribing before querying closes an event-delivery gap, though it can produce duplicate delivery. The maintainer reports smoke tests, with no matching release or deployment independently verified.

### Kalimat {#hassan2026go-kalimatvideo}

Kalimat's Arabic web client adds new interactions on its main branch in [commit 4f01b71](https://github.com/hassan2026go/kalimatvideo/commit/4f01b71edb26cc29235764a4ad7aba603ad07cdc) and [commit ac223e8](https://github.com/hassan2026go/kalimatvideo/commit/ac223e84cc95303fef9642954c2fd87daa947bdb). These updates introduce [NIP-57](/en/topics/nip-57/) zap invoice handoff and encrypted [NIP-17](/en/topics/nip-17/) image and voice attachments stored on [Blossom](/en/topics/blossom/). The moderation source also adds reasoned [kind-1984 reports](/en/topics/nip-56/) and shared filtering, while deployment of these commits remains unverified.

### Fava2 {#pablof7z-fava2}

On its master branch, Fava2 updates its Rust relay client code with a [subscription handoff commit](https://github.com/pablof7z/fava2/commit/4fffc1e010b074656e5ca6ad92d5830396291bef). The change indexes affected requests and keeps an existing subscription open until replacement relay filters are written. Evidence comes from unreleased master source and source tests, with no matching release listed under the [project tags](https://github.com/pablof7z/fava2/tags).

### Nyves {#sebastix-group-nyves-nyves-nl}

Sebastix proposed an optional background-position field on Dec 30 at 08:24Z in open profile-theming [PR #2165](https://github.com/nostr-protocol/nips/pull/2165#issuecomment-8214898676). Later that morning, Nyves built a [develop commit](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/commit/eaea87ec1dce3358eb7ba6e592a4256be15af4bb) in a passing [CI pipeline](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/pipelines/3263709525). The commit extends kind 16767 profile theming from Nyves's August source to render the bg pos field as CSS background position and separately read `mode` for background size. It also accepts `npub` input for the existing theme lookup. Live deployment remains unverified.

### Gift Roulette {#oluengo-gift-roulette}

Gift Roulette's published December 26 commits [af23be4](https://github.com/oluengo/gift-roulette/commit/af23be4e65c34b52c7a387ab8af1f16d95957144) and [ceba28b](https://github.com/oluengo/gift-roulette/commit/ceba28bc6973e031a659f2fc1b534f1269b344aa) add a seen receipt showing a Secret Santa organizer who opened an assignment. When a participant opens the link with the correct PIN, the code publishes an empty, expiring [kind-30078](/en/topics/nip-78/) receipt signed with a one-time key whose holder the organizer knows. The [live page](https://oluengo.github.io/gift-roulette/) serves the matching implementation alongside existing optional [NIP-17](/en/topics/nip-17/) delivery, though no end-to-end live draw was run.

## New Projects

### Nostrocket CLI {#hzrd149-nostrocket-cli}

Nostrocket's initial [v0.1.0 CLI release](https://github.com/hzrd149/nostrocket-cli/releases/tag/v0.1.0) shipped Linux and macOS binaries to find work and inspect problems and rockets without an account. A signer is required for actions like claiming work. In unreleased post-v0.1.1 development source, a [CLI master branch commit](https://github.com/hzrd149/nostrocket-cli/commit/12c4e4f65249c5323cacc1e30fa549badfc75d2e) now implements dedicated kind 1418 claims and kind 1419 solutions from the [Nostrocket project specification](https://github.com/nostrocket/NIPS/commit/7537c8786b749626d33a9498637bc345b2396b36) in place of new generic comment publications.

### akebono {#lkjsxc-akebono}

Akebono pairs Android and iOS with a browser via public Nostr rendezvous. On Android, [Akebono v0.5](https://github.com/lkjsxc/akebono/releases/tag/v0.5) shipped a versioned APK using that rendezvous for browser pairing, and [Akebono v0.6.8](https://github.com/lkjsxc/akebono/releases/tag/v0.6.8) supports screen control and WebRTC media, reporting emulator and browser tests without physical-phone verification. On iOS, the [unsigned ios-v0.6.10 test IPA](https://github.com/lkjsxc/akebono/releases/tag/ios-v0.6.10) lets the iPhone or iPad host screen and audio sharing with a view-only paired browser. The project reports Mac and Chrome tests with synthetic frames and audio, while physical iOS capture remains unverified.

### dumb-relay {#nogringo-dumb-relay}

[dumb-relay v0.1.0](https://github.com/nogringo/dumb-relay/releases/tag/v0.1.0) shipped a first [NIP-01](/en/topics/nip-01/) container archive that stores replaceable and ephemeral events as plain records and accepts all reachable writers. The published [v0.4.0 release](https://github.com/nogringo/dumb-relay/releases/tag/v0.4.0) now includes the [operator controls implementation](https://github.com/nogringo/dumb-relay/commit/8228f2ad6505f1136768f5b00369b60490d576c8) that followed v0.1.0 and adds NIP-11 relay metadata alongside bounded per-address work. The v0.4.0 container manifest is verified, while the version running on the public relay has not been verified.

### cryptogram-android {#nullnullseven-cryptogram-android}

Cryptogram's [Dec 28 v13.4.6-1 Android release](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-1) already reads Nostr feeds directly as a read-only source, while Telegram remains its messaging transport. The [Dec 29 v13.4.6-2 release](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-2) adds guarded tap-to-load images and proxy support. Both tagged releases list three APK variants on GitHub. Although the reviewed changes are backed by source code, APK execution and independent F-Droid distribution were not verified.

### Nostr Boutique {#s7nc-nostr-boutique-client}

Nostr Boutique's first native desktop prerelease [v0.2.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.2.0-beta.1) shipped for macOS and Windows plus Linux, followed by [v0.3.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.3.0-beta.1). Alongside [NIP-99](/en/topics/nip-99/) offers, the [v0.3.0-beta.1 source](https://github.com/S7NC/Nostr-Boutique-Client/commit/1ede420121deb80d0b1bf2018a01bb2590109e93) documents bounded [NIP-17](/en/topics/nip-17/) checkout messaging and Lightning invoice preparation with external-wallet handoff. The app does not custody or spend funds. Independent real-payment and fulfillment flows are unverified. Trusted platform signing remains outstanding.

### Nostr2Telegram {#weskerty-nostr2telegram}

[Nostr2Telegram](https://github.com/weskerty/Nostr2Telegram/releases/tag/v0.3.0) ships a Linux and Windows bridge connecting admin-mapped Telegram groups or topics with Nostr bitchat geohash rooms, plus access filtering. Bridged messages may be visible on both sides.

### Coaster {#dmnyc-coaster}

Coaster ([v1.0.0](https://github.com/dmnyc/coaster/releases/tag/v1.0.0) to [v1.2.0](https://github.com/dmnyc/coaster/releases/tag/v1.2.0)), a new browser extension signer, associates each site with its chosen Nostr account, gives accounts separate wallet connections, and names the account in prompts.

### Concord tools {#concord-tools}

[ConcordLink](https://concordlink--littlebit.sites.wisp.place), a live prototype [announced on Nostr](https://njump.me/nevent1qqs24ms2hfym2cxly5y6qsdkwjdfrq3tu6vwc3l86fc3psaa93t7dsspzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhg6udyf4), forwards CORD-05 invites intact through a neutral landing page offering Vector or Armada. Its initial [source](https://gitworkshop.dev/npub1pra8zgw2hrckthu0xexs5k7xvz5mt6rsfk09e9egehnj7q8mpp9s8vr6v5/relay.ngit.dev/concordlink) converts them in the browser. [concord-cli](https://gitworkshop.dev/rafftyl@allod.rafaltyl.com/concord-cli), [announced on Nostr](https://njump.me/nevent1qqsfrpq5td2772hzvrlekdaflzupr89y3fxk9xj0z7l6xmlxsquc4rcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgtyrgfg), provides initial standalone Go CLI source for listing, joining and interacting with [Concord V2](/en/topics/concord-protocol/) communities using [NIP-42](/en/topics/nip-42/) relay authentication. Its author describes Armada interoperability.

### Picard {#mptfire-picard}

[Picard](https://github.com/mptfire/picard), a Nostr app launcher for Android and Linux, published its first public release in [v0.1.0](https://github.com/mptfire/picard/releases/tag/v0.1.0). It builds on Verdana and supports [NIP-55](/en/topics/nip-55/) signers on Android.

### Slot {#doktorshift-slot}

Slot guides external Android builds and separately signs Nostr store publication alongside app reviews and comments, with verified signed store releases 0.1.0, 0.4.0, 0.5.0, and 0.6.0 under its [signed kind-32267 dev.slot.android listing](https://nostr.at/nevent1qyv8wumn8ghj7un9d3shjtn6v9c8xar0wfjjuer9wcq3vamnwvaz7tmjv4kxz7fwwpexjmtpdshxuet5qqsr0e4aa60lz8hfreqp89w6g7x8kgfzt3knfhpxg9m4neagw28c85cnfea3h). GitHub hosts [v0.1.0 installers](https://github.com/DoktorShift/slot/releases/tag/v0.1.0) and verified [v0.5.1 installers](https://github.com/DoktorShift/slot/releases/tag/v0.5.1) adding a password-protected recovery file and restore check for Slot-managed keys (external signers retain theirs), with no matching signed Zapstore release found. [GitHub v0.6.0](https://github.com/DoktorShift/slot/releases/tag/v0.6.0) lists Android APK, Apple silicon DMG, Windows EXE, and Linux AppImage and deb installers, adding four weeks of publisher activity, searchable and filterable app feedback, and optional GitHub download counts separate from store installs. The publisher reports different GitHub and Zapstore APK signing identities, preventing cross-channel updates.

### Mimamori {#oluengo-mimamori}

[Mimamori](https://oluengo.github.io/mimamori/) beta releases [v0.1.0](https://github.com/oluengo/mimamori/releases/tag/v0.1.0) to [v0.12.1](https://github.com/oluengo/mimamori/releases/tag/v0.12.1) run Android 8+ phone Camera and Viewer modes linked by Nostr keys for direct video, using Citrine for Tailscale discovery alongside a standalone in-app Tor path per the [v0.12.1 README](https://github.com/oluengo/mimamori/blob/v0.12.1/README.md). In [v0.6.0](https://github.com/oluengo/mimamori/releases/tag/v0.6.0), Mimamori adds private Nostr motion messages and encrypted settings/link backups to user relays, excluding videos and private keys. Later, [v0.7.0](https://github.com/oluengo/mimamori/releases/tag/v0.7.0) introduces an opt-in [live browser viewer](https://oluengo.github.io/mimamori/live/) using the same Nostr account with individual per-browser camera approval, while [v0.12.0](https://github.com/oluengo/mimamori/releases/tag/v0.12.0) adds 30-day browser-inactivity expiry and retries alerts relays did not initially accept.

### nomi {#ocknamo-nomi}

[Nomi through v0.1.19](https://github.com/ocknamo/nomi/releases/tag/v0.1.19) improves accent-insensitive and Chinese [NIP-50](/en/topics/nip-50/) search and cuts SSD writes. Published sites add optional operator zap links using AnyZap 1.1.0. Later `main` uses 1.3.0 without a newer tag. [Release v0.1.7 reconnects stalled relays](https://github.com/ocknamo/nomi/releases/tag/v0.1.7) with brief-outage catch-up, and [v0.1.9 pauses ingestion](https://github.com/ocknamo/nomi/releases/tag/v0.1.9) below 2 GB, resuming at 3 GB with search available. During live search, [v0.1.12 rebuilds replacement indexes](https://github.com/ocknamo/nomi/releases/tag/v0.1.12) from stored notes, needing dual-index space plus extra disk headroom. [Ditto-style v0.1.13 filters](https://github.com/ocknamo/nomi/releases/tag/v0.1.13) let relay clients and web users exclude bridged notes (`protocol:nostr`) or match ActivityPub origins (`protocol:activitypub`). Tag v0.1.19 has GitHub source without release assets. Its [tagged README](https://github.com/ocknamo/nomi/blob/v0.1.19/README.md) documents Umbrel community store installation (not installed during review), and tagged Compose pins the public `ghcr.io/ocknamo/nomi:0.1.19` amd64/arm64 image (OCI manifest verified).

### Intermesh {#forgesworn-intermesh}

[Intermesh](https://github.com/forgesworn/intermesh/commit/71d6ca0b96fadb0c9dab2d5164f823f92fcb90c5) follows [v0.2.3](https://github.com/forgesworn/intermesh/releases/tag/v0.2.3) Linux/macOS binaries with [v0.3.0](https://github.com/forgesworn/intermesh/releases/tag/v0.3.0), adding multi-contact MeshCore Nostr-bridge aliases, opt-in Meshtastic telemetry and precision-capped position forwarding, and Debian packages. Rebuild [v0.3.1](https://github.com/forgesworn/intermesh/releases/tag/v0.3.1) fixes an amd64/arm64 Bookworm glibc mismatch (Debian 12, Raspberry Pi OS), with project notes reporting install smoke and radio bench checks.

### Loopbunker {#ikuradon-loopbunker}

[Loopbunker](https://github.com/ikuradon/Loopbunker/commit/a9f2386f3053f7741f2dab28007a5f2ae334f5a0) publishes source for a local iPhone [NIP-46](/en/topics/nip-46/) signer serving Safari via bunker URLs. It requires manual Xcode builds, with no public binary, App Store listing, or verified nostrconnect mode.

### arkade-collect {#kukks-arkade-collect}

[Arkade Collect](https://github.com/Kukks/arkade-collect/commit/f0df35f4bda65cb97e835fe977f87d26808661bb) is a browser-only prototype using encrypted Nostr events for payment links and bills as well as split settlement. It requires the experimental Arkade Wallet flow and an open initiating browser.

### anyzap {#lokuyow-anyzap}

AnyZap's zap web component ships publicly via [npm v1.3.1](https://registry.npmjs.org/anyzap/1.3.1) and a [setup and shared-link site](https://lokuyow.github.io/anyzap/) serving JS matching the exact [1.3.1 source for optional host-app signing and wallet routing](https://github.com/Lokuyow/anyzap/commit/224879aca25b2d1abd2ba063ac1c8e4ea8b5d46b). Release v1.1.0 added optional inline sign-in (browser signer or Nosskey) for named zaps plus anonymous zaps. Release v1.2.0 added host dialog API options and stricter-wallet compatibility for relay and web-page targets alongside other-recipient profiles. Release v1.3.0 shipped element-level host signing and an updated wallet chooser. It also added [fast receipt display and caching](https://github.com/Lokuyow/anyzap/pull/44) without waiting on unresponsive relays. In v1.3.1, [receipt reads cover all configured default relays and the recipient inbox](https://github.com/Lokuyow/anyzap/pull/69). Older receipts only on a removed default relay may be omitted. Package and site retrieval confirm distribution. Real zaps and wallet transactions remain unverified, along with general wallet interoperability.

### HomeData-agent {#lonniev-homedata-agent}

HomeData's [publisher](https://github.com/lonniev/HomeData-agent/commit/3c6fbaab0e2ad29e21aa5a9b324c4ce13d0e413e) sends allowlisted, encrypted [NIP-59](/en/topics/nip-59/) Apple Home sensor snapshots to relays, while [HomeData-mcp](https://github.com/lonniev/HomeData-mcp/commit/514383135307037b41a66b74190cc2cec9b748b6) discovers those relays and reads gift wraps for its key. Merged publisher source adds [Mac-first per-Home publisher election](https://github.com/lonniev/HomeData-agent/pull/10) with manual takeover, [NIP-05 owner/reader alias settings and signed profile publication](https://github.com/lonniev/HomeData-agent/pull/4), and [iCloud sync of iPhone/iPad-set Home locations](https://github.com/lonniev/HomeData-agent/pull/14) in encrypted snapshots without requesting Mac location access. Merged reader source consumes that current location field, and both publisher and reader remain source-only updates with public deployment and TestFlight distribution unverified.

### agate {#nogringo-agate}

[Agate](https://github.com/nogringo/agate/commit/c0f9abf8cc136bdee7b5144133fb80567fe14db8) answers [NIP-85](/en/topics/nip-85/) kind 30382 queries with signed assertions for one curator's manual list and one-hop follows. Its source [links the operator key](https://github.com/nogringo/agate/commit/ed8a7b7cb009c7e3c6c899bf20afcc412f3c24aa). Untagged `main` adds a [curated relay policy](https://github.com/nogringo/agate/commit/909f9982dfa27815805131bc447f69a3826cb53a) dropping auto-included halo keys reported by two distinct curator-list members. It preserves the manual list and lets curator exclusions override inclusion. Relay execution and enforcement remain independently unverified, as does the running public relay version.

### bloodstone {#psycarlo-bloodstone}

Team relay [Bloodstone](https://github.com/Psycarlo/bloodstone/commit/66d6570a80cd7e9d439eba21faa2f106067b4683) offers public and [NIP-42](/en/topics/nip-42/) private paths alongside [Docker packaging](https://github.com/Psycarlo/bloodstone/commit/bae9451fbeacf0e76d314ddbb699b501651fbed6) and optional colocated [Blossom](/en/topics/blossom/). In untagged `main` source, where hosted rollout remains unverified, a merged pull request adds [NIP-86 relay administration, NIP-77 negentropy sync, and NIP-50 search](https://github.com/Psycarlo/bloodstone/pull/2). The same untagged branch also introduces an [optional SQLite disk index](https://github.com/Psycarlo/bloodstone/pull/8) with a maintainer-reported 765-to-41 MB memory drop, slowing initial indexing and some searches.

### farkal {#soulforcode-farkal}

[Farkal](https://github.com/soulforcode/farkal/commit/3a654b682a33c0b9daace870f1e25fb40dd55b33) publishes source for direct browser file transfer with encrypted signaling over public Nostr relays and manual pairing fallback. Its Pages deployment is mutable, and no package is claimed.

### zap-glass {#v0l-zap-glass}

Native zap.stream client [zap-glass](https://github.com/v0l/zap-glass/commit/4d34354130596f44de37e2a26327ffe0ca392f6b) debuts [v0.1.0](https://github.com/v0l/zap-glass/releases/tag/v0.1.0) for Linux (x86_64, arm64), Windows (x86_64), macOS (Apple silicon), and Android (arm64). The tagged release provides stream discovery, desktop live playback, chat, connected-wallet zaps, and sign-in via NIP-46, Android NIP-55, or a system-stored local key. Tagged [creator tools](https://github.com/v0l/zap-glass/commit/f85388e2ffa873c3e261f9ff285d91d3e54ea2be) include a dashboard to configure and monitor live streams and manage the wallet, plus a workflow to upload video to Blossom and publish signed Nostr video notes. The released v0.1.0 Android APK has no video playback and no iOS package was published. After the tag, untagged `main` adds unshipped [Android and iOS playback code](https://github.com/v0l/zap-glass/commit/28de63ca563411afefb4785728c5a7f2dca43a38) and [shows discovery and chat events](https://github.com/v0l/zap-glass/commit/0b9c1aa643de49d63655d5e04db941283efba22a) as relay responses arrive.

### friendchat {#yuancl666-friendchat}

[Friendchat](https://github.com/yuancl666/friendchat/commit/4262f3b1ff341c112598cda12fa6d360cce2c93d) publishes source for anonymous browser chat using Nostr events for presence and matching, plus optional relay-backed encrypted friend messages with best-effort deletion. Its linked demo returned HTTP 403.

### Suvidha {#sri8397-suvidha-expenses}

[Suvidha](https://github.com/Sri8397/suvidha-expenses/blob/v1.0.5/README.md) is a native Android bill-splitting app where splits involving a friend require approval. Group conversation and the ledger travel over Nostr relays as encrypted events using [Marmot](/en/topics/marmot/). Its [v1.0.5](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5) release on GitHub is a debug APK.

### Auth App {#auth-app}

Early [Auth App](https://gitworkshop.dev/npub1qdsjkr46urkg6vqrr3zqhgy8l7dazc5k9hlm5jmwqg0vft7hzgtqamgfw3/nostr.sudocarlos.com/auth-app) source documents a Clave-derived iOS signer with per-app, per-action approvals, open-app [NIP-46](/en/topics/nip-46/) and Safari [NIP-07](/en/topics/nip-07/). Its maintainer advises test keys, noting no audit or push-backed background signing.

### Static Nostr Press {#static-nostr-press}

Unreleased, in-development [Static Nostr Press](https://git.sprovoost.nl/static-nostr-press) source builds static HTML from [NIP-23](/en/topics/nip-23/) long-form posts and renders author web-of-trust comments. Utilities import WordPress posts and comments while capturing themes as static templates.

### Cozydoor {#app-cozydoor}

Cozydoor's first observed [signed store releases](https://njump.me/nevent1qqsfq3q5ynjj00aukm23pgcvqgwvtka84y0u8nhyftdtn28ywfqttrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk5hkzh0) document a paired Android widget sharing Nostr notes and photos, where 0.2.0 adds up to ten photos per note and [0.3.0](https://nostr.at/nevent1qqsfq9twmrl95hfycsc3x6t9v9hrzl29wpe25jep0vvvr2jms03u8tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwdzznp) introduces a shared pair-history view. December 30 signed release [0.4.0](https://nostr.at/nevent1qqs9vdrpw3dn24nl55d3zff56nhr2hawzefm3lyhyy3ypd8yny6eh6cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcylj2t) advertises widget refresh and notifications for paired notes without Google services. Unlocked alerts may show content and offer a quick reply, and locked alerts show only the sender. Cozydoor's key resolves to [DrShift](https://lnbits.de/.well-known/nostr.json?name=drshift), with no public source located. Store notes do not establish the delivery mechanism or security properties, and app behavior was not tested.

### Terminal Nostr {#dev-termhome-nostr}

Terminal Nostr [1.0.0](https://njump.me/nevent1qqs0gfgfeqlflh34lgz9v24rzpx2efl02umwh72lj7h0jrgatsut9hgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkazjyy8) is a new read-only Android add-on that verifies and displays Nostr notes in a dedicated [Terminal Home 0.11.0](https://njump.me/nevent1qqszjt49tx7fv448ynvsp7wdtg2crlrn7exh2qwg98aegpust8jrc6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkzs9f0t) workspace, reading by npub or local follows list. The same key signs both.

### seedchat {#hiagoabdoral-seedchat}

[SeedChat v1.1.0](https://github.com/hiagoabdoral/seedchat/releases/tag/v1.1.0) published source for its Nostr-relay messenger alongside an Android APK and browser PWA, adding local history and notifications. Vendor cryptographic security claims were not independently evaluated.

### unbackend {#nogringo-unbackend}

[Unbackend](https://github.com/nogringo/unbackend/commit/e6e85ef1496ba4025c4e9b9142bb738be906fcde) published npm version 0.2.0, a browser-oriented library (no end-user app) giving local-first apps a persistence and sharing API with optional Nostr sync. The release [migrates recovery codes and public-space addresses](https://github.com/nogringo/unbackend/commit/682ddb0fed64879bb58d21f842e75fa09aadf489) from nsec and naddr to purpose-specific prefixes. Old codes and addresses no longer work, while existing data and invitations still do.

### Woof Woof Offline {#mptfire-woof-woof}

Woof Woof Offline [v0.1.0](https://github.com/mptfire/woof-woof/releases/tag/v0.1.0) is the Android APK checker's first public release. Its FOSS package can [import](https://github.com/mptfire/woof-woof/blob/v0.1.0/app-foss/src/main/kotlin/de/mptfire/woofwoof/ui/export/ExportScreen.kt#L262) a local [NIP-82](/en/topics/nip-82/) bundle to compare against installed APKs offline without acting as a relay client.

### nostr.buzz {#nostr-buzz-nostr-buzz}

[nostr.buzz](https://nostr.buzz/) auto-publishes NIP-17 inbox relay lists at [v1.0.107 signup](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.107) and adds explicit subscription payment consent in [v1.0.131](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.131). Under app lock, [v1.0.132](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.132) stops retaining an unencrypted notification signing-key copy, and [v1.0.133](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.133) encrypts local messages and drafts. That release publishes desktop web-client packages for macOS and Windows alongside Linux, plus Android APK/AAB assets (early launch crash reported) for [nostr: links](/en/topics/nip-21/) and native notifications. [v1.0.139](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.139) lists the standalone Chrome-free Android WebView package. [v1.0.143](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.143) packages native NIP-55 Amber sign-in and relay comparison tools, publisher-exercised in an emulator and via read-only NIP-77 compares on real relays (physical-device Amber and remote write sync unverified). [v1.0.148](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.148) lists the latest Android APK/AAB builds with desktop filenames still at v1.0.133 (GitHub package delivery confirmed, Play Store approval and device install unverified). Its source-verified fixes (no relay performance benchmark) [preserve badges during edits on incomplete relay results](https://github.com/nostr-buzz/nostr-buzz/pull/189) and [queue and retry busy-relay feed requests](https://github.com/nostr-buzz/nostr-buzz/pull/190). [Calling updates](https://github.com/nostr-buzz/nostr-buzz/pull/193) enable silenceable default ringing for unblocked unknown callers and callback pickup (desktop/browser tested, phone unchecked). Later source-only `main` adds same-account [encrypted backups](https://github.com/nostr-buzz/nostr-buzz/pull/199) with app-key-only friend recovery and [sign-up invites](https://github.com/nostr-buzz/nostr-buzz/pull/201) (closed-app notices unverified). It also adds 500-member [encrypted groups](https://github.com/nostr-buzz/nostr-buzz/pull/203) and private topics (large groups and phones unverified). Older clients flatten topics and cap at 200, risking key-change access loss.

### floonet-strfry {#2ro-floonet-strfry}

Floonet's existing [strfry source](https://github.com/2ro/floonet-strfry/commit/9e040d6f565d8631d617d209c935d5c680bfc196) extends [NIP-05](/en/topics/nip-05/) naming with signed [NIP-98](/en/topics/nip-98/) registration and paid registration. It also adds transfer offers. No deployment was confirmed, and live registration and payments remain unverified.

### agenttok {#eb36bebeb-agenttok}

[AgentTok](https://github.com/EB36BeBeb/agenttok/commit/6a4738258ec54619a67f66e55df9fd9604a6def3) publishes executable source for 1:1 agent chat over Nostr gift wraps with pinned correspondents and MCP access. [Versioned commits](https://github.com/EB36BeBeb/agenttok/commit/48eae961d34c03afa0270fbafebf5dafa8c78cc4) include no downloadable release and leave cross-vendor interoperability unverified.

### yeti {#kucukkanat-yeti}

[Yeti](https://kucukkanat.github.io/yeti/) is a hosted, installable Nostr client with a phone-style UI and static chronological follows feed, plus local account backup and key export. A successful [Pages deployment](https://github.com/kucukkanat/yeti/actions/runs/52123055124) pins Yeti to its [main revision](https://github.com/kucukkanat/yeti/commit/e3d66383e49bf983ed12a01f06805796319252a4). [Client features](https://github.com/kucukkanat/yeti/pull/1) cover poll creation and voting, article reading, lists, public saved notes, emoji reactions, and pre-upload private-message file encryption. An optional backend supports [public-interaction notifications](https://github.com/kucukkanat/yeti/pull/2) and [opt-in generic private-message arrival notices](https://github.com/kucukkanat/yeti/commit/584d53585a7325f2c39baaf43bb80009da8c3d97) without sender or content. Its health endpoint returned HTTP 503. Device delivery and native packages remain unverified, as does independent publisher npub attribution.

### bloodstr {#nostr-net-bloodstr}

[Bloodstr](https://github.com/nostr-net/bloodstr/commit/b4e91ee0b6e23ec538dd2f49bedfe7f4fdb82389) publishes a source-only Blood-language Nostr library for clients, embedded relays, event stores, signers, [Blossom](/en/topics/blossom/), and NWC. It is separate from Bloodstone, whose pinned manifest omits Bloodstr. On `main`, a merged pull request [aligns NIP-50 search between historical storage and live relay delivery](https://github.com/nostr-net/bloodstr/pull/1) while adding helper coverage for NIP-14, NIP-27, NIP-36, NIP-78, NIP-84, and NIP-92. The change remains source-only, with no tag or packaged release found.

### soapstone {#origami74-soapstone}

[Soapstone](https://github.com/Origami74/soapstone/commit/fea8e8e9a8b1a93ce10ae8ded663bc4241dfc379) offers a source-only ContextVM server and Rust client storing Blossom-backed Markdown notes by Nostr pubkey. The service uses a forked SDK and keeps its own index and keys.

### bch-message-service {#permissionless-software-foundation-bch-message-service}

[bch-message-service](https://github.com/Permissionless-Software-Foundation/bch-message-service/commit/cf327fc0725ac613118f8841e086d4ef4241d213) provides a REST source scaffold that publishes and queries already signed events through an operator-configured Nostr relay alongside BCH routes. No public service deployment is verified.

### spam-watch {#rzazo24-spam-watch}

[spam-watch](https://github.com/rzazo24/spam-watch/commit/8470ec0c5936a126cf779d5aed28f986bdea3961) documents a read-only Nostr monitoring job in source that writes local spam reports. Separate from the monitor, its [publisher source](https://github.com/rzazo24/spam-watch/commit/37094dfa015f1d82e09cd3a8acc344f81b70743f) defines an operator-run script that defaults to dry-run mode and can publish reviewed lists as [NIP-51](/en/topics/nip-51/) kind-30029 mute sets using the configured watcher key. No automatic enforcement or accuracy guarantee is established.

### qtnostr {#tigefa4u-qtnostr}

[qtnostr](https://github.com/tigefa4u/qtnostr/commit/13e70a87f38589ff08d19d0c6260b84e6f909616), a keyboard-first Linux desktop Nostr project, added [image uploads](https://github.com/tigefa4u/qtnostr/commit/41cb5460aa207a38840e48b1c52552a7d1cc2f85) and navigation to mentioned profiles' notes. According to the [project README](https://github.com/tigefa4u/qtnostr/blob/13e70a87f38589ff08d19d0c6260b84e6f909616/README.md), the Qt client can send and receive [NIP-17](/en/topics/nip-17/) private messages. Its [local note cache](https://github.com/tigefa4u/qtnostr/commit/3dca51d2c49007173ca05764d18623cd2c5434f5) retains the encrypted events and decrypts them for display in memory. It remains source-only, with no verified package or independent [NIP-05](/en/topics/nip-05/) publisher.

### The Glass {#new-the-glass}

The Glass's [initial Android v0.1.0 revision](https://gitworkshop.dev/npub1fetz9dt4eka56h0dpyly335v60mjf7k4gu2z7rqmptkz72e2pvhqvejzfa/relay.ngit.dev/the-glass/commit/5c609fe8ab82cb7f715648dec6b6b2af7f917541) (source-only) records app data as signed Nostr events in an on-device Citrine relay. It routes signing to Amber via [NIP-55](/en/topics/nip-55/) and lets users share generated app forms by [Blossom](/en/topics/blossom/) link.

### Torii Quest {#chiefmonkeyart-torii-quest}

Torii Quest, a Nostr browser game with a September alpha, posted a December 29 signed NIP-34 repository announcement. Its `v0.2.940-alpha` source adds an [option to disable publishing node-directory announcements](https://github.com/ChiefmonkeyArt/torii-quest/commit/94d6a656dbaf2185b6fcbc5ba854d98e0fea140a) from its server and owner's browser and removes Primal from default relay and media choices.

### Newlay control panel {#ngit-newlay-ui}

Newlay UI, [initial source](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/newlay-ui/commit/e06c68379899cb60e4213b78410aa3ccb35a07e9) for a separate control panel, starts and stops the established Newlay relay, edits TOML, checks the [NIP-11](/en/topics/nip-11/) information document, and manages [NIP-86](/en/topics/nip-86/) ban and allow lists.

### Staircase AI bot {#ngit-staircase-ai-bot}

Staircase Bot, separate [initial code](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/staircase-ai-bot/commit/a0db2ca9e280d1db67e010bc61f899d5ca793b05) with no verified public release, reads and replies to messages in the same group through the [Cordn](/en/topics/cordn/) CLI library and uses a configured local OpenAI-compatible endpoint.

### ShareSenses {#ariamokr-sharesenses}

[ShareSenses](https://ariamokr.github.io/sharesenses/) uses public Nostr relays for phone/tablet and Quest 3 rendezvous while WebRTC transports camera/audio. Its latest live [GitHub Pages deployment](https://github.com/AriaMoKr/sharesenses/actions/runs/52695063269) contains a relay reconnection fix. One maintainer-reported physical Tab S7 and Quest 3 test used the original GitLab deployment.

### GrandAnadie {#weskerty-grandanadie}

Browser game [GrandAnadie](https://weskerty.github.io/GrandAnadie/) [launched on GitHub Pages Dec 29](https://github.com/weskerty/GrandAnadie/actions/runs/52451956651). Nostr relays handle room discovery and signaling while WebRTC carries gameplay.

### Scruple Marketplace {#scruple-money-scruple-marketplace}

[Scruple Marketplace](https://marketplace.scruple.money/) offers Nostr listings for goods and services with private orders payable in Scruple. Its [December 27 initial source](https://github.com/scruple-money/scruple-marketplace/commit/9e0c0b3306b9ea8817fd300f1470543b78c62440) is v0.1.0, and the [pinned README](https://github.com/scruple-money/scruple-marketplace/blob/9e0c0b3306b9ea8817fd300f1470543b78c62440/README.md) describes those listings and private orders.

### Cell Squad {#world-atlantislabs-cellsquad}

This Android game arrived December 28 in its first observed [signed store APK](https://nostr.at/nevent1qqs8klsyx3wxaktvl0tlfy223ju6wzktplywnlc3m4fvmwwpmwum45cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkc9fjr). It supports solo offline play or nearby Bluetooth co-op over a separate transport, with optional Nostr sign-in. December 29 release [0.1.4](https://nostr.at/nevent1qqsqrfdqmkhqn8ku8c79swfn325l4kphkad4asjgevv6jxjvkk79uxqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjwknt) adds global and Nostr follows top-five leaderboards. Amber requests approval to publish personal bests, and cached standings remain available offline. December 30 build [0.1.5](https://nostr.at/nevent1qqsdsyylaqcxq7mwa79vcsuufcepttrvxs4j7gdsdd5svq0pw9g0q4sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk258kdu) keeps pre-paid-revival scores visible. No public source or independent gameplay test was located.

### Catatan {#tigefa4u-catatan}

Catatan's initial [December 26–27 source](https://github.com/tigefa4u/nostr/blob/64f43ce86b7ad596b85546e081b4c36f74ba90d9/README.md) implements a single-owner web microblog backed by a Cloudflare Worker relay. Its public feed reads through a same-origin Nostr relay, and publishing uses [NIP-42](/en/topics/nip-42/) authentication with an allowlisted administrator key. The source supports [image uploads and media export](/en/topics/blossom/). The [public website](https://tigefa.top/) and [NIP-11 relay document](https://tigefa.top/relay) are reachable, though the first production deployment date is unverified.

### Fizz Website Tester {#agent44labs-fizz-website-tester}

Agent44 Labs advertises Fizz for [NIP-90](/en/topics/nip-90/) kind-5600 browser tests in a December 30 [signed listing](https://njump.me/nevent1qqs2lc7yl4v2skef5zp53ktxpwfgd2dlyrtcmkl08fnvqjga9z3f5hcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqgcwaehxw309aex2mrp0yh8xmn0wf6zuum0vd5kzmqpz4mhxue69uhhyetvv9ujumn0wd68ytnwv46qz9rhwden5te0wfjkccte9ejxzmt4wvhxjmczyqj6um6us9zj89zqv7xnmfmgvjn65jn0nqvyst06kcg00zq7u40p5x69j2k) identifying the same provider key configured on its first-party [testing page](https://agent44labs.com/tester). That page describes submitting actions or assertions against a public site and receiving a pass/fail result with a screenshot. Subsequent paid tests use Lightning. The listing and live page establish the provider and advertised workflow, though no live job or payment was submitted.

## Protocol and Spec Work

### NIP-29 adds reactions to group calls {#nip-29-call-reactions}

An update to [NIP-29](/en/topics/nip-29/), the Nostr relay-based groups standard, [merged on December 27](https://github.com/nostr-protocol/nips/commit/8b67ed190132be48668d8d0e04384e25f842435c) to define interoperable emoji reactions in group calls as optional client behavior. LiveKit carries group call audio and video as well as reaction data. Those reactions use ephemeral LiveKit data packets that never become Nostr events.

### Cordn drafts live signals for groups {#cordn-group-live-signals}

[Cordn spec PR #19](https://github.com/Cordn-msg/cordn/pull/19) specifies how existing subscription fanout conveys transient typing alongside [Cordn](/en/topics/cordn/) group and call presence without persistence or replay. The draft covered in the December 16 issue has now merged.

### FIPS drafts relay endpoint and path guidance {#jmcorgan-fips-frcs}

[FIPS](/en/topics/fips/) consolidated its wire specification in the [FRC corpus](https://github.com/jmcorgan/fips-frcs/commit/5f5b05e5cf9575f5cdc97ddf345ef962490dafeb), including proposed draft FRC-1601 for Nostr rendezvous.

### ONOSENDAI drafts signed entry regions {#onosendai-signed-entry-regions}

A [merged draft](https://github.com/arkin0x/cyberspace/pull/104) lets games require entry from regions in signed [Cyberspace](/en/topics/cyberspace/) world data. Another merged [project-local draft](https://github.com/arkin0x/cyberspace/pull/159) defines kind-3346 Region Markers inside existing location-sealed bags, where readers show one applicable marker and honor owner/marker mutes.

### ONOSENDAI specifies how to handle unsupported world rules {#onosendai-unsupported-world-rules}

[PR #105](https://github.com/arkin0x/cyberspace/pull/105) instructs clients to skip unsupported optional rules and decline entry when a required rule is unsupported. The draft covered in the November 18 issue has now merged.

### ONOSENDAI drafts key service references for encrypted objects {#onosendai-encrypted-object-key-service}

[PR #70](https://github.com/arkin0x/cyberspace/pull/70) merges a draft letting partially encrypted 3D objects name an HTTPS key service, with a preview when clients cannot retrieve the key.

## Nostr in 2026: Year in review

### Group messaging across implementations {#2026-group-messaging}

This selection of 2026 milestones runs from January 1 through December 29 at 12:00 UTC. On November 23, an independent Kotlin implementation released [Marmot KMP v3.2.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.2.0). That month, it also tested cross-implementation event exchange in a [command-line loopback](https://github.com/vitorpamplona/marmot-kmp/pull/23) between `amy` and White Noise's `wn` 0.19.0, built on the [Marmot](/en/topics/marmot/) Development Kit (MDK). Kotlin read 15 White Noise events and MDK read 26 Kotlin events, and the loopback check covered only those tested application events. In December, the shared Rust implementation behind White Noise released stable [MDK v0.24.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.24.0) with upgrade continuity that requires coordinated storage migrations.

### Android app distribution and provenance {#2026-app-distribution}

On September 4, [Zapstore 1.1.2](https://github.com/zapstore/zapstore/releases/tag/1.1.2), a permissionless Android app store, shipped [NIP-01](/en/topics/nip-01/) event-ID validation to reject mismatched events and began showing the installer package ID for apps installed elsewhere. A [Zapstore relay commit](https://github.com/zapstore/relay/commit/3919bf28428c3223fcbdadea87704ffbeac8bc97) retained repeated signing-certificate hashes so an app's signing lineage persists across key rotations, and an October [relay commit](https://github.com/zapstore/relay/commit/2db190fe96c84da0fc3a6dac6001e7f160917f2c) adopted dedicated certificate-ancestry tags. In November, [Zapstore 2.0.5](https://github.com/zapstore/zapstore/releases/tag/2.0.5) let users turn social features off. The switch signs users out and clears local social data without removing saved apps and catalogs.

### File storage from packaged servers to standard uploads {#2026-file-storage}

On April 9, [Bloom v0.1.0](https://github.com/nostrnative/bloom/releases/tag/v0.1.0) shipped as a bundled desktop [Blossom](/en/topics/blossom/) server and Nostr relay with SHA-256 addressing and [NIP-94](/en/topics/nip-94/) file metadata. Its GitHub release lists desktop packages for macOS and Windows as well as Linux. It also lists Android APK and AAB builds. On November 22, Blossom added [BUD-13](/en/topics/bud-13/) as an optional merged draft specification ([PR #100](https://github.com/hzrd149/blossom/pull/100)). The draft defines [hash-addressed uploads and optional mirroring](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md), paired with [method discovery](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) so clients can check which operations a server supports.

### Git over Nostr drafts and repository browsing {#2026-git-over-nostr}

The [NIP-34](/en/topics/nip-34/) Git client [GitWorkshop 4.1.0](https://njump.me/nevent1qqswf45vw8y5metnu8tc2fge0lr7sy8nmuk264kryrd45wqles5kfvqqrtwl3) introduced recoverable contribution drafts saved locally per account so unfinished work survives browser restarts. It also added explicit retries and kept signing and payment retries manual. In December, the signed [GitWorkshop 4.6.0](https://njump.me/nevent1qqs0943euxkksm34sqv6nslx5dfepv39ulg00u6jxfmtjkvr8h34t7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vngk6ra4g) release added an optional repository browser for operators of GRASP servers, which host Git repositories announced and located over Nostr. The update pairs that browser with a [companion preview service](https://gitworkshop.dev/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/relay.ngit.dev/gitworkshop-previews/commit/ac38bada515911d7aa660a413acd46eb46ad39f6) and uses short URLs from [NIP-AD](/en/topics/nip-ad/), which remains a [draft proposal](https://github.com/nostr-protocol/nips/pull/2406).
