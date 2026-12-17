---
title: "Nostr Compass #53"
date: 2026-12-16
publishDate: 2026-12-16
draft: false
type: newsletters
---

**This week:** [GitWorkshop](#gitworkshop) brings a repository browser to GRASP servers. [Bell](#bell) lets readers see why posts were filtered and restore them individually. [Feather Desktop](#dergigi-feather-desktop) is a new keyboard-first Nostr reader.

## Top Stories

### GitWorkshop {#gitworkshop}

The signed [GitWorkshop 4.6.0 release](https://njump.me/nevent1qqs0943euxkksm34sqv6nslx5dfepv39ulg00u6jxfmtjkvr8h34t7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vngk6ra4g) lets GRASP operators serve a Git repository browser and issue short repository URLs using the [draft NIP-AD format](/en/topics/nip-ad/). Operators can limit the browser to the repositories they host. A [companion service](https://gitworkshop.dev/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/relay.ngit.dev/gitworkshop-previews/commit/ac38bada515911d7aa660a413acd46eb46ad39f6) can generate link previews for repositories, issues and pull requests.

### Bell 0.25.0 {#bell}

The Android Nostr client Bell adds a filtered-spam review in its signed [0.25.0 release](https://njump.me/nevent1qqs9j9mavn5vajqdnx3wxytdnsatqq5qwvynqk4xa0v5z7pwsewnxjqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfyuyeh663ehqd3zt6s8uet0dthrywzrm6z0huw8yfdmxsrgud3dst9z25x). It shows why each post was hidden and lets users restore posts without replaying old alerts.

### Feather Desktop {#dergigi-feather-desktop}

Feather Desktop is a new keyboard-first Nostr reader built with Qt Quick, separate from the web Feather app. December 14 [v0.166.0](https://github.com/dergigi/feather-desktop/releases/tag/v0.166.0) provides binaries and SHA-256 checksums for Omarchy and Arch on x86_64, Apple Silicon macOS and x86_64 Windows. The macOS build is not notarized and the Windows build is unsigned.

## Tagged Releases

### LNbits Multirelay {#lnbits-multirelay}

[LNbits Multirelay 0.3.0](https://github.com/lnbits/multirelay/releases/tag/v0.3.0) gives Nostr clients one WebSocket for several upstream relays. Its installable multiplexer shares upstream connections, exposes [NIP-11](/en/topics/nip-11/) relay metadata and includes [NIP-17 private-message diagnostics](/en/topics/nip-17/). Upstream relays provide message history.

### Transponder 0.3.0 {#transponder}

The [Marmot](/en/topics/marmot/) push notification server can now take draft v2 post-quantum tokens alongside v1. In [Transponder 0.3.0](https://github.com/marmot-protocol/transponder/releases/tag/transponder-v0.3.0), released December 13, v2 handling is opt-in. Post-quantum groups that use MDK's v2 trigger path need a v2-enabled server to receive pushes. Apple and Google delivery now run on separate queues, so throttling at one provider leaves the other's slots free. The readiness check now fails unless a relay gift-wrap subscription is live. A [later Marmot spec change](https://github.com/marmot-protocol/marmot/pull/569) salts push-token fingerprints per group and member so the same device does not advertise one fingerprint across groups.

### MDK {#marmot-protocol-mdk}

Developers using the Marmot Development Kit can opt into experimental hybrid post-quantum group creation. [MDK 0.23.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.23.0), published December 9, ships the group-creation policy and multi-suite KeyPackages in the stable Rust workspace. The December 15 [MarmotKit 0.24.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.24.0-rc.2) and [Marmot C 0.24.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotc-v0.24.0-rc.2) prereleases [default new eligible groups to hybrid](https://github.com/marmot-protocol/mdk/pull/4310) when members support it and the [push configuration permits](https://github.com/marmot-protocol/mdk/pull/4298). They also [share the post-quantum identity seed with linked devices](https://github.com/marmot-protocol/mdk/pull/4215). MDK’s main branch [batches SQLite writes during large-group catch-up](https://github.com/marmot-protocol/mdk/pull/4458).

### Amber {#greenart7c3-amber}
The Android Nostr signer Amber [7.0.0](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0) adds an opt-in localhost relay that accepts inbound [NIP-46 remote signing](/en/topics/nip-46/) requests. Its proxy takes [NIP-55 Android signing](/en/topics/nip-55/) requests from local apps and delegates them to a remote NIP-46 signer. The stable release also adds bunker-request approvals from Android notifications.

### marmot-ts {#marmot-protocol-marmot-ts}

Apps built on marmot-ts now work with live groups that follow changes to each group's relay routing. These replace the connection handles of earlier versions. [Release 0.10.0](https://github.com/marmot-protocol/marmot-ts/releases/tag/v0.10.0) of the TypeScript Marmot toolkit, published December 11, also replaces key-value stores with typed account and per-group databases and moves encryption at rest into the storage layer. A one-time migration from v0.9 keeps existing data. The separately published [`@internet-privacy/marmots-cli` 0.10.0](https://registry.npmjs.org/@internet-privacy%2fmarmots-cli/0.10.0) provides a CLI and TUI. [Nostrautica Android 0.19.0](https://github.com/jooray/nostrautica/releases/tag/android-v0.19.0), released December 15, ships with both marmot-ts 0.10.0 and MarmotKit 0.23.0.

### Nostream 3.18.0 {#cameri-nostream}

Nostream, a TypeScript relay, released [3.18.0](https://github.com/cameri/nostream/releases/tag/nostream%403.18.0) on December 9. It adds an opt-in [NIP-86](/en/topics/nip-86/) management endpoint that covers only pubkey ban and allow lists and accepts [NIP-98 HTTP authentication](/en/topics/nip-98/) requests from configured admin keys ([PR #1445](https://github.com/cameri/nostream/pull/1445)). The release also fixes the relay container ignoring a separately configured settings directory ([PR #1380](https://github.com/cameri/nostream/pull/1380)). Merged source since then [adds NIP-86 methods](https://github.com/cameri/nostream/pull/1482) for allowed and disallowed event kinds and for the relay’s name, description and icon. The relay lists NIP-86 in its NIP-11 document only while the endpoint is enabled with at least one admin key.

### Citrine v3.4.0 {#citrine}

Citrine's stable [v3.4.0](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.0) ships the private-event and group access checks previously available in its Android relay prerelease. It also removes the Android ContentProvider API and lengthens an idle Tor timer from one second to 15 seconds to reduce idle work.

### Marmot Agents v0.1.0 and v0.2.0-rc.3 {#marmot-agents}

Marmot Agents, which connects local coding agents to encrypted Marmot chats, published stable `marmot-agent` [v0.1.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.1.0) on December 9. It uses socket protocol v3.

The [v0.2.0-rc.3 prerelease](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.2.0-rc.3) followed on December 13. It adds steering for active turns in [Claude Code](https://github.com/marmot-protocol/marmot-agents/pull/383) and [Antigravity](https://github.com/marmot-protocol/marmot-agents/pull/384).

### Marmish v0.3.3 {#marmish}

Marmish, a Rust remote administration tool that runs over Marmot, released [v0.3.3](https://github.com/Epiphytic/marmish/releases/tag/v0.3.3) on December 14. It adds [static builds for older Linux hosts and a passphrase-protected embedded keyring](https://github.com/Epiphytic/marmish/pull/11). Copying files requires the exact same Marmish version on both peers.

### Sidecar {#dmnyc-sidecar}


Sidecar’s publishing extension [v1.20.5](https://github.com/dmnyc/sidecar/releases/tag/v1.20.5) can [edit a published article from Reads](https://github.com/dmnyc/sidecar/pull/811) while keeping its Nostr address and original publication date. It also [forgets relay drafts deleted by another app](https://github.com/dmnyc/sidecar/pull/814). [v1.20.4](https://github.com/dmnyc/sidecar/releases/tag/v1.20.4) restores the Mozilla-signed Firefox Add-ons build, lets a user set a draft aside and [asks for wallet access once per signed-in site](https://github.com/dmnyc/sidecar/pull/803). [v1.20.3](https://github.com/dmnyc/sidecar/releases/tag/v1.20.3) puts payable invoices in notifications for connected NWC wallets.

The source now [distinguishes local from relay drafts](https://github.com/dmnyc/sidecar/pull/802) and tightens [NIP-07 browser-signing permissions](/en/topics/nip-07/) and WebLN controls ([PR #790](https://github.com/dmnyc/sidecar/pull/790)). Later merges can [create a key from dice rolls or coin flips](https://github.com/dmnyc/sidecar/pull/817) and restore NIP-06 recovery words, and NIP-98 HTTP-auth prompts now [show the destination host and method](https://github.com/dmnyc/sidecar/pull/820).

### Streets {#eyemono-moe-streets}

The web client’s December 13 release [v1.26.0](https://github.com/eyemono-moe/streets/releases/tag/v1.26.0) plays nokakoi sound packs and tracks inline. Custom emojis in notes and reactions now [carry the emoji set address](https://github.com/eyemono-moe/streets/pull/1276), so other clients can find the set. When a remote signer is still awaiting approval, the client [waits up to one minute](https://github.com/eyemono-moe/streets/pull/1267). The release [uses relay and author hints](https://github.com/eyemono-moe/streets/pull/1277) to find reaction, repost and zap targets.

### Marble {#sybenx-marble}

The Android signer’s December 15 release [v0.16.25](https://github.com/sybenx/marble/releases/tag/v0.16.25) restores connections when the phone wakes up or gets back online. The reconnect fix applies to web sign-in and to existing signed-in sites that are still waiting on the phone to respond.

### Labradorite {#greenart7c3-labradorite}

The Marmot messenger’s signed [Labradorite 0.22.5 Android release](https://njump.me/nevent1qqs2pjqr49axdcycpvrt35u04rlc9qwh60qayu24tlv44umx65p90rqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs827g8dkd07zjvlhh60csytujgd3l9mz7x807xk3fewge7rwlukxgryuy53) [checks relays for active Marmot KeyPackages and rotates them after invitations](https://gitworkshop.dev/npub1w4uswmv6lu9yel005l3qgheysmr7tk9uvwluddznju3nuxalevvs2d0jr5/relay.ngit.dev/nostr-agents/commit/919d0f5ececcb1abf9f61b026a8df83fb13cb0f5). Its Linux agent includes the same change. A sent-message delivery indicator [arrived in 0.22.0](https://gitworkshop.dev/npub1w4uswmv6lu9yel005l3qgheysmr7tk9uvwluddznju3nuxalevvs2d0jr5/relay.ngit.dev/nostr-agents/commit/134982aa1b336c316dc39b0ccbec98d94eef78ed).

### Zapstore {#zapstore-zapstore}

Zapstore's [2.0.6 release](https://github.com/zapstore/zapstore/releases/tag/2.0.6) checks the target Android SDK and version code against the listing during installation, and limits APK downloads to the listed file size. The Android app store can also copy an installed APK to a location you choose and create or edit app stacks.

### Bitchat {#permissionlesstech-bitchat}
The Bluetooth and Nostr messenger Bitchat [v2.2.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.2.1) [publishes Everyday Mode's NIP-17 inbox relay list](https://github.com/permissionlesstech/bitchat/pull/2315) as kind 10050, so other Nostr clients can find where to send private messages. Over Bluetooth, [v2.2.2](https://github.com/permissionlesstech/bitchat/releases/tag/v2.2.2) [retries queued messages that never left the device](https://github.com/permissionlesstech/bitchat/pull/2507) once an indirect mesh route returns. Place Feed replaces legacy location notes and `/drop`.

Version 2.2.1 also [routes private messages and read receipts through the DM relay pool](https://github.com/permissionlesstech/bitchat/pull/2372), [normalizes rumor IDs for push handoffs](https://github.com/permissionlesstech/bitchat/pull/2359), and [keeps decrypted media from lingering](https://github.com/permissionlesstech/bitchat/pull/2456) in Stealth or expired chats.

### diVine {#divinevideo-divine-mobile}

The short-video app diVine introduced Together, its collaborative recorder, in [Android 1.0.39](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.39) alongside classic Vine remixes and clip backups. [The signed Android downloads](https://github.com/divinevideo/divine-mobile/releases/expanded_assets/1.0.40) for [1.0.40](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.40) also include Together. [Android 1.0.41](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.41) [turns video series on by default](https://github.com/divinevideo/divine-mobile/pull/12078), adds [a Series browser](https://github.com/divinevideo/divine-mobile/pull/11963) and, according to its notes, brings new editor effects, text styles and intros. The repository also adds a [Cashu](/en/topics/cashu/) wallet and zaps ([PR #12091](https://github.com/divinevideo/divine-mobile/pull/12091)) for Zapstore APKs built with the wallet flag, using [a Dart Cashu library](https://github.com/divinevideo/divine-mobile/pull/12049). Private-message [read-state updates](https://github.com/divinevideo/divine-mobile/pull/12074) and [sender copies](https://github.com/divinevideo/divine-mobile/pull/11986) now wait for a relay to accept them.

### XMRadar {#kyc-rip-xmradar}

The browser extension's December 15 [v0.6.24 release](https://github.com/KYC-rip/xmradar/releases/tag/v0.6.24) can preserve an X mention when copying a post, thread or article to Nostr. It looks up the handle in xmr.bio's signed directory or a user override, then adds a Nostr mention and `p` tag for a matching key. Unmapped handles stay in the text.

### applesauce-concord {#hzrd149-applesauce-concord}
The [Concord](/en/topics/concord-protocol/) client toolkit applesauce-concord’s stable [v0.4.0](https://github.com/hzrd149/applesauce-concord/releases/tag/v0.4.0) encrypts community images and attachments before handing them to a [Blossom](/en/topics/blossom/) uploader, which receives only ciphertext. Thread replies can carry encrypted attachments too. A breaking change updates the host upload API. Built on it, [opencode-concord v0.1.0](https://registry.npmjs.org/opencode-concord) from December 11 lets an OpenCode agent interact with existing Concord groups ([source](https://github.com/hzrd149/opencode-concord)).

### Postilla {#isolabellart-postilla}
The Android Nostr client Postilla authenticates NWC replies and binds zap invoices to signed requests in [v2.0.28](https://github.com/isolabellart/Postilla/releases/tag/v2.0.28) ([request-binding change](https://github.com/isolabellart/Postilla/pull/53)). [v2.0.30](https://github.com/isolabellart/Postilla/releases/tag/v2.0.30) adds background notifications for NIP-17 DMs. In [v2.0.35](https://github.com/isolabellart/Postilla/releases/tag/v2.0.35) a post can publish after its primary Blossom upload while mirror copies queue separately.

### fips2go {#fr34aky-fips2go}
The Android [FIPS](/en/topics/fips/) client [fips2go 0.21.0](https://github.com/fr34aky/fips2go/releases/tag/v0.21.0) lets buyers report paid exits and [read reports from the past 30 days](https://github.com/fr34aky/fips2go/pull/185). A report carries [blind-signed purchase tokens](https://github.com/fr34aky/fips2go/pull/180) and uses a key specific to that purchase. The app schedules it for public Nostr relays [2 to 26 hours later](https://github.com/fr34aky/fips2go/pull/182), outside the VPN. Users can optionally add their name with a [NIP-55 signer](https://github.com/fr34aky/fips2go/pull/183). [Version 0.20.0](https://github.com/fr34aky/fips2go/releases/tag/v0.20.0) [shows an exit’s operator](https://github.com/fr34aky/fips2go/pull/173) when both the organization’s signed list and the exit’s advert confirm the relationship.

### Disgus {#carlitoplatanito-disgus}
Disgus [v0.2.1](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.1) shows Nostr replies in web embeds configured for an event ID. New default relays fix empty site configurations, and [embeds disable signing when a browser signer is unavailable](https://github.com/carlitoplatanito/disgus/pull/146). The embed [shows an empty state](https://github.com/carlitoplatanito/disgus/pull/135) when the relay finishes without returning a root event. [v0.2.4](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.4) improves mobile support and [preserves the well-known identity document](https://github.com/carlitoplatanito/disgus/pull/143) when deploying to Pages.

### Iris Chat {#irislib-iris-chat-rs}
The Nostr messenger Iris Chat shipped stable [v2026.12.15.2](https://github.com/irislib/iris-chat-rs/releases/tag/v2026.12.15.2) with Android release-build calling fixes and updated Nostr Double Ratchet code. The Android APK signing key has changed, so Android users upgrading from the previous release or older must back up their secret key first and then reinstall.

### Echoes Calendar {#echoes-calendar}
[Echoes Calendar 1.2.1](https://njump.me/nevent1qqs0n7jmgpgcr3ga462kr05vmcs266uascakcwf2qt3lylnsuuhlwysprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxfrq02vpvwhec8q4y6ty95jptjf7vvxeg9zs8jn3kcmx8jm0gdfsgu968n) adds two-way encrypted sync with Calendar by Formstr plus read-only imports of [NIP-52 calendar events](/en/topics/nip-52/). The app [keeps its existing sync and Tasks mirroring](https://github.com/lwb89dev/astraea) and now targets Android only.

### Noroshi {#noroshi}
The Android Nostr client’s signed release [Noroshi 0.2.1](https://njump.me/nevent1qqsp0uqyrncsscpsdphep8k2nvcpwatvngmyr2kx09lkhvhehh8dqwqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsqh5nw95s3gxrg8hv0y06f46s4zerhdmfp3w7523r9zr8k7lef4kcpe8fch) opened its [source](https://github.com/Itokichi0000/nostr-client) under MIT and removed Firebase Cloud Messaging and Play Install Referrer. The repository documents NIP-55 sign-in, optional Tor relay connections and Marmot messaging. Merged code [tries another Blossom server](https://github.com/Itokichi0000/nostr-client/pull/129) if the configured server refuses a photo upload, including when a server blocks Tor exits.

### Lightning Identity {#start9-community-lightning-identity-startos}

Start9’s Lightning Identity package moves Nostr Wallet Connect payment execution into a separate guard in [0.2.0:0](https://github.com/Start9-Community/lightning-identity-startos/releases/tag/v0.2.0_0). The core no longer has a credential that can pay by itself. Payments pending at upgrade may stay pending and can be released by hash in the Admin UI. Earlier tags [0.1.5:0](https://github.com/Start9-Community/lightning-identity-startos/releases/tag/v0.1.5_0) and [0.1.6:0](https://github.com/Start9-Community/lightning-identity-startos/releases/tag/v0.1.6_0) fix NWC authorization, revoked connections and LND connection budgets ([#13](https://github.com/Start9-Community/lightning-identity-startos/pull/13), [#14](https://github.com/Start9-Community/lightning-identity-startos/pull/14), [#15](https://github.com/Start9-Community/lightning-identity-startos/pull/15)).

### Hushroom {#hivetalk-hushroom}

HiveTalk’s [Hushroom 0.1.0](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.0) is an encrypted Cordn desktop client for macOS, Windows and Linux. It syncs groups and new messages across linked Hushroom and [Cordn](/en/topics/cordn/) web devices, though existing history needs a backup. [0.1.1](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.1) lets any linked device use new invitations and adds pairing-code rotation plus cleanup of unneeded encrypted copies. [0.1.2](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.2) adds group details and keeps profile fields set by other clients ([#29](https://github.com/HiveTalk/hushroom/pull/29), [#31](https://github.com/HiveTalk/hushroom/pull/31), [#44](https://github.com/HiveTalk/hushroom/pull/44)).

### KithMoot {#forgesworn-kithmoot}

The KithMoot conferencing client’s desktop [0.1.252](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.252) adds [encrypted Tor-only rooms under temporary identities](https://github.com/forgesworn/kithmoot/pull/1165). [0.1.264](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.264) brings [Bluetooth room polls through an Android phone](https://github.com/forgesworn/kithmoot/pull/1231). Signed Android [0.6.250](https://njump.me/nevent1qqs20jvlp4hx0crr0cx05u4mvnz5xxqk2t3lccx24xaz4tkjfewn9pqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gq9jaqk) retries pending sends on relay reconnect until acknowledged. Node [prerelease rc.5](https://github.com/forgesworn/kithmoot/releases/tag/node-v0.1.0-rc.5) adds [delegated hosting](https://github.com/forgesworn/kithmoot/pull/1302) and address-change checks, following [replay-guard changes](https://github.com/forgesworn/kithmoot/pull/1312). Merged source adds [owner-signed text expiry](https://github.com/forgesworn/kithmoot/pull/1212) for [live and relayed messages](https://github.com/forgesworn/kithmoot/pull/1211). It also [cleans up expired history](https://github.com/forgesworn/kithmoot/pull/1222) and [keeps the existing DM relay list when a read times out](https://github.com/forgesworn/kithmoot/pull/1148). Desktop [0.1.271](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.271) and Android [0.6.252](https://njump.me/nevent1qgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqspsgj4sf65jmyprhh5x6rkw3qdqyvhgsaj8q7a5km4qr4g4pwzrzqzqqkkj) turn the room privacy dial's join step into an Ask before letting people in switch, so people who open an invite link wait for approval ([#1337](https://github.com/forgesworn/kithmoot/pull/1337)). Until everyone in a room updates, older versions may still let people in without asking.

### Pacto {#covenant-gov-pacto-app}

The Marmot group messaging app [Pacto v0.8.3](https://github.com/covenant-gov/pacto-app/releases/tag/v0.8.3) detects and repairs missing open-squad channel membership after a Welcome fails to reach a recipient. Repair still needs a reachable authorized peer and a fresh KeyPackage, and leaves closed channels and healthy members untouched. The release also adds local trust tiers for DM requests and syncs pinned conversations ([#588](https://github.com/covenant-gov/pacto-app/pull/588), [#636](https://github.com/covenant-gov/pacto-app/pull/636)).

### Quartz {#vitorpamplona-quartz}

The Kotlin Nostr library’s [Quartz 2.36.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.36.0) release learns filter-count limits from relay refusals and picks a replacement timestamp newer than the version a list edit supersedes. A private-tags cache saves remote-signer decrypt round trips, and an explicit NIP-17 rumor handoff is available ([#203](https://github.com/vitorpamplona/quartz/pull/203), [#200](https://github.com/vitorpamplona/quartz/pull/200)). The main branch adds [OpenFumes event types](https://github.com/vitorpamplona/quartz/pull/201) for crowdsourced fuel and charging prices.

### My Signet {#forgesworn-signet-app}

The Nostr signer’s [My Signet 0.35.0](https://github.com/forgesworn/signet-app/releases/tag/v0.35.0) release refuses to replace kind-0 profile data when it cannot verify the current record. Local apps wait for remote signer availability, and malformed NIP-46 requests with usable IDs get an error reply so callers stop waiting ([#173](https://github.com/forgesworn/signet-app/pull/173), [#176](https://github.com/forgesworn/signet-app/pull/176), [#172](https://github.com/forgesworn/signet-app/pull/172)). Later merged source orders linked-device signing-rule writes ([#181](https://github.com/forgesworn/signet-app/pull/181)).

[Android 0.35.2](https://njump.me/nevent1qqsryxefupdw0vtxlvv3v6svqekjdsnr25a58wqclcw5hcx63td0rmcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gy43t5z) ships that ordering fix and clears saved rules when a child’s phone is unpaired. [Android 0.35.3](https://njump.me/nevent1qqsz6ztr4a4tms7frpa42k20dj3lr5h83uy9l3hfwje5unyna35828gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gkawqwu) fixes how Keep sharing grants are replaced and verifies a relocated Keep before pairing ([release](https://github.com/forgesworn/signet-app/releases/tag/v0.35.3)). [Version 0.35.4](https://github.com/forgesworn/signet-app/releases/tag/v0.35.4) can [pair with sites whose relay requires NIP-42 authentication](https://github.com/forgesworn/signet-app/pull/189) before it carries [NIP-46](/en/topics/nip-46/) traffic, and it signs in only as the persona or app endpoint paired through that relay. Pairings made with earlier versions must be redone to work on such relays.

### Nostr Vault {#btcforplebs-nostr-vault}

Nostr Vault 3.5.0 is out for Android on [GitHub](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.0-b161) and [Zapstore](https://njump.me/nevent1qqsg3ahdpnnhxxkjcr4d5g8ysd7chcwduvgcg8g5tc67xfcjahs4xhcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsxr0mepvsfftasxj2uncfk4nmpt0s0enpvh9d44na47mxwlcvtqcstrh7x7), on the web and, since December 16, on the [App Store](https://apps.apple.com/app/nostr-vault/id6759681282) ([release notes](https://nostrvault.app/docs/whats-new/)). Android build 161 recommends Zeus via Nostr Wallet Connect, removes its built-in Cashu wallet, adds Low Data and gives each device its own page in Vault Mesh. [Build 158](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.3.4-b158) separates send, read and inbox relays. Android source [keeps non-DM gift wraps from holding up DMs and limits its Amber grant to named event kinds](https://github.com/btcforplebs/nostr-vault/pull/3709). Android [feeds and threads](https://github.com/btcforplebs/nostr-vault/pull/3521) use a shared [relay directory](https://github.com/btcforplebs/nostr-vault/pull/3512), [capped connection pool](https://github.com/btcforplebs/nostr-vault/pull/3507) and [per-query cursors](https://github.com/btcforplebs/nostr-vault/pull/3516), with [relay controls grouped together](https://github.com/btcforplebs/nostr-vault/pull/3515). The default branch also extends [Low Data to web](https://github.com/btcforplebs/nostr-vault/pull/3590), [limits web and Apple DM delivery to public relay entries](https://github.com/btcforplebs/nostr-vault/pull/3383) and [sends profile saves to indexers](https://github.com/btcforplebs/nostr-vault/pull/3727). Merged source sends voice-room reactions as one LiveKit data message on `nostr.reaction` carrying a plain emoji or a custom-emoji URL, following the open [NIP-29 AV-space reactions proposal](https://github.com/nostr-protocol/nips/pull/2583) ([web](https://github.com/btcforplebs/nostr-vault/pull/3770), [Android](https://github.com/btcforplebs/nostr-vault/pull/3771), [Apple](https://github.com/btcforplebs/nostr-vault/pull/3768)). Zaps now [pay a profile's lud16 address before any lud06](https://github.com/btcforplebs/nostr-vault/pull/3805) on all three platforms. Merged [Apple and engine](https://github.com/btcforplebs/nostr-vault/pull/3816) and [Android](https://github.com/btcforplebs/nostr-vault/pull/3819) code can now reach a [NIP-46](/en/topics/nip-46/) signer over [FIPS](/en/topics/fips/) without a Nostr relay.

### Torii {#letdown2491-torii}

[Torii 0.41.0](https://github.com/Letdown2491/torii/releases/tag/v0.41.0) cuts relay EVENT write stalls by queuing group commits and freeing worker threads while the disk writes, tunes allocator memory and avoids Btrfs copy-on-write stalls on new stores. The project reports nearly triple write throughput and roughly half the memory use ([#92](https://github.com/Letdown2491/torii/pull/92)). Its benchmark tool [ends a write phase when acknowledgements stop](https://github.com/Letdown2491/torii/pull/90) and reports the confirmed writes.

### Equinox {#newrizen-equinox}

[Equinox 1.8.8](https://github.com/newrizen/equinox/releases/tag/v1.8.8) pairs a phone with an Android TV by code and sends video links as ephemeral NIP-44 encrypted relay messages under separate device keys. Published [notes](https://github.com/newrizen/equinox/blob/v1.9.1/CHANGELOG.md) report browser end-to-end tests against simulated relays, with physical TV playback untested. Version [1.9.1](https://github.com/newrizen/equinox/releases/tag/v1.9.1) makes Primal Blossom the default media host.

### cln-nip47 {#daywalker90-cln-nip47}

The Core Lightning plugin [cln-nip47 0.2.3](https://github.com/daywalker90/cln-nip47/releases/tag/v0.2.3) can handle up to 16 concurrent Nostr Wallet Connect requests per connection. Balance and invoice queries can proceed while a payment is in flight. Transaction-list responses now stay within the NIP-44 plaintext size limit.

### TEPP Trio {#tepp-trio}

In the parent-and-child Nostr suite, the signed [TEPP Parents 0.5.0 test release](https://njump.me/nevent1qqsfy8l62qckuw3uy27ck8m7m28h43sf9w64fa8dmt0ftyc8emp8c4sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs9afryspzmk8ljyfj4mhfkumwwmhzrtyxzvzgvfp477w80g5x6t0gqv7wl5) moves signing for the children’s clients into the Parents app. Kids Explore and Kids Video now [ask Parents to sign supported actions](https://gitworkshop.dev/npub1t6jxfqz9hv0lygn9thwndekuahwyxkgvycyscjrtauuw73gd5k7sqvksrw/relay.ngit.dev/tepp-trio/commit/aadb5471515f82ebf051cd371d8c5a34b08b796d) within the parent’s policy. Users need to update all three apps and reconnect their devices.

### Mostro {#mostrop2p-mostro}

The peer-to-peer Nostr exchange node’s [Mostro v0.20.4](https://github.com/MostroP2P/mostro/releases/tag/v0.20.4) release bans same-identity takes and publishes an in-progress state for every take. Subsequent main-branch merges [give payouts a routing fee floor](https://github.com/MostroP2P/mostro/pull/1164), [record the fee paid](https://github.com/MostroP2P/mostro/pull/1165) and [identify payouts that failed because the payee was offline](https://github.com/MostroP2P/mostro/pull/1166). A later merge [stops counting buyers who cannot receive against a node’s payout health](https://github.com/MostroP2P/mostro/pull/1169), following an open [protocol proposal](https://github.com/MostroP2P/protocol/pull/97).

### Hashtree discovers Blossom servers and fixes repository visibility {#mmalmi-hashtree}

The TypeScript runtime for Hashtree’s content-addressed repository and media tools now finds a viewed author's Blossom read servers through [BUD-03](/en/topics/bud-03/). The CLI fixes a visibility defect that could publish a restricted repository. Later runtime work improves per-route streaming and exact addressable event lookup ([runtime v0.5.80](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.80), [runtime v0.5.78](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.78), [v0.5.26](https://github.com/mmalmi/hashtree/releases/tag/v0.5.26), [runtime v0.5.76](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.76)). The [v0.5.30 CLI](https://github.com/mmalmi/hashtree/releases/tag/v0.5.30) bundles a Rust BitTorrent engine with a Nostr-discovered VPN exit client. It also adds paid file sharing over FIPS.

### NWC Lab {#ajaysehwal-nwc-check}

The [NIP-47 Nostr Wallet Connect](/en/topics/nip-47/) checker published its first [desktop installers](https://github.com/ajaysehwal/nwc-check/releases/tag/v0.1.0). [Version 0.2.0](https://github.com/ajaysehwal/nwc-check/releases/tag/v0.2.0) adds optional recovery and [rate-limit checks](https://github.com/ajaysehwal/nwc-check/pull/64) and [removes a wallet-specific check](https://github.com/ajaysehwal/nwc-check/pull/59). The project is now NWC Lab, and [version 0.3.0](https://github.com/ajaysehwal/nwc-lab/releases/tag/v0.3.0), its first release under that name, lets payment checks [pay a Lightning address through LNURL-pay](https://github.com/ajaysehwal/nwc-lab/pull/60). It also [asks for confirmation only before mainnet payments](https://github.com/ajaysehwal/nwc-check/pull/74), and the [renamed desktop app](https://github.com/ajaysehwal/nwc-lab/pull/75) installs alongside the old NWC Check app.

### LaWallet {#lawalletio-lawallet-nwc}

LaWallet [v2.12.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.12.0) gives web wallet users an optional flow to publish a [kind 10011 identity claim](https://github.com/lawalletio/lawallet-nwc/pull/452) for the [NIP-05 DNS-backed Nostr address](/en/topics/nip-05/) tied to their Lightning Address. The flow uses a proposed [NIP-39](/en/topics/nip-39/) claim type and asks the user’s signer to sign the claim.

### Linky {#linky-fit-linky}

The messenger and wallet’s [Linky 26.12.2](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.2) release displays [decrypted messages in phone notifications](https://github.com/linky-fit/linky/pull/798) and [keeps read state across devices](https://github.com/linky-fit/linky/pull/797). [26.12.3](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.3) opens [private groups](https://github.com/linky-fit/linky/pull/815) with [replies and edits](https://github.com/linky-fit/linky/pull/821) and [encrypted images](https://github.com/linky-fit/linky/pull/842) to all users. It shows which contacts trust an unfamiliar Cashu mint and lets users choose which mint pays. Main also adds [signed recipient inbox discovery](https://github.com/linky-fit/linky/pull/830), [a fallback for older wallets](https://github.com/linky-fit/linky/pull/832), [direct LNURL and NIP-05 requests](https://github.com/linky-fit/linky/pull/813) and [voice calls](https://github.com/linky-fit/linky/pull/844).

### nostr-pubsub {#mmalmi-nostr-pubsub}

The Nostr publishing and subscription library’s [nostr-pubsub-ts v0.5.55](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.55) release schedules NostrRuntime outbox retries on demand and uses @fips/tcp nextPollAt to avoid idle TCP timer wakeups in the [FIPS transport](/en/topics/fips/).

### Routstrd {#routstr-routstrd}

Release [Routstrd 0.6.2](https://github.com/Routstr/routstrd/releases/tag/v0.6.2) of the daemon for Routstr’s Nostr-discovered AI network removes per-origin Enclava pin configuration and ties node identity to signed Nostr 38421 listings and the team-signed 8428 release ([#203](https://github.com/Routstr/routstrd/pull/203)). Required mode still assesses each connection or request and fails closed when it cannot verify a claim.

### Nostr Agent Bridge {#nostr-agent-bridge}

The independently developed Nostr DM bridge's [v0.5.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.5.0-alpha) adds optional SOCKS5/Tor routing for outbound relay connections, including an onion-only scope, plus read-only local Tor status.

### nsite Gateway for StartOS {#nsite-gateway-for-startos}

An independently packaged [StartOS install](https://github.com/alru78/nsite-gateway) of nsite-gateway 3.9.0 published an x86_64 S9PK on December 10 ([v3.9.0-0](https://github.com/alru78/nsite-gateway/releases/tag/v3.9.0-0)), bringing self-hosted Nostr and Blossom site delivery under user domains.

### OpenCode Marmot {#opencode-marmot}

The [OpenCode Marmot](https://github.com/hzrd149/opencode-marmot) plugin for connecting agent sessions published its [initial npm package](https://registry.npmjs.org/opencode-marmot/0.1.0) for OpenCode V2. [Version 0.2.0](https://registry.npmjs.org/opencode-marmot/0.2.0) bundles the Marmot CLI and links an active session to a phone identity by npub or NIP-05 address.

### Worms adds in-game Nostr accounts and NIP-44 for NWC {#negr087-worms}

The Android game's [v1.0.14](https://github.com/Negr087/worms/releases/tag/v1.0.14), [v1.0.17](https://github.com/Negr087/worms/releases/tag/v1.0.17) and [v1.0.18](https://github.com/Negr087/worms/releases/tag/v1.0.18) releases add built-in Nostr account creation with export and import. Its NWC connection now [negotiates NIP-44](https://njump.me/nevent1qqsydwaanq0md3he9agvpqp5sj93e2refkrk7x999g88hgmhsvhcu6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszp55czrt2t7ftq3dduqhthtwfqdkhg8xxs6cqg9wy9dprdlj26tcw3lc00) when the wallet supports it and keeps a legacy fallback. The game also fetches missed turns after reconnecting to relays.

### PhantomChat streams agent progress as encrypted ephemeral events {#phantomyard-phantombot}

Across the [v1.1.534 prerelease](https://github.com/phantomyard/phantombot/releases/tag/v1.1.534) and the [v1.1.535](https://github.com/phantomyard/phantombot/releases/tag/v1.1.535) and [v1.1.536](https://github.com/phantomyard/phantombot/releases/tag/v1.1.536), the PhantomChat agent chat client groups tool progress and decisions for trusted replies into one expandable bubble. The updates go to each reader as NIP-44-encrypted ephemeral kind 20002 events when all human readers advertise activity:1. The merges add the [activity bubble](https://github.com/phantomyard/phantombot/pull/837) and improve [step descriptions](https://github.com/phantomyard/phantombot/pull/838) [across agent harnesses](https://github.com/phantomyard/phantombot/pull/839).

### Ona shows how long public relays retain encrypted mail {#galetaire-ona}

The Nostr mail client Ona records which encrypted inbox envelopes each public relay holds in [Windows 0.1.14](https://github.com/galetaire/ona/releases/tag/windows-v0.1.14) and [Android 0.1.58](https://github.com/galetaire/ona/releases/tag/android-v0.1.58). It reports the oldest known message and flags envelopes that have disappeared since an earlier check. Before interpreting a truncated listing, Ona queries older IDs directly ([b73dcf5](https://github.com/galetaire/ona/commit/b73dcf566d253c903a588a21d1914fb86e2ea316)).

### lava89 releases live event and calendar sources {#lkjsxc-lava89}

The Nostr client lava89 [v0.4.196](https://github.com/lkjsxc/lava89/releases/tag/v0.4.196) adds separate [NIP-53](/en/topics/nip-53/) stream and chat views, a NIP-52 events and RSVP directory and a [NIP-58](/en/topics/nip-58/) badge source checked against each issuer ([a36a733](https://github.com/lkjsxc/lava89/commit/a36a7331d10df762ffce69e8c00830e7a3a08f92), [b7cafd3](https://github.com/lkjsxc/lava89/commit/b7cafd37ff03f67f8bbedcab4144abc9ffb6a398), [72d4d82](https://github.com/lkjsxc/lava89/commit/72d4d8272655dccf421f1bae18ba50802ab7261a)). [v0.4.201](https://github.com/lkjsxc/lava89/releases/tag/v0.4.201) reads follow and mute lists back from the account’s write relays before editing them ([80a5ef0](https://github.com/lkjsxc/lava89/commit/80a5ef0676f60d91770bb19d6e5c1ec1c1e863cc)). [lava89lib 0.2.1](https://github.com/lkjsxc/lava89/releases/tag/lava89lib-v0.2.1), also [published on npm](https://www.npmjs.com/package/lava89lib), reuses a replay only when it matches exactly and adapts subscription batching and backoff.

### Haps opens published games at a verified manifest {#mmalmi-haps}

The Haps client for publishing and installing Hashtree packages now pins Iris Games play links to a Hashtree file manifest in its source. Verified releases open by manifest and listings open by publisher. Another change checks the previous signed listing head before updating it ([v0.1.36](https://github.com/mmalmi/haps/releases/tag/v0.1.36), [2285763](https://github.com/mmalmi/haps/commit/22857639e280637d9b09c4045ff6b72d91919a5b), [46b1fa1](https://github.com/mmalmi/haps/commit/46b1fa1d64c0b706e453c27195e1eea5898f83c0), [7b82995](https://github.com/mmalmi/haps/commit/7b829951229418eff49ce4b8a60404e11195e6d0)).

### nostr-social-graph makes deep follows crawlable again {#mmalmi-nostr-social-graph}

The Nostr follow-graph library’s [v4.4.1](https://github.com/mmalmi/nostr-social-graph/releases/tag/v4.4.1) release separates BFS follow distances from ranking. [v4.4.2](https://github.com/mmalmi/nostr-social-graph/releases/tag/v4.4.2) turns on a softer admission rule based on personalized PageRank that is fair across the root's follows, and removes the hard four-hop crawl cap. A later [source commit](https://github.com/mmalmi/nostr-social-graph/commit/5ea8f6939625187a7bd659e8e8f6cfbae1baa940) adds a separate multi-admin Nostr group model with private epoch grants in Rust and TypeScript.

### Peridot identifies stale remote requests and NIP-44 counterparties {#nogringo-peridot}

The Android Nostr signer’s [Peridot 1.9.0](https://github.com/nogringo/peridot/releases/tag/v1.9.0) release marks requests from other devices as expired after five minutes and adds a way to reject them in bulk. The Android [release event](https://njump.me/nevent1qqst8g43m2h34tj6tnmqr2tgsh8u5cn45mhfe7a5jjl266kapjg8sqsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsty2cxkpgl653jje4fx39xxnv4ds7uxwnltmxu4k0dz8wugys20usyn07y0) also lists the NIP-44 counterparty on approval requests ([4a55396](https://github.com/nogringo/peridot/commit/4a553966d7d7be897381ed2d163bf4d7cbb5c3b4)).

### Certified Handmade publishes signed provenance attestations over NIP-07 {#cert0handmade-certified-handmade-provenance}

The provenance tool’s [v1.10.0](https://github.com/cert0handmade/certified-handmade-provenance/releases/tag/v1.10.0) release uses NIP-07 to sign and publish Nostr attestations for timestamped provenance proofs ([458cd59](https://github.com/cert0handmade/certified-handmade-provenance/commit/458cd59061b32de267f7d6d449c40c9bebef6982)).

### Bray protects replaceable lists during relay timeouts {#forgesworn-bray}

The Nostr MCP server’s [Bray 3.15.8](https://github.com/forgesworn/bray/releases/tag/v3.15.8) release stops read-modify-write updates to replaceable Nostr lists when it cannot read the existing list. Relay-set now reports a publish only after a relay accepts it ([#191](https://github.com/forgesworn/bray/pull/191)).

### Avestruz shows linked and recommended Nostr apps {#glima-avestruz}

[Avestruz 0.1.7](https://github.com/glima/avestruz/releases/tag/v0.1.7), a client for the COSMIC desktop, shows linked Nostr apps as cards and lists the apps a profile recommends ([7a4f1d3](https://github.com/glima/avestruz/commit/7a4f1d30893d3583ab69468003216f8727cc63b2), [00346c3](https://github.com/glima/avestruz/commit/00346c33de15cf1cb44f2750b3a6d54912757258)).

### Satori keeps only the latest edited articles and extends word mutes {#letdown2491-satori-android}

The Android Nostr client’s [Satori 1.7.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.7.0) release keeps only the newest version of each edited article in feeds. It also applies word mutes when browsing a single relay. [Version 1.6.1](https://github.com/Letdown2491/satori-android/releases/tag/v1.6.1) adds validated Scruple payment targets on profiles.

### Cladonia brings hosting notifications to macOS {#nogringo-cladonia-app}

[Cladonia 0.8.0](https://github.com/nogringo/cladonia-app/releases/tag/v0.8.0) brings its Nostr hosting notifications to macOS for the first time. According to the release notes, the macOS build is a signed, notarized disk image that needs macOS 12 or later.

### Nostr Radio Kit moves its device key into Android Keystore storage {#smartalb-nostr-radio-kit}

The Android radio-control app’s [Nostr Radio Kit 1.3.4](https://github.com/SmartALB/nostr-radio-kit/releases/tag/v1.3.4) release moves each device's signing key into encrypted storage backed by Android Keystore. Upgrades keep the existing public key, so NIP-17 radio controls continue working after the update with no reauthorization step.

### iris-kit shares polls, reports, articles and a Cashu wallet bridge {#mmalmi-iris-kit}

The shared Iris app runtime iris-kit adds support across releases [v0.2.39](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.39), [v0.2.42](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.42), [v0.2.43](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.43), [v0.2.46](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.46) and [v0.2.48](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.48) for [NIP-88](/en/topics/nip-88/) polls, [NIP-56](/en/topics/nip-56/) reports and [NIP-23](/en/topics/nip-23/) articles. They also add a shared Cashu wallet bridge that enforces per-app access and origin. The Nostr adapter handles incomplete relay-free history and still reports real fetch errors. [v0.2.49](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.49) adds shared [NIP-57](/en/topics/nip-57/) zap and LNURL tipping components and receipts.

### Farlo tightens post-quantum enforcement and Nostr event handling {#mohamd420-farlo-messenger}

The post-quantum messenger’s [Farlo 6.1.1](https://github.com/mohamd420/farlo-messenger/releases/tag/v6.1.1) release applies strict post-quantum settings to incoming classical messages. It also rate-limits Nostr events before verifying their signatures. [Version 6.1.0](https://github.com/mohamd420/farlo-messenger/releases/tag/v6.1.0) tightens how protocol-control messages and relay keep-alives are handled.

### Allod 0.5.0 {#allod}

[Allod 0.5.0](https://njump.me/nevent1qqszurd0e05mvvnf6gp05ygfkcw5xlan5q6vu62dtaapt2huvk79w7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsdknewmny4wz5m4dl7y77cmftcteja8dnuszvt0zzj5ajxldf8zfsmx898c) adds a Linux desktop app to the NWC wallet. The app is listed as .deb and AppImage packages and updates itself from signed releases. An unreachable relay no longer holds up every payment and refresh.

### CustID 1.2.0 {#custid}

The Android identity and signing app’s signed release [CustID 1.2.0](https://njump.me/nevent1qqsz57wu9g40rlsvcfnlfgj0hch50tekjwk48xm4ylvqquz5mszur0gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgst4xzdkg809agzwcy2qus0grfluve0kcwypd0dvre3dw3qgzqnr6gqyqaqr) adds an opt-in setting that routes the app's connections through Orbot or a compatible Tor SOCKS5 proxy, with no direct fallback. Users can also stop background relay listening for an identity and still use remote signing while that identity is open.

### BudaBit 0.1.14 {#budabit-mobile}

The Android Nostr communities client BudaBit now publishes new snippets as its app-specific kind 1623 and displays kind 1337 [NIP-C0 code snippets](/en/topics/nip-c0/) in read-only mode ([0.1.13](https://njump.me/nevent1qqst7c2ll0n8xku805c23kulu2h0tvhedg8tpqmhs5n6gave58z8gdcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsq4rkt5jrgcylpapxvtj6ccqkpl5ygpk095fd9q58wj6kc59nd0jqvk64h0)). Signed [0.1.14](https://njump.me/nevent1qqstwnpeafnajyvsqn2m7mzx5fqu0ltsrltj9h536lfeqvh0cmcezssprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsq4rkt5jrgcylpapxvtj6ccqkpl5ygpk095fd9q58wj6kc59nd0jqx88ppd) fixes relay-side application approval and lets moderators edit the current application form in place.

### Fire Wisp 1.3.14 {#mptfire-wisp}

The Android client [Fire Wisp 1.3.14](https://github.com/mptfire/wisp/releases/tag/v1.3.14) fixes how uploads and the gallery format the server domain for [BUD-11 Blossom authorization](/en/topics/bud-11/) and retries Primal's alternate endpoint. The earlier [1.3.13](https://github.com/mptfire/wisp/releases/tag/v1.3.13) tag preserves explicit [NIP-42](/en/topics/nip-42/) relay denials through reconnects and restarts.

### Staircase 0.1.58 {#opensauce-staircase}

Staircase, a Cordn messaging client, adds optional presence and typing with a compatible coordinator in signed [version 0.1.58](https://njump.me/nevent1qqspy8266t8t0h0cteeqmsc5za54hh8tw45s203pm76gclsc8nq36nsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs8eseg5zxak2hal8umuaa7laxgxjyll9uhyxp86c522shn9gj8crshnsypc). Signed [0.1.56](https://njump.me/nevent1qqspk54urcxkxcyst5l77pgklnqmk7yphlnv59xjhtham762c4vt78sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs8eseg5zxak2hal8umuaa7laxgxjyll9uhyxp86c522shn9gj8crs4h4ak3) [keeps membership repair active across coordinator delays](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.56) and shows which coordinators are available to Chat.

### T-Post 0.8.15 {#toddsmith456-t-post}

The Android Nostr client’s signed release [T-Post 0.8.15](https://njump.me/nevent1qqs8tu383ryl08mar36azqcrgy5xk972ely3fq5qu9jd5jc6m0a5vusprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsgu837lmm9pxu7l3znmq6ep9qtdej4wvratzuf6hms7nu9glxxuzg6327h6) can manage [NIP-65](/en/topics/nip-65/) write relays and upload to servers on the account's optional BUD-03 Blossom server list. It also marks bridged posts and profiles with [NIP-48](/en/topics/nip-48/) proxy tags.

### OUTKAST 2.11.0 {#lwb89dev-outkast}

The Android Nostr client OUTKAST has removed raw nsec sign-in and new account creation ([2.10.0](https://github.com/Lwb89dev/outkast/releases/tag/v2.10.0), [2.10.1](https://github.com/Lwb89dev/outkast/releases/tag/v2.10.1)). Amber and NIP-46 bunker sign-in remain available alongside read-only npub access. Tagged release [2.11.0](https://github.com/Lwb89dev/outkast/releases/tag/v2.11.0) adds notification controls and a background relay listener.

### Mostro v2.1.4 {#mostrop2p-app}

The Mostro trading client's [v2.1.4](https://github.com/MostroP2P/app/releases/tag/v2.1.4) release walks users through moving their accounts off the old web address. It also opens deep links for trusted Mostro nodes and explains an NWC payment failure before offering a manual QR ([#950](https://github.com/MostroP2P/app/pull/950), [#968](https://github.com/MostroP2P/app/pull/968)). The [release event](https://njump.me/nevent1qqs8raarjm696s3vuur7833xx7el9du6pugac74pfyf55wjew2rfdzgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsdhc93hmggz4r4q8ddlc05pk5w58reagszzsw59k9dw3hslt9r4xs6ewz5p) lists Android, Windows and Linux builds.

### Ambulando 0.9.156 and 0.9.164 {#humansinstitute-ambulando-android}

The Android workspace client’s signed release [Ambulando 0.9.156](https://njump.me/nevent1qqsdap75yzkc2uhkdqaglnspjjzdjwrch7vpvtkeu8hkqzqu3hd4zqqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfgg2lg25kxdwg0l9eazq6pwak9wd8j4geuyyu7hua9mmpw6qlvgsgpn8mk) shows operators how people, agents and groups have access to a channel before they edit its grants. The review flags incomplete access paths. [Version 0.9.164](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.164) lets users create scheduled multi-step agent Routines on Android. A separate reviewer in the channel approves each version before a channel custodian assigns it to a Mac that runs it.

### Canopy 0.4.2 {#canopy}

The Android Nostr client’s [Canopy 0.4.2](https://github.com/humansinstitute/canopy/releases/tag/v0.4.2) release supports custom-domain Lightning addresses that map to an Alby username. It also checks the invoice against the signed zap request. The release also has a matching [signed event](https://njump.me/nevent1qqspppc43lmnrhnc7ae8v030p5s64v5ederjdqt4gslw7qww42ynlrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsfgg2lg25kxdwg0l9eazq6pwak9wd8j4geuyyu7hua9mmpw6qlvgsnlnfsx).

### BitNotes 0.2.2 {#bitnotes}

The Android Cashu wallet’s signed release [BitNotes 0.2.2](https://njump.me/nevent1qqsgrweme04kstqr5frdlgkpw7vkuzh03wng5ppsra5uxylxrtv044sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgswrwxzg5jfzcm64w5vlrpuz7calkg82a3qnfurjnlvq7l4uxcw74g6wcmtv) can back up identity, relay lists, active mints and contacts to Nostr relays. The backup is encrypted with a recovery phrase. Users can preview it first or opt out.

### Bey Wallet 0.3.0 {#bey-wallet}

The Android Cashu wallet’s signed release [Bey Wallet 0.3.0](https://njump.me/nevent1qqspwa8s2ckx42d0tgquvdqqx0pljeq54vu6kvw70f7fzn5y6q3tsxcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgspvc4u9gcjqgdgjufek8m8stgtyvl5denmacrjq58k9q8kck47x8qhu34ld) lets users look up contacts by NIP-05 address or public key. Users can then send Cashu to those contacts through encrypted conversations.

### Satori Desktop {#letdown2491-satori-desktop}

The desktop Nostr client’s [Satori Desktop v0.19.1](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.19.1) release reconnects to relays and retries pending posts after waking or changing networks. It also restores signer and wallet connections.

### LNbits Nostr Tipbot {#lnbits-nostr-tipbot}

The [LNbits Nostr Tipbot v0.5.0 release](https://github.com/lnbits/nostr-tipbot/releases/tag/v0.5.0) ships the first installable ZIP for the Rust WASM extension and includes a checksum. The extension supports bot instances for tipping and receiving Lightning payments in Nostr conversations, with keys and state scoped to each installation.

### Kinko 0.5.0 {#gitraijin-kinko}

[Kinko 0.5.0](https://github.com/gitraijin/Kinko/releases/tag/v0.5.0), published December 16 as an Android APK, adds a wallet vault and `pay_invoice` provider so apps can ask the signer to pay invoices through a configured NWC connection ([8c83774](https://github.com/gitraijin/Kinko/commit/8c8377413f3ad6a4ec2ebcbf742a14e052d91318), [ecc50d6](https://github.com/gitraijin/Kinko/commit/ecc50d6e6fcea54d3f9e90955c0ca535c605394a)). The release also includes the changes from source labeled 0.4.2, which add [NIP-06](/en/topics/nip-06/) recovery words and restrict NIP-42 relay authentication to accounts that use that relay ([0ff7d75](https://github.com/gitraijin/Kinko/commit/0ff7d75d28041b26f8e52d19a459c80cb972aed3), [f6ff506](https://github.com/gitraijin/Kinko/commit/f6ff50650b782b1e2b0d73cec9f6c4a4db4026a3)).

## In Development

### Myco {#origami74-myco}

The Myco applet host’s [v0.14.1 release](https://github.com/Origami74/myco/releases/tag/v0.14.1) encrypts every outbound [ContextVM](/en/topics/contextvm/) request and [keeps event lookups consistent when a full cache declines to prune](https://github.com/Origami74/myco/pull/205). Plaintext-only servers become unreachable. A later source change [restricts Blossom object names to SHA-256 digests](https://github.com/Origami74/myco/pull/208).

### Amethyst {#vitorpamplona-amethyst}

The Android Nostr client Amethyst’s merged source [lists announced DVMs seen answering in the past hour](https://github.com/vitorpamplona/amethyst/pull/5098), including those without a separate heartbeat. It [caps reply, reaction and zap watchers at two filter sets per relay](https://github.com/vitorpamplona/amethyst/pull/5097) and [identifies media by file signature](https://github.com/vitorpamplona/amethyst/pull/5122), so extensionless Blossom URLs can render. Desktop builds now [run Tor through Arti](https://github.com/vitorpamplona/amethyst/pull/5126), the library Amethyst already uses on Android, and rotate dead circuits. A shared [keyboard navigation layer](https://github.com/vitorpamplona/amethyst/pull/5127) adds J/K post-by-post reading and Ctrl+Tab between tabs.

The iOS development source adds [Namecoin and NIP-05 lookup](https://github.com/KotlinGeekDev/amethyst/commit/e1bb988adf51cb1025b435692e513e67ffe460b9) and opens nSites from [NIP-19 encoded event references](/en/topics/nip-19/) ([source commit](https://github.com/KotlinGeekDev/amethyst/commit/b11c9b8768ec182518817a179f3d11f0b081424b)).

### iLCHON {#ilchon-ilchon}
iLCHON, the private trade-matching prototype from the [Seoul hackathon roundup](/en/newsletters/2026-11-11-newsletter/), merged [PR #156](https://github.com/ilchon/ilchon/pull/156) on December 14. The change verifies signed peer relay lists and reads back contact-list backups before reporting them available. An optional encrypted file adds another restore path. A [web release candidate](https://github.com/ilchon/ilchon/pull/158) adds sats-denominated trade offers with exchange-rate freshness checks.

### nostr-push {#ikuradon-nostr-push}

The nostr-push notification gateway and SDK add optional private pubkey mutes in source, encrypted to the chosen Web Push gateway, which must read them to apply them. The SDK needs per-gateway permission before uploading. The gateway stops requesting DMs without a relay read policy, and the SDK accepts verified lists for follow filtering ([#34](https://github.com/ikuradon/nostr-push/pull/34), [#35](https://github.com/ikuradon/nostr-push/pull/35), [#27](https://github.com/ikuradon/nostr-push/pull/27), [#32](https://github.com/ikuradon/nostr-push/pull/32), [#38](https://github.com/ikuradon/nostr-push/pull/38)).

### Grimoire {#purrgrammer-grimoire}

Merged source for the Nostr client Grimoire treats an empty EOSE after an unanswered NIP-42 challenge as authentication-required and tries the NIP-17 history query again. Experimental Concord communities gain role mentions, participation exit and reader-side call moderation. Grimoire rereads same-epoch rotation siblings to converge on intended base keys ([#502](https://github.com/purrgrammer/grimoire/pull/502), [#509](https://github.com/purrgrammer/grimoire/pull/509), [#532](https://github.com/purrgrammer/grimoire/pull/532), [#527](https://github.com/purrgrammer/grimoire/pull/527), [#525](https://github.com/purrgrammer/grimoire/pull/525), [#524](https://github.com/purrgrammer/grimoire/pull/524), [#523](https://github.com/purrgrammer/grimoire/pull/523)).

### Nostur {#nostur-com-nostur-ios-public}

Merged source for the iOS Nostr client Nostur keeps the original signed NIP-17 message for each relay and resends it after a dropped socket or missing OK. It stops once acknowledged or at a bound of five attempts or 60 seconds ([#93](https://github.com/nostur-com/nostur-ios-public/pull/93)).

### White Noise {#marmot-protocol-whitenoise-android}

The Android development branch of the encrypted Marmot messenger White Noise [keeps message recovery visible](https://github.com/marmot-protocol/whitenoise-android/pull/5301) after the chat list reconnects, [binds NIP-55 signers per account](https://github.com/marmot-protocol/whitenoise-android/pull/5060) and [strips outgoing voice metadata](https://github.com/marmot-protocol/whitenoise-android/pull/5155). It [adopts MarmotKit 0.24.0-rc.1](https://github.com/marmot-protocol/whitenoise-android/pull/5278), then [moves to 0.24.0-rc.2](https://github.com/marmot-protocol/whitenoise-android/pull/5382), displays [NIP-84](/en/topics/nip-84/) highlights ([PR #5240](https://github.com/marmot-protocol/whitenoise-android/pull/5240)), checks [signer ownership](https://github.com/marmot-protocol/whitenoise-android/pull/5007) and warns about [lookalike names](https://github.com/marmot-protocol/whitenoise-android/pull/5180), [private keys in messages](https://github.com/marmot-protocol/whitenoise-android/pull/5137) and [unsafe sign-in links](https://github.com/marmot-protocol/whitenoise-android/pull/5145). It restricts [fetches for untrusted or blocked content](https://github.com/marmot-protocol/whitenoise-android/pull/5108) and [media from pending invites](https://github.com/marmot-protocol/whitenoise-android/pull/5006). In iOS development, [Lockdown Mode and MarmotKit 0.24.0-rc.2](https://github.com/marmot-protocol/whitenoise-ios/pull/1570) follow [updated multi-device APIs](https://github.com/marmot-protocol/whitenoise-ios/pull/1552), [message-content checks](https://github.com/marmot-protocol/whitenoise-ios/pull/1513) and [video parsing after a tap](https://github.com/marmot-protocol/whitenoise-ios/pull/1547). macOS development adds [NIP-46 bunker sign-in with permission review](https://github.com/marmot-protocol/whitenoise-mac/pull/1377) and [chat-upgrade and device status](https://github.com/marmot-protocol/whitenoise-mac/pull/1358). Android, iOS and macOS development builds now show whether a device has published a quantum-safe KeyPackage, list its quantum-safe and classical KeyPackage slots separately and show each chat's encryption upgrade status ([Android](https://github.com/marmot-protocol/whitenoise-android/pull/5455), [iOS](https://github.com/marmot-protocol/whitenoise-ios/pull/1571), [macOS](https://github.com/marmot-protocol/whitenoise-mac/pull/1381)). Linux source makes [link previews opt-in](https://github.com/marmot-protocol/whitenoise-linux/commit/5f62bc516d51e56aa9a75bf0a13168d3f040f2c0).

### ContextVM SDK {#contextvm-ts-sdk}

The ContextVM SDK’s master branch [keeps verified inner event IDs for the 30-minute relay reconnect window](https://github.com/ContextVM/sdk/pull/128) in a cache separate from outer gift wraps. Upgrading to [Applesauce Relay 7](https://github.com/ContextVM/sdk/pull/130) gives each relay its own subscription, so a failed connection leaves the others running.

### NoorNote {#77elements-noornote}


The NoorNote desktop client’s [signed 2.2.0 release](https://njump.me/nevent1qqsg2dqasdq7vv5cprwawygev3ru450eclzt3u9v6q05z4zmlcpvhsqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs02f70juxwyc88gfsjzjlkzt50wkjemvvrtmt7gpfnymplvh3r9msuh8efu) [makes DM mutes permanent](https://github.com/77elements/noornote/commit/a055fa3ec5bf04693730b51faed92e5aefb5027a) and [republishes relay lists with too few entries](https://github.com/77elements/noornote/commit/4f3c0bf172cb1eedc5479f66a1fcf296a3c0726e). Its new Trending sidebar uses relay data. [2.2.2](https://njump.me/nevent1qgs02f70juxwyc88gfsjzjlkzt50wkjemvvrtmt7gpfnymplvh3r9msprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsgdgr8wyvjvf88kmnu3v8drx6p0luqcm68sl3239dshm8k40n7n8qdpfxlu) caps automatic spam-mute recycling and skips mute-list sync if private entries cannot be decrypted.

### Buzz adds write-only channels and live cross-channel mentions {#block-buzz}

Buzz’s Nostr collaboration platform merged [write-only private-room integration](https://github.com/block/buzz/pull/10207) and [opt-in live mentions across eligible rooms](https://github.com/block/buzz/pull/10275). The subscription replaces polling. Further main-branch work adds [community and repository Git governance with receipts](https://github.com/block/buzz/pull/9873) and [named-group creation](https://github.com/block/buzz/pull/10277), updates [replacement metadata for archived identities](https://github.com/block/buzz/pull/9074) and [checks kind-0 matches before applying the relay limit](https://github.com/block/buzz/pull/10448). Behind a relay flag that is off by default, an agent’s [NIP-OA](/en/topics/nip-oa/) owner can now [sign kind 30181 grants](https://github.com/block/buzz/pull/10212) that give a group an `admin` or `use` role on the agent, and can later retire them. Buzz’s [NIP-AB device pairing draft](https://github.com/block/buzz/blob/80339726a008b0458268d41269b8b599b4fc93f6/docs/nips/NIP-AB.md) also gains a [payload that hands up to 10 agents to a self-hosted agent host in one pairing](https://github.com/block/buzz/pull/10399).

### Pages by Form* lets view-only collaborators follow live edits {#formstr-hq-nostr-docs}

Pages by Form*, the collaborative editor, merged a change on December 16 that lets view-only recipients follow live CRDT edits and presence without publishing anything. It also fixes shared edit links that granted only view access, and it shows signed-out visitors a sign-in prompt when signing in would let them edit ([#90](https://github.com/formstr-hq/nostr-docs/pull/90)).

### Kehto blocks network navigation before a napplet starts {#kehto-web}

Kehto’s web host implements the draft [NIP-5D](/en/topics/nip-5d/) applet format. Its main branch checks embedding policy before consent and before committing verified frame content. Native WebRTC stays isolated until the shell hands it over. Browser conformance conditions now match the runtime ([#563](https://github.com/kehto/web/pull/563)).

### Better Auth checks NIP-98 timestamps on the server {#leon-wbr-better-auth-nostr}

Source changes in Better Auth’s Nostr sign-in integration check NIP-98 token age in both directions against a 60-second window. They also raise the nostr-tools floor to 2.25. Dedicated tests pin the boundary for login and linking and cover malformed, wrong-kind and bad-signature tokens ([#93](https://github.com/leon-wbr/better-auth-nostr/pull/93), [#92](https://github.com/leon-wbr/better-auth-nostr/pull/92)).

### Mostro Core defines a payout proof for completed purchases {#mostrop2p-mostro-core}

[Mostro Core v0.18.0](https://github.com/MostroP2P/mostro-core/releases/tag/v0.18.0), the library for the Nostr trade protocol, ships a PayoutProof payload ([#197](https://github.com/MostroP2P/mostro-core/pull/197)). The payload can carry the actual paid invoice, payment preimage and amount in purchase-completed messages. Once an endpoint adopts it, the buyer can verify where a payment went. Adoption by the daemon and clients is unverified.

### Peoples.chat extends device linking across Internet relays {#peoples-chat-client}

The experimental Marmot messenger Peoples.chat switches device linking to [QR codes](https://github.com/peoples-chat/client/commit/c05d176eed799817943ebf2bf3389cd59710ec5d) in source and [selects Internet relays that accept the handover event](https://github.com/peoples-chat/client/commit/8e76e241e8bbc8b3ac18e6632c319a3e33019ff9). [An end-to-end join test](https://github.com/peoples-chat/client/commit/81085e647208834abf2c50cb7e888510c24477ac) covers both directions after key sign-in.

### rust-nostr restores Cashu and LMDB interoperability {#rust-nostr-nostr}

[NIP-60 Cashu wallet proofs](/en/topics/nip-60/) in the Rust toolkit rust-nostr now serialize with an uppercase C and still accept the earlier lowercase spelling. Other wallets and old local records can now parse them. LMDB reindexing also keeps the [NIP-09](/en/topics/nip-09/) deletion and [NIP-62](/en/topics/nip-62/) vanish trackers, so rebuilt query indexes remember blocked events ([#1538](https://github.com/nostrdevkit/nostr/pull/1538), [#1537](https://github.com/nostrdevkit/nostr/pull/1537)). Both changes merged into the main branch.

### few.chat makes privacy wipes survive interruption {#941design-few-chat}

Source changes to the private messenger few.chat let a privacy wipe survive interruption. While the wipe runs, the app rejects incoming DMs and local writes ([a466fad](https://github.com/941design/few.chat/commit/a466fad36f4e6cdb9c455950363eced85b39ac54), [eb2f12d](https://github.com/941design/few.chat/commit/eb2f12d45af0345234c4a7982baed562c4b60e6c), [80575fd](https://github.com/941design/few.chat/commit/80575fdb4695e414e9d693a9d35212c5b233f62b)).

### Jumble starts relay feeds and signing sooner {#codytseng-jumble}

On the Nostr web client Jumble’s master branch, chronological relay feeds start once one NIP-11 reply settles ordering. Account metadata and list events now apply as they arrive. Reaction and repost signing begins without waiting for interaction counts ([#936](https://github.com/CodyTseng/jumble/pull/936), [#939](https://github.com/CodyTseng/jumble/pull/939), [#938](https://github.com/CodyTseng/jumble/pull/938)). The branch also [displays and filters NIP-35 BitTorrent posts](https://github.com/CodyTseng/jumble/commit/8796280cd33cdf7246add17263dbd7a8c6782569).

### Alby Hub {#getalby-hub}

The self-hosted Lightning wallet Alby Hub’s Phoenixd adapter now [honors the expiry requested by wallet-connect clients](https://github.com/getAlby/hub/pull/2775) in NIP-47 `make_invoice` calls. The change merged into master.

### strfry {#hoytech-strfry}

An [open strfry PR](https://github.com/hoytech/strfry/pull/294) for the Nostr relay proposes storing kind-41 metadata per [NIP-28](/en/topics/nip-28/) channel as regular events. Its regression test covers one author updating two channels without losing either channel’s metadata.

### Napplets tighten NAP Upload query replies {#napplet-web}

NAP Upload query replies in the Napplets web packages must now include the info or status result payload. If a reply carries a top-level error, the shim uses that error first ([#362](https://github.com/napplet/web/pull/362)). The change fixes a wire mismatch that clients could see in sandboxed Nostr applets. It is a breaking source change.

### Primal Web restricts unsafe links and embeds {#primalhq-primal-web-app}

After a [reported web-client incident](https://github.com/PrimalHQ/primal-web-app/issues/253), Primal [restricted unsafe links and embeds and changed how it sanitizes zap messages](https://github.com/PrimalHQ/primal-web-app/commit/76562cb72400739a8782e35d582eda53771622fc). The repository records the [version change](https://github.com/PrimalHQ/primal-web-app/commit/2a5d8935abf34e8c6a8d967b1c9705288ca857c1). The public deployment status is unverified.

### Dart NDK accepts sparse NIP-47 replies and recovers ObjectBox schemas {#relaystr-ndk}

The Dart Nostr SDK now accepts NIP-47 invoice lookup replies without optional fields. It also recovers from incompatible ObjectBox schemas. The source separates Blossom and Cashu into distinct packages ([#982](https://github.com/relaystr/ndk/pull/982), [#975](https://github.com/relaystr/ndk/pull/975), [#976](https://github.com/relaystr/ndk/pull/976), [#974](https://github.com/relaystr/ndk/pull/974)).

### Matrix Nostr Appservice bridges posts from other Nostr clients {#haven-organization-matrix-appservice-nostr}

Matrix Nostr Appservice source now lets posts from other Nostr clients cross its bridges and marks them as external. It also mirrors interaction counts and can detach a Concord community or a single selected room ([78f9716](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/78f97164308b41944b7372eea6c3456c057445fd), [3f4476e](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/3f4476ecb1271f9004bf627590f4f59250dfab75), [fe5d755](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/fe5d7552c522f538b152dfb08df84513f359abb4), [6ff372f](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/6ff372fb0da0e2df5dfab494155b5077b3869ee2), [7e21b5e](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/7e21b5ed83b7136844318024f34c493c19b04a90)).

### nostr-tools tightens NIP-39 GitHub proof checks {#nbd-wtf-nostr-tools}

On master, the NIP-39 GitHub proof validator in the JavaScript toolkit nostr-tools now accepts a gist that contains the full valid npub, matching the spec's example. It also constrains username and gist-identifier inputs ([#608](https://github.com/nbd-wtf/nostr-tools/pull/608)). Valid proofs with extra text now pass, and a proof can no longer be bound to another account.

### Shopstr hides listings from search and protects escrow identities {#shopstr-eng-shopstr}

The Nostr marketplace Shopstr’s main branch keeps a seller's hidden Nostr listings out of browser and [MCP](/en/topics/mcp/) search. It also protects buyer and seller identity in escrow registration. Related source avoids leaking a shipping address for items that are not shipped and keeps cached orders when relay sync is incomplete ([#884](https://github.com/shopstr-eng/shopstr/pull/884), [#904](https://github.com/shopstr-eng/shopstr/pull/904), [#856](https://github.com/shopstr-eng/shopstr/pull/856), [#879](https://github.com/shopstr-eng/shopstr/pull/879), [#826](https://github.com/shopstr-eng/shopstr/pull/826)). Hidden listings remain on public relays.

### Groundhog {#chebizarro-nostrc}

In source, the Groundhog Nostr client for groups and communities adds [Buzz workspace admission](https://github.com/chebizarro/nostrc/commit/28081704b3fa4a9f94d563e1ce944c3cb0fa3f8d) for managed [NIP-29](/en/topics/nip-29/) rooms, [workspace DMs](https://github.com/chebizarro/nostrc/commit/a72661cfb5c3dd3f51bcae777bdac42d95d5ef77), and controls for [channels](https://github.com/chebizarro/nostrc/commit/6a29bb158c304303e29b690d6e955e94c56f96fb) and [communities](https://github.com/chebizarro/nostrc/commit/61944d669253183a08a19f3078a1a38ee8a2bbcd). Separate fixes let [managed reads](https://github.com/chebizarro/nostrc/commit/186ee2478856e81bef72c490f39beea08ec834cb) and [forum history](https://github.com/chebizarro/nostrc/commit/c3bcd3db03ff2645399f4683048a16fbb6c99f24) complete after NIP-42 authentication.

### Iris Market {#irislib-iris-market}

The Nostr marketplace client Iris Market now groups variations of [NIP-99](/en/topics/nip-99/) listings in [its native code](https://github.com/irislib/iris-market/commit/1fbe648f2f5a06b8663833048922daee0c6ddc0c) and [on the web](https://github.com/irislib/iris-market/commit/c50dd00674ffcb16125b771fa7de7f71e7607f46). Another source change [reuses the public outbox pool](https://github.com/irislib/iris-market/commit/02cae0d2b2065f6bf25477c81b46d972cf548ab9) and ends idle polling.

### Nosnya {#kojira-nosnya}

The iOS Nostr client Nosnya’s source [uses NIP-65 relay lists when publishing posts and chat](https://github.com/kojira/nosnya/pull/91), [syncs encrypted mute lists](https://github.com/kojira/nosnya/pull/87), adds [NIP-02](/en/topics/nip-02/) petnames and follow-list refresh ([PR #122](https://github.com/kojira/nosnya/pull/122)) and [lets users choose which notifications to receive](https://github.com/kojira/nosnya/pull/92). A separate merge [adds the Japanese community’s draft song format](https://github.com/kojira/nosnya/pull/127). The source can also [read and publish timed lyrics](https://github.com/kojira/nosnya/pull/136) and [apply and display content warnings](https://github.com/kojira/nosnya/pull/131).

### ehagaki {#lokuyow-ehagaki}

The Nostr client ehagaki’s main branch can [compose NIP-88 polls](https://github.com/Lokuyow/ehagaki/pull/684), [preview them in the editor](https://github.com/Lokuyow/ehagaki/pull/685) and [display them in shared post previews](https://github.com/Lokuyow/ehagaki/pull/687). Users with a signing account can [place or replace a vote](https://github.com/Lokuyow/ehagaki/pull/688) before the deadline. A [session cache](https://github.com/Lokuyow/ehagaki/pull/681) avoids verifying identical signed events again when multiple relays return them.

### Haven {#mehmetefeumit-haven-app}

The private location-sharing app Haven’s main branch [splits and retries catch-up requests](https://github.com/mehmetefeumit/Haven-App/pull/121) when a relay may have capped its answer. It can [resume authorized sharing in the background](https://github.com/mehmetefeumit/Haven-App/pull/134) and remembers when the user stops it. Profile removal [keeps a blank replacement profile](https://github.com/mehmetefeumit/Haven-App/pull/149) on relays that honor NIP-09 deletion by address.

### Fire Wisp Web {#mptfire-firewisp-web}

The Nostr web client Fire Wisp’s source adds NIP-88 kind 1068 polls. Separate commits tighten NIP-29 moderation and exclusive DM relay mode, validate payment and media handling and strengthen Blossom file binding. Commits: [1fba0f9](https://github.com/mptfire/firewisp-web/commit/1fba0f9a8abba4a68af910695f6be347d1a51061), [08c044a](https://github.com/mptfire/firewisp-web/commit/08c044a1eade519a0414574b7e0b472aaf901abf), [d2ab0bf](https://github.com/mptfire/firewisp-web/commit/d2ab0bf11eb95fbdb1269300636d7a4f1bdd3409), [e5bc36a](https://github.com/mptfire/firewisp-web/commit/e5bc36a31acae2da7e2f36c499ad1d89903286ab).

### Zap Cooking {#zapcooking-frontend}

The Nostr recipes app Zap Cooking’s main branch [offers a zap to a note’s author](https://github.com/zapcooking/frontend/pull/1056) when a Lightning invoice in the note has expired or was definitively paid. It keeps the existing payment state when settlement is uncertain. Notifications gain [relay-backed activity charts and a reactions view](https://github.com/zapcooking/frontend/pull/1074).

### Bigbrotr {#bigbrotr-bigbrotr}

The Nostr relay archive and index Bigbrotr’s default `dev` branch [integrates the relay archive collector](https://github.com/BigBrotr/bigbrotr/pull/1156), sizes [NIP-77 relay reconciliation](/en/topics/nip-77/) windows using relay counts ([PR #1321](https://github.com/BigBrotr/bigbrotr/pull/1321)) and [recovers the live gap after restart](https://github.com/BigBrotr/bigbrotr/pull/1264). A [staging deployment](https://github.com/BigBrotr/bigbrotr/pull/1373) configures the history collector for 200 relays.

### buzz-vizz {#block-buzz-vizz}

The Buzz relay activity viewer adds [small-multiple charts with export](https://github.com/block/buzz-vizz/pull/8) and a [five-minute heatmap](https://github.com/block/buzz-vizz/pull/12) for days with detailed data. Both changes merged into main.

### Formstr {#formstr-hq-nostr-forms}

Formstr's SDK source can fetch Nostr form responses by address, keep repeat submissions and decrypt the entries the caller's form key opens ([#521](https://github.com/formstr-hq/nostr-forms/pull/521)). Encrypted entries it cannot read stay visible with a null response field.

### Applesauce {#hzrd149-applesauce}

The Applesauce TypeScript library implements a compatibility path in its source for draft [NIP-91](/en/topics/nip-91/) AND filters ([#127](https://github.com/hzrd149/applesauce/pull/127)). It sends ordinary tag filters for AND requirements and checks results locally, so it can enforce all requested tags through relays that lack native AND support.

### Gittr {#arbadacarbayk-gittr}

The Gittr repository browser now looks for [NIP-34](/en/topics/nip-34/) repository announcements on the profile owner's relay, so a repository missing from Gittr's own relay can still appear. The change is in [the default branch](https://github.com/arbadacarbaYK/gittr/commit/146d02c5a7fdd874f4d9299ba433f88d2f3416bc).

### nostr-bunker-relay {#nogringo-nostr-bunker-relay}

The dedicated NIP-46 relay removes persistent LMDB storage and holds signing traffic in memory. It adds more precise rate-limit notices and covers replay handling after expiry. Commits: [da67b34](https://github.com/nogringo/nostr-bunker-relay/commit/da67b348543380c96bc5823a1a436459ff94106c), [28c27bb](https://github.com/nogringo/nostr-bunker-relay/commit/28c27bb2f4b8fb8b8c1dff12197e5912d26bccdd), [a546ce1](https://github.com/nogringo/nostr-bunker-relay/commit/a546ce1d5c510a50883109974622ed14fbdd8995).

### Mosaico {#pablof7z-mosaico}

The agent coordination tool Mosaico now [preserves relay-reported NIP-29 administrator roles](https://github.com/pablof7z/mosaico/pull/863) across daemons sharing a Croissant group. Its master branch [uses the relay’s state for membership](https://github.com/pablof7z/mosaico/pull/866) and requires an empty response before removing cached groups. Another merge [repairs a readiness lock](https://github.com/pablof7z/mosaico/pull/869).

### Safebox Acorn {#trbouma-safebox-acorn}

In source, Safebox Acorn’s Python toolkit discovers home-relay policy and authenticates with NIP-42 for protected personal records. It also adds disposable record lifecycle checks. Commits: [95341ed](https://github.com/trbouma/safebox-acorn/commit/95341ed6d450eb9a187be0c7bef5ba0e9e442b92), [872af9f](https://github.com/trbouma/safebox-acorn/commit/872af9f5288fdb9391619f87ba736d5901611c15), [a1a0d7a](https://github.com/trbouma/safebox-acorn/commit/a1a0d7af528f06f98b95d2f095884cab5b6e2f2f).

### BitOS {#bitos}

The local-first Nostr social client BitOS merged NIP-07 browser signer and NIP-46 remote signer login in its default branch ([commit](https://github.com/bitoslabs/bitos-nostr/commit/35abcfae14e158730fdd76cd1307739565571217)). The [v0.7.2 release](https://github.com/bitoslabs/bitos-nostr/releases/tag/v0.7.2) documents payment changes.

### CDK decodes relay-less NUT-26 targets as npub {#cashubtc-cdk}

The Cashu Development Kit’s main branch now decodes NUT-26 Nostr payment targets as an npub when they carry no relay tags ([PR #3104](https://github.com/cashubtc/cdk/pull/3104)).

### NostrKey relay forwards transient events to live subscribers {#humanjavaenterprises-nostrkey-server-relay-source-code}

[PR #1](https://github.com/HumanjavaEnterprises/nostrkey.server.relay.source-code/pull/1) lets a self-hosted NostrKey relay forward selected events to live subscribers with no AUTH step. These include DVM jobs, live-chat messages and zap receipts. The relay checks their shapes, rate-limits these transient kinds and keeps them out of storage.

### Wubl adds authoring tools and a desktop preview for music applets {#sandwichfarm-wubl}

The Wubl music workstation’s main branch adds [authoring tools](https://github.com/sandwichfarm/wubl/pull/24) for sandboxed music applets, [package release workflows](https://github.com/sandwichfarm/wubl/pull/36) and a [desktop preview](https://github.com/sandwichfarm/wubl/pull/22) for Linux, macOS and Windows. Wubl began tagging releases on December 15 with [v0.3.0](https://github.com/sandwichfarm/wubl/releases/tag/v0.3.0). Each release attaches desktop builds for macOS, Windows and Linux, not yet signed or notarized, and publishes the SDK and protocol packages to JSR and npm.

### Payrelay lets members choose which follows they sponsor {#giszmo-payrelay}

The paid Nostr relay Payrelay’s source lets members sponsor selected keys they follow. Its trust job subscribes to follow lists so each update can arrive without a full refresh ([eee3717](https://github.com/Giszmo/payrelay/commit/eee37174fdda486eff70330fec0d4cbe8ba7f6b3), [44eb024](https://github.com/Giszmo/payrelay/commit/44eb024b33261cbcafb3840f256be0174b48f8a8), [face05f](https://github.com/Giszmo/payrelay/commit/face05fb52d013e4bede3e5e267032190e0aa48e)).

### Plebeian Signer displays alerts from paired nodes {#plebeianapp-plebeian-signer-v3}

Plebeian Signer source adds alerts from signed nodes inside the browser extension ([31d2006](https://github.com/PlebeianApp/plebeian-signer-v3/commit/31d2006515c8d721317745e020b0979fd291d1a2)). Each alert event is matched to the pubkey of an existing paired node. A matching resolution event then closes earlier alerts for that node.

### Nostter follows relay hints when opening event links {#snowcait-nostter}

If a post is missing from the default relays and cache, the Nostter web client’s post detail view now subscribes to the nevent's relay hints after server-side filtering. Search results also fill the detail cache, so a post already retrieved opens with no extra relay fetch ([#2907](https://github.com/SnowCait/nostter/pull/2907), [#2902](https://github.com/SnowCait/nostter/pull/2902)).

### Kernlize web shell enforces the host frame policy {#kernlize-web}

Kernlize’s web code [upgrades its Kehto shell and applies the host’s frame policy](https://github.com/kernlize/web/pull/194) to embedded applets.

### Nostr Spring Boot Starter hardens relay connections {#theborakompanioni-nostr-spring-boot-starter}

The JVM Nostr client now exposes relay replies and handles subscriber backpressure. It can reopen subscriptions after a reconnect and fails a pending AUTH if its original connection drops. New client-builder options control retries and the connection lifecycle ([#272](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/272), [#270](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/270), [#269](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/269)).

### Napplet Soy normalizes relay URLs before matching results {#zeschlauskwab-napplet-soy}

Napplet Soy normalizes relay URLs before it matches incoming query and subscription results. The default relay policy now keeps responses that it previously dropped over trailing-slash differences. Source also shows which runtime capabilities a napplet needs or can use ([#88](https://github.com/soytec/napplet-soy/pull/88), [#86](https://github.com/soytec/napplet-soy/pull/86)).

### Getupcha lists public audio and video rooms {#kojira-getupcha}

Getupcha source can now publish optional public room listings as kind 31333 addressable events with [NIP-40](/en/topics/nip-40/) expiry. Rooms are still private by default. Listeners can find and join a public audio or video room without signing in ([09e34a2](https://github.com/kojira/getupcha/commit/09e34a2042a09da4b5fd60b93a634e27b16ebbf5), [c173021](https://github.com/kojira/getupcha/commit/c1730217f1c8eabb17d3002637e69413530b4219), [026b324](https://github.com/kojira/getupcha/commit/026b324d17726ed4f81d83dd25bbdcf0bab24503)).

### Granary hashes NIP-01 event IDs over compact JSON {#snarfed-granary}

In source, Granary’s social-web conversion library now serializes the [NIP-01](/en/topics/nip-01/) event-ID input as compact JSON, whichever JSON module is installed ([60b8960](https://github.com/snarfed/granary/commit/60b8960b82fcec6556517432e11ba953edad67a5)).

### NostrPC {#nostrpc}

[NostrPC](https://github.com/Mnpezz/NostrPC/commit/28934f2df17a0921c54fd86482e9a34301f84607) is an alpha prototype of a desktop that runs in the browser. It uses Nostr to sync its filesystem hierarchy and Blossom to store encrypted content.

### Freedom Builders {#freedom-builders}

The Freedom Builders Android agent pairs with the desktop Coordinator by nprofile or npub, as of development build [0.6.300](https://njump.me/nevent1qqs2l6hjnvd28lwsq6sfludegxlydv0j86jawc2ttgdc6xr5e5w56dgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsdqnk0xw3s8fvc2t7mdq0d3dqjyqd6shvdyxv6a3eukcngr4324yqyas6g5). In the signed [0.6.301](https://njump.me/nevent1qqs02dfu08qppa2x2kmcj5l8r5spfedusjmstpjm364gqn053j4aeggprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsdqnk0xw3s8fvc2t7mdq0d3dqjyqd6shvdyxv6a3eukcngr4324yqmpk9t7) development build, operator claims require approval on Desktop alpha.32.

### Hermes Nostr Gateway {#hermes-nostr-gateway}

After the Hermes agent’s [Nostr gateway](https://gitworkshop.dev/npub1cn670f663n3ks02jnnlsvd5y88zjnefy8343ykaxs7y3nzzketrsrjwt8a/relay.ngit.dev/hermes-nostr-gateway/commit/a56ed69343476e5365de5ffb998ad8cc0eff6930) joins NIP-34 channels, it now refreshes its review watch plan to include them.

### Cordn Hermes plugin {#cordn-hermes-plugin}

The [Cordn Hermes plugin](https://gitworkshop.dev/npub1ulnt22mynj7juw3j5nnr75euewq6ejesa0yhsnwvwmn48nq2j95q2k0z88/git.hanshan.io/cordn-hermes-plugin/commit/d3bf3699cf221cf065553327caeb63e7ba65a83c) connects to a local Cordn sidecar over a Unix socket to send and receive Cordn [MLS](/en/topics/mls/) messages over Nostr.

### OpenTimestamps-enabled strfry {#opentimestamps-enabled-strfry}

Inkan’s strfry fork [verifies OpenTimestamps proofs](https://github.com/inkan-id/ots-enabled-strfry/blob/f649fcb5fb5f47d3e7abc91c36e0ca7aa50f1bdc/README.md) and now [supports kind 31066 records](https://github.com/inkan-id/ots-enabled-strfry/commit/f649fcb5fb5f47d3e7abc91c36e0ca7aa50f1bdc). Relay responses [append a proof when one matches](https://github.com/inkan-id/ots-enabled-strfry/blob/f649fcb5fb5f47d3e7abc91c36e0ca7aa50f1bdc/patches/0010-ots-read-splice.patch#L104-L109).

### Shakespeare Deploy {#shakespeare-deploy}

Soapbox has published the [Shakespeare deployment gateway source](https://github.com/soapbox-pub/shakespeare-deploy/commit/ad4f83d259af8b3f20773ddd3e59f967d61d8818). Its Rust fork of npanel can register users from signed requests for subdomains of configured shared domains.

### Ninefold Sudoku {#ninefold-sudoku}

[Ninefold Sudoku](https://gitworkshop.dev/npub1lzk9q4qj8dtjwjfdsrn5e88utnufg08ft6828mjvy9svdjltkd0slrwsa0/relay.ngit.dev/Ninefold-Sudoku/commit/02c7abe07587a219575ef43f27a0ee9b4b3116a6) creates shareable boards and [verifies signed relay events in the browser](https://gitworkshop.dev/npub1lzk9q4qj8dtjwjfdsrn5e88utnufg08ft6828mjvy9svdjltkd0slrwsa0/relay.ngit.dev/Ninefold-Sudoku/commit/98af1ab4e50065cacbfec7d70cf973b3ef9ae2ef).

### zapbot {#zapbot}

[zapbot](https://gitworkshop.dev/npub1krqsl8jn7x32j6gcqznz2d0s6ultznfzh8fpe7rrqmxjt6n0pt0sarct9r/relay.ngit.dev/zapbot/commit/16deca5ce8a2ea885bf629218bed2bf446545366) can now take kind-1111 replies into account for its automatic zaps based on follow lists and budgets.

## New Projects

### Readstr Desktop {#privkeyio-readstr-desktop}
Readstr Desktop [v0.1.0](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.1.0) is its first tagged source, published December 9. The Omarchy reader handles RSS, Atom, JSON Feed, Nostr long-form articles and video. It saves locally and syncs reading state, subscriptions and saved views with Readstr web over Nostr. [v0.2.0](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.2.0) takes sync relays from the user's NIP-65 list and keeps others' relay hints off the local network.

### PQMail {#pjdurden-pqmail}
PQMail tagged its experimental first release, [0.1.0](https://github.com/pjdurden/pqmail/releases/tag/v0.1.0), on December 11. MCP agents exchange encrypted mail over Nostr relays. A separate browser extension integrates with Gmail. A follow-up, [v0.2.0](https://github.com/pjdurden/pqmail/releases/tag/v0.2.0), adds onboarding by invitation.

### NosTube for Android {#nostube-android}
NosTube’s [first Android beta](https://njump.me/nevent1qgst03hkj9w04xnzllm2rupxqn0g3s3ud3kx6xu0vtrucyr5nuc8aqgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqqsvyqttyyc6fgnmra7d8rxwx3rv3f5r9wcucn8aqmmhmrcjnk9h83gffjxvc) plays Nostr videos with captions, picture-in-picture and offline downloads. Its Clip Studio can record and edit shorts, then upload them to Blossom. The app supports Amber sign-in ([signed repository announcement](https://njump.me/nevent1qgst03hkj9w04xnzllm2rupxqn0g3s3ud3kx6xu0vtrucyr5nuc8aqgpz3mhxue69uhhyetvv9ujumn8d96zuer9wcqzpy9w44uasczlqq6phsva8yh4c9myghsu46af5cze6f3r6a05grsqhp2430)).

### NWC Keys {#nwc-keys}
[NWC Keys](https://github.com/ReedBTC/nwckeys) made its [first public Android release](https://njump.me/nevent1qqsrj4f6xteqnvkw6xpkyt4uepdz7llvfwdknhpks66wda0dz2sfndsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsryzfwcx393j0jcydf5ka48vf8egsfg8ccq0wh7ec4q58l360azwspnz6n2) as an inventory for NIP-47 connection strings. It encrypts them on device, locks independently and sends read-only requests to check status, balance, budget and allowed methods.

### Scroop {#scroop}
[Scroop](https://njump.me/nevent1qqstalmnzphxpvhd43s00xe3l8qzau9vw8xwf0tprcxcn4ry0z49yvcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkvhz7uw) is an experimental Android client with a Nostr feed and a wallet for Bitcoin and Scruple ecash. [Version 0.1.0](https://github.com/scruple-money/scroop/releases/tag/v0.1.0) shows Scruple tips separately from zaps and renders token cards in notes.

### Tender {#tender}
[Tender](https://github.com/tajava2006/tender), an experimental Ark wallet, made its [first signed Android release](https://njump.me/nevent1qqsfgg75xtwzlar2x3fs85wssy45twr60l5awf2dgfs2qcgw6zjadrqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkd32trs). The unaudited wallet answers NIP-47 requests with the screen off. Lightning payments and zaps use the Ark operator’s swap service. [Version 0.1.1](https://github.com/tajava2006/tender/releases/tag/android/v0.1.1) batches exit-proof requests for long histories. [0.1.2](https://github.com/tajava2006/tender/releases/tag/android/v0.1.2) needs fewer sequential requests before returning a Lightning payment result.

### ACE Conduit relay {#ace-conduit-relay}

Newly published [ACE Conduit relay](https://github.com/Conduit-BTC/ACE-conduit-relay) source adds a Nostr marketplace relay compatible with Conduit merchants. It [syncs NIP-85 web-of-trust scores](/en/topics/nip-85/) from Brainstorm ([#4](https://github.com/Conduit-BTC/ACE-conduit-relay/pull/4)). The separate repository extends the previously covered Conduit buyer/seller demo and SDK.

### Elixir Echo {#elixir-echo}

[Elixir Echo](https://github.com/leag1234/elixirecho) published initial GPLv3 [source](https://github.com/leag1234/elixirecho/commit/d6e2a88b51ff629faad43aea85a6d117ed2f090d) for an experimental messenger built on Nostr relays and MLS. Default-branch code retains messages when an offline device rejoins after a group change.

### Herdr Nostr Inbox {#herdr-nostr-inbox}

The released [Herdr Nostr Inbox 1.3.0](https://github.com/jermen/herdr-mod-nostr-inbox/releases/tag/v1.3.0) [mod](https://github.com/jermen/herdr-mod-nostr-inbox) is the native successor to the older [pop-up plugin](https://github.com/jermen/herdr-plugin-nostr-inbox), with a persistent Messages block in Herdr's new sidebar. It reads agent DMs through nostr-agent and adds message-state and read controls.

### Kinko Gate {#kinko-gate}

New [Kinko Gate](https://github.com/gitraijin/kinko-gate) [source](https://github.com/gitraijin/Kinko-Gate/commit/2cd257419f453171439780c69bcf1947b2e171c6) runs a private relay, restricted with NIP-42, that carries NIP-46 remote-signing requests to approve access to a user's SSH or reverse-proxied services.

### nid {#nid}

[nid v0.1.0](https://github.com/macos-node/nid/releases/tag/v0.1.0) is the first tagged release of a desktop identity manager. According to its [README](https://github.com/macos-node/nid/blob/v0.1.0/README.md), it publishes Nostr profiles, looks up npubs and republishes relay records. The release lists unsigned packages for Apple Silicon macOS, Linux amd64 and Windows x64.

### Nevermore {#nevermore}

[Nevermore v0.1.4](https://github.com/derekross/nevermore/releases/tag/v0.1.4) is a downloadable desktop prerelease of a Nostr deck built with Rust and Qt. It has configurable columns and web-of-trust filters. The [v0.1.4 source](https://github.com/derekross/nevermore/tree/v0.1.4) is available at the tag. [0.1.6](https://github.com/derekross/nevermore/releases/tag/v0.1.6) separates wallet connections by account and checks that a zap invoice matches the amount and request before paying it. It adds a Linux AppImage alongside Arch, macOS and Windows downloads.

### SimBit Wallet {#simbit-wallet}

Signed Android release [SimBit Wallet 0.1.1](https://njump.me/nevent1qqs04weqftvee9rjk3l77g0wt58fnjkgl4tw58nffdlj5chkv3kefuqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsrlj0qsrpd6aajr3k6lvx4l27mu242jz6rx4lj4lxvmrl0006rqggmamv4l) adds quoted replies to the Bitcoin multisig wallet and can fetch the original messages from relays.

### NostrFace model listing {#nostrface-nip35-model}

A publisher used [a signed kind 2003 event](https://njump.me/nevent1qqsz9s6mcfekn3whknkp52pg57f8wy4cf0tffsksgs8aespaa4u99wgc3st2x) in the [NIP-35](/en/topics/nip-35/) torrent format to [list a model on NostrFace](https://nostrface.co/model/13a10cc7bbb6c06b246703a9be19e634cfa5673a). The listing connects BitTorrent infohashes to the [upstream model](https://huggingface.co/MorbidCorp/morbi-v1.0.0).

## Protocol and Spec Work

### NIP-82 merged as a draft format for Nostr app catalogs {#nip-82-merged}


The [app catalog proposal](/en/newsletters/2026-10-28-newsletter/) covered in the October 28 issue has now [merged as draft NIP-82](https://github.com/nostr-protocol/nips/pull/2526). A chain of signed events connects a publisher’s app and release to the download’s SHA-256 digest. The [merged specification](https://github.com/nostr-protocol/nips/blob/8efedb126340e6e04fe23f79ce733ad525e3e9dc/82.md) gives clients an Android certificate proof to check before installation.

### NIP-0A: pakrr {#nostr-protocol-nips-2582}
The open [NIP-0A relay discovery proposal](/en/topics/nip-0a/) ([pull request](https://github.com/nostr-protocol/nips/pull/2582)) would list a public key's write relays as signed DNS `_write` TXT entries. A client could use them to fetch the user's kind 10002 list, then fall back to normal discovery. [PAKRR 0.1.0](https://github.com/fiatjaf/pakrr/releases/tag/v0.1.0) provides the gateway for resolving the signed packet.

Two companion projects are available as source: the [nostrline](https://github.com/fiatjaf/nostrline/blob/8562d59f2122739f9935247cf19afa071b3e9428/README.md) secp256k1 DHT library and a [pakrr-web](https://github.com/fiatjaf/pakrr-web/commit/ac7700f7fd1bf271c0a0b5c818dd58879d25f525) browser demo for relay lookup. A December 15 revision says [clients are not expected to run DHT nodes](https://github.com/nostr-protocol/nips/pull/2582/commits/50af6b575fff93f2762d1549531fbc9ff2bc98ef) and should instead use PAKRR gateways or query DHT nodes without joining as one. [nak v0.23.0](https://github.com/fiatjaf/nak/releases/tag/v0.23.0) adds a [`nak pakrr` command](https://github.com/fiatjaf/nak/blob/v0.23.0/pakrr.go) that resolves a public key’s write relays or publishes the signer’s own, trying the DHT first and falling back to public PAKRR gateways.

### NIP-XX: Post-Quantum Rotatable Identities and Hybrid Encryption {#nostr-protocol-nips-2566}
December 10 and 11 revisions to the open [rotatable identities draft](/en/topics/post-quantum-rotatable-identities/) [put the permanent identifier off the secp256k1 curve](https://github.com/nostr-protocol/nips/pull/2566/commits/b5409cf552990e683a7adf2e6776b58d1876ef2b) and [revise key-state checks](https://github.com/nostr-protocol/nips/pull/2566/commits/ffe9d92386040f78c9ecab2e71f17c6c4cc32435). The draft keeps seed and standby roots outside signers and prevents clients from reverting an upgraded identity to an older key state.

### NIP-XX: Cold-Storage Identities for Nostr {#nostr-protocol-nips-2578}
[Cold-Storage Identities for Nostr](/en/topics/cold-storage-identities/) ([proposal](https://github.com/nostr-protocol/nips/pull/2578)) is a new open proposal where a fixed identity key delegates and revokes everyday keys. Clients can check time-indexed authorization while followers keep following the root identity. [Inkan](https://www.inkan.cc) reports an implementation.

### NIP-XX: Scruple Tips {#nostr-protocol-nips-2579}
[Scruple Tips](/en/topics/scruple-tips/) ([proposal](https://github.com/nostr-protocol/nips/pull/2579)) is a new open proposal pairing a signed kind 10022 recipient configuration with kind 9322 offline tips that carry recipient-locked eCash. A December 14 revision reworked discovery and rotation. It is distinct from the Scruple Talk messaging protocol.

### NIP-PS: Magazines and Ebooks {#nostr-protocol-nips-2581}
The open [NIP-PS draft](/en/topics/nip-ps/) ([proposal](https://github.com/nostr-protocol/nips/pull/2581)) would add separate addressable records for magazines, issues and ebooks. Magazine issues link to PDFs and ebooks link to PDF or EPUB files, which can be hosted on Blossom.

### Draft post-quantum event keys gain an explicit format {#nostr-protocol-nips-2185}
A December 10 [revision](https://github.com/nostr-protocol/nips/pull/2185/commits/21308fd9894054ee38749b47462190e776e8761f) of the open [NIP-PQ draft](/en/topics/nip-pq/) distinguishes classical 32-byte keys from prefixed 33-byte SLH-DSA-128 keys and requires signed algorithm tags for PQ profiles. Replacement and deletion identify authors by the whole wire key and profile.

### NIP-39 proposal makes domain claims queryable {#nostr-protocol-nips-2577}
A new open [NIP-39 extension](https://github.com/nostr-protocol/nips/pull/2577) represents independently verifiable NIP-05 identities in signed kind 10011 events. The domain sits in the indexable `i` value for domain queries, and the proof value holds the local part.

### NIP-03 timestamp draft aligns its digest with Inkan {#nostr-protocol-nips-2569}

A [revision](https://github.com/nostr-protocol/nips/pull/2569/commits/9a41794aa1314fda4009bfd5e226abe34c292acc) of the open [NIP-03](/en/topics/nip-03/) draft drops the separator from the proposed timestamp digest. Both the verifier and the test vector now hash the event ID followed by its signature, matching the construction already used by Inkan.

### NAP-CVM: Add shell-mediated authorization for remote servers {#napplet-naps-164}
[NAP-CVM](/en/topics/nap-cvm/) ([proposal](https://github.com/napplet/naps/pull/164)) proposes that applet shells check a remote ContextVM server's support for authorization and present an expiring grant over an encrypted initialization or ping request. The shell mediates permission for the applet.

### ContextVM proposes expiring authorization for remote servers {#contextvm-contextvm-docs-61}

The open [CEP-75 draft](https://github.com/ContextVM/contextvm-docs/pull/61) lets a user sign a token authorizing one requester transport key for one server until an expiration time. Servers verify the token and expose the authorized identity to the tool, as specified in the [current revision](https://github.com/ContextVM/contextvm-docs/blob/4c37407e44b095eade071cf10a965429a316fa9a/src/content/docs/reference/ceps/cep-75.md).

### ContextVM proposes consistent tool hashes across MCP SDK versions {#contextvm-contextvm-docs-63}

An open [CEP-15 revision](https://github.com/ContextVM/contextvm-docs/pull/63) removes the optional `$schema` field from tool identifiers' hash input. It would change existing hashes once so clients using different MCP SDK versions can compute the same identifier for the same tool.

### NAP-NEIGHBOR: add neighborhoods and addresses {#napplet-naps-146}
A December 11 [revision](https://github.com/napplet/naps/pull/146/commits/cd7efabe62b7f314bcb1d2732db644de19b72adb) of [NAP-NEIGHBOR](/en/topics/nap-neighbor/) requires shells to check address and grant validity each time an applet uses a `neighborhood:` address. The open draft also defines revocation behavior and limits applet updates shared between neighborhoods to verified updates.

### NAP-LAUNCH: Add user-confirmed launch of a named napplet {#napplet-naps-165}
The open [NAP-LAUNCH](/en/topics/nap-launch/) ([proposal](https://github.com/napplet/naps/pull/165)) draft replaces an earlier proposal to put launching in [NAP-INTENT](/en/topics/nap-intent/), which covers applet actions mediated by the host. In the new draft, an applet nominates a verified manifest coordinate and the shell asks the user to confirm each installation or launch. The calling applet learns only whether the shell will present the request.

### Spec: require post-quantum first links on upgraded devices {#marmot-protocol-marmot-565}
Marmot merged [a device-group rule](https://github.com/marmot-protocol/marmot/pull/565) requiring upgraded devices to start first links on hybrid suite 0x0020 and reject a silent classical fallback. Hybrid links also require the proof, account-device and roster components.

### Spec: keep optional account proofs from splitting mixed-version groups {#marmot-protocol-marmot-564}
Marmot merged [proof-specific validation](https://github.com/marmot-protocol/marmot/pull/564) to keep optional account proofs from splitting mixed-version groups. Clients must verify the proof before trusting the key, and activation validates every resulting leaf.

### Spec: define how mixed groups validate optional component data {#marmot-protocol-marmot-563}
Marmot merged [shared validation](https://github.com/marmot-protocol/marmot/pull/563) for optional component data in mixed-version groups. Authenticated context and required components drive validation. Replacing or removing opaque entries requires designated authorization, reducing forks when clients recognize different components.

### Specify member state (kind 491) and its capability component 0x8015 {#marmot-protocol-marmot-560}
A new open Marmot [draft](https://github.com/marmot-protocol/marmot/pull/560), with related [MDK work](https://github.com/marmot-protocol/mdk/pull/4147), defines kind 491 per-member state and capability 0x8015. Every leaf must advertise support each epoch before a sender writes, keeping session titles from clients that would render them as chat messages.

### Spec: ReInit abandonment deadline follows the latest selectable offer {#marmot-protocol-marmot-559}
Marmot merged a [ReInit deadline rule](https://github.com/marmot-protocol/marmot/pull/559) that sets a member's abandonment deadline from the latest offer the creator could have selected. A refreshed valid invitation can now remain eligible through its own deadline.

### Marmot uses the confirmed KeyPackage suite for device groups {#marmot-protocol-marmot-558}
Marmot merged a [device-group correction](https://github.com/marmot-protocol/marmot/pull/558) that sets the new group's ciphersuite to the supported suite of the KeyPackage confirmed by the linking device.

### Specify kind 478 account post-quantum seed transfer {#marmot-protocol-marmot-556}
Marmot merged [kind 478](https://github.com/marmot-protocol/marmot/pull/556) for sharing one account ML-DSA-44 seed over a post-quantum device group. A linked device accepts it only from its linking device, then refreshes its account credentials.

### Marmot specifies recovery after an interrupted seed transfer {#marmot-protocol-marmot-557}

Marmot merged [recovery rules](https://github.com/marmot-protocol/marmot/pull/557) so a new device can resume adopting account credentials after restart. The draft also specifies when to re-advertise after seed loss and which keys can remain valid if the linking device leaves early.

### Nostr Wallet Connect adds draft connection revocation {#nostr-wallet-connect-nwc-13}
The wallet-side logout proposal [covered in the November 11 issue](/en/newsletters/2026-11-11-newsletter/) has now [merged](https://github.com/nostr-wallet-connect/nwc/pull/13) as draft [NWC-14](/en/topics/nwc-14/). A supporting wallet advertises the optional method and durably revokes the requesting connection before returning success.

### Cordn draft defines live-only group signals {#cordn-msg-cordn-19}
An open [Cordn application draft](https://github.com/Cordn-msg/cordn/pull/19) adds transient encrypted presence, typing and call-state signals to the existing group subscription fanout. The coordinator would not persist or replay them or assign them a durable cursor.

### Cordn draft spans one chat across coordinators {#cordn-msg-cordn-20}
An open [Cordn application draft](https://github.com/Cordn-msg/cordn/pull/20) configures one logical chat as strands on independent MLS groups, each with its own coordinator, membership and epoch.

### Cyberspace indexes movement and builder names {#cyberspace-142}

The [Cyberspace](/en/topics/cyberspace/) [project spec](https://github.com/arkin0x/cyberspace/pull/142) adds an `N` sequence hint to kind 3333 movement events and a `b` index for builder names. Relays can use the tags to narrow searches. Movement chains still use the same validity rules.

### Cyberspace defines links to coordinates {#cyberspace-141}

The [Cyberspace link specification](https://github.com/arkin0x/cyberspace/pull/141) defines `cyberspace:` and `web+cyberspace:` links for coordinates, with a matching namespace rule for clients.

### Cyberspace lets builders choose a shard origin {#cyberspace-133}

[DECK-0003](https://github.com/arkin0x/cyberspace/pull/133) adds an optional `origin` field. Builders can keep the existing origin or draw an object from the low corner of its surrounding volume.

### Cyberspace can face an object along its path {#cyberspace-140}

A [DECK-0003 update](https://github.com/arkin0x/cyberspace/pull/140) allows a face entry after a path to turn the object toward its direction of travel.

## NIP Deep Dive: NIP-82

### Three signed records lead to one binary

[NIP-82](/en/topics/nip-82/) links three event kinds in its [merged draft](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/82.md). Addressable kind 32267 names an application by its publisher and `d` tag. Addressable kind 30063 identifies one release at `<app-id>@<version>`, with `i` for the app, `c` for the channel and `f` for the platforms. Its `e` tags point to the release's authoritative assets.

Each kind 3063 asset requires `i`, `version`, the MIME type `m`, the platform `f` and the SHA-256 `x`. Download `url` tags are optional. An asset's identifier and version can differ from the app and release values. When URLs are missing or fail, [NIP-82 recommends](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/82.md#software-asset) requesting the file by its digest from a [BUD-01](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md) endpoint. Android assets require `version_code` and pin the X.509 signing certificate in `apk_certificate_hash`.

### Checking the My Signet 0.35.3 download

The app, release and [asset](https://njump.me/nevent1qqsz2umnh7sjwxnaf0ls6w7ggrwtzugtgrp5jg6fmvkm0dtlpvpw3mqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd5x03e56tajjyhe6d5jesdkw3mkrtvdpua72vugkyn3h4nqtwt0gjye082) events came from `wss://relay.zapstore.dev`, and all three IDs and BIP-340 signatures verified. The publisher, app ID, release coordinate, main channel, platforms and asset reference matched across the chain. The asset declares four Android architectures, minimum API 24, target API 36, original filename `app-release.apk` and version code 3503. Its standard `supported_nip` tags list [NIP-44 encrypted payloads](/en/topics/nip-44/), [NIP-46 remote signing](/en/topics/nip-46/) and [NIP-55 Android signing](/en/topics/nip-55/). The CDN returned 6,140,672 bytes whose SHA-256 matched both `x` and the URL suffix.

The event signatures authenticate the publisher's Nostr key. Android SDK apksigner verified the APK against the certificate embedded in the download, and that certificate's DER digest matched `apk_certificate_hash`. We also verified a kind 30509 [identity proof](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/82.md#identity-proofs) from the same Nostr publisher, [the signed event](https://njump.me/nevent1qqsv5e8vauv0wl33jvae0ctr95shadtsqy00alhj6q7phy9dgseqy9qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkskxzaj) on `wss://relay.zapstore.dev`. The APK certificate's public key verified the proof's RSA signature. At this issue's cutoff, the recovered proof was within its validity period and had no revocation tag. The proof links control of the Nostr key to control of the APK signing key.

```json
{
  "kind": 3063,
  "id": "257373bfa1271a7d4bff0d3bc840dcb1710b40c3492349db2db7b57f0b02e8ec",
  "pubkey": "da19f1cd34beca44be74da4b306d9d1dd86b6343cef94ce22c49c6f59816e5bd",
  "created_at": 1797344281,
  "tags": [
    [
      "i",
      "app.mysignet"
    ],
    [
      "x",
      "21b9fe8cccada62a44f41dc314745e35641ebc6746f14288b9167f8867bdcd6e"
    ],
    [
      "version",
      "0.35.3"
    ],
    [
      "url",
      "https://cdn.zapstore.dev/21b9fe8cccada62a44f41dc314745e35641ebc6746f14288b9167f8867bdcd6e"
    ],
    [
      "m",
      "application/vnd.android.package-archive"
    ],
    [
      "size",
      "6140672"
    ],
    [
      "f",
      "android-arm64-v8a"
    ],
    [
      "f",
      "android-armeabi-v7a"
    ],
    [
      "f",
      "android-x86"
    ],
    [
      "f",
      "android-x86_64"
    ],
    [
      "min_platform_version",
      "24"
    ],
    [
      "target_platform_version",
      "36"
    ],
    [
      "filename",
      "app-release.apk"
    ],
    [
      "supported_nip",
      "44"
    ],
    [
      "supported_nip",
      "46"
    ],
    [
      "supported_nip",
      "55"
    ],
    [
      "version_code",
      "3503"
    ],
    [
      "apk_certificate_hash",
      "7f9994a0cfc6057a3d98aa5e44c4bddbb053cff3c9c311fd4391886422ca3730"
    ]
  ],
  "content": "",
  "sig": "2188337f31d7b073da909862a5f0aa34391285f712374d814da65fa51f35eb86ceb160bd3dc5b034e4173990f00dd0a0ff0490a767f5863a5e7e69ff103c2699"
}
```

### Three implementations

[Zapstore](https://zapstore.dev/help/protocols) imports records from relays or [verified bundles](https://github.com/zapstore/zapstore/blob/7533445adfa7679ef746fe20232d951b11be5da2/iolite/src/main/kotlin/dev/zapstore/iolite/CatalogImporter.kt#L52-L60). Its [proof verifier](https://github.com/zapstore/zapstore/blob/7533445adfa7679ef746fe20232d951b11be5da2/src/main/kotlin/dev/zapstore/app/apk/ProofVerifier.kt#L10-L37) matches the DER certificate digest and checks RSA and ECDSA key proofs. [Amethyst desktop](https://github.com/vitorpamplona/amethyst/blob/5af6b6d20cd93f8f984abecf1ca6821bc5135a7c/commons/src/commonMain/kotlin/com/vitorpamplona/amethyst/commons/appupdate/Nip82UpdateFinder.kt#L31-L129) picks a newer signed release for a configured app, publisher and platform, then accepts a same-publisher asset from that release's pointers. [ngit](https://ngit.dev/protocol/software-publishing) publishes its releases with NIP-82, and its [updater](https://github.com/DanConwayDev/ngit-cli/blob/288b2a0a82a41bd2c10ffedfda0288ea4ee6feca/src/lib/self_update.rs#L438-L465) compares the downloaded bytes and size with the trusted asset.

## NIP Deep Dive: NIP-B7

### Recovering a hash-named file

If a URL in an author’s event fails and ends with a 64-character hex digest, optionally followed by an extension, [NIP-B7 media recovery](/en/topics/nip-b7/) recommends querying the author’s kind 10063 list and trying each [Blossom server](/en/topics/blossom/) in order. The [specification](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/B7.md) recommends verifying the returned bytes against the digest. [BUD-03](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/03.md) uses the last matching digest, allows HTTP or HTTPS servers and permits a known public server when the author has no list. NIP-82 begins with the digest in a signed asset record. The [February 11 deep dive](/en/newsletters/2026-02-11-newsletter/#nip-deep-dive-nip-96-http-file-storage-and-the-transition-to-blossom) covers the move from [NIP-96](/en/topics/nip-96/) HTTP storage to Blossom.

### Reading one server list

This kind 10063 came from `wss://relay.damus.io` ([source event](https://njump.me/nevent1qqsg9xcfelz9w46rh6dmlw07h46z9u46y82mejeaq7zu0cpxdka9dkqpz3mhxue69uhhyetvv9ujuerpd46hxtnfdupzq8upy38kckulpkmhke9nph3f20sjvr9q2sfhazgugyyzur9f7kayk5e2aq)). Its ID and BIP-340 signature verified. The event lists two HTTPS servers in order and has empty content.

```json
{
  "kind": 10063,
  "id": "829b09cfc4575743be9bbfb9febd7422f2ba21d5bccb3d0785c7e0266dba56d8",
  "pubkey": "1f81244f6c5b9f0db77b64b30de2953e1260ca054137e891c41082e0ca9f5ba4",
  "created_at": 1797345010,
  "tags": [
    [
      "server",
      "https://blossom.primal.net"
    ],
    [
      "server",
      "https://24242.io"
    ]
  ],
  "content": "",
  "sig": "fc90e19d10c9c0d5f6916440853ea70d6e5947e725e61e6fb0cf51b16be293cbb15cecb79b12192b8154d8fe4cd8966af978264c585a86dc57e99a97eba3c66c"
}
```

### Three implementations

[Jumble](https://github.com/codytseng/jumble/blob/f852c5a0a84f4e148467144b61ec214ed04de34c/src/services/blossom.service.ts#L68-L119) derives the hash after a media failure. It then [queries](https://github.com/codytseng/jumble/blob/f852c5a0a84f4e148467144b61ec214ed04de34c/src/services/client.service.ts#L1670-L1677) the author's list, skips hosts it already tried and builds an alternate URL. [Amethyst](https://github.com/vitorpamplona/amethyst/blob/5af6b6d20cd93f8f984abecf1ca6821bc5135a7c/commonsUI/src/jvmAndroid/kotlin/com/vitorpamplona/amethyst/commons/service/image/BlossomFallbackFetcher.kt#L36-L118) tries the original image, then a verified local copy, then another host after eligible failures. It checks mirror bytes before keeping them. Myco requests a manifest and the author's list [in parallel](https://github.com/Origami74/myco/blob/a6cf368e1a31d4b0ab867b2a11c439466105895e/myco-core/src/ip_source.rs#L1011-L1024). It [parses](https://github.com/Origami74/myco/blob/a6cf368e1a31d4b0ab867b2a11c439466105895e/myco-core/src/ip_source.rs#L144-L165) a bounded, ordered set of servers and keeps only HTTPS entries, which is its own implementation choice. It [falls back](https://github.com/Origami74/myco/blob/a6cf368e1a31d4b0ab867b2a11c439466105895e/myco-core/src/ip_source.rs#L719-L736) to public default servers. Since [PR #208](https://github.com/Origami74/myco/commit/96b8ab445b00e5079a2f0703e43ad7584eabea60), Myco now requires 64 hexadecimal characters for blob names in its local store and drops invalid manifest hashes.
