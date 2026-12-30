---
title: "NIP-82: Software Applications"
date: 2026-06-17
lastmod: 2026-12-16
draft: false
categories:
  - Apps
  - Protocol
---

NIP-82 defines events for publishing and finding software applications on Nostr. [Pull request #2526](https://github.com/nostr-protocol/nips/pull/2526) merged it into the NIPs repository on December 13, 2026. The spec is labeled `draft` and `optional`, and its details can still change. The pull request states that it supersedes [pull request #1336](https://github.com/nostr-protocol/nips/pull/1336).

## Applications, releases and assets

An application is an addressable kind 32267 event. Its address combines the publisher's pubkey with an app identifier in the `d` tag. Its `f` tags MUST list every platform with available assets, so clients can filter applications by platform. A release is an addressable kind 30063 event whose `e` tags point to the exact kind 3063 asset events for that version. Each asset carries the file's SHA-256 hash in an `x` tag. If download URLs are missing or fail, clients SHOULD locate the file by that hash on a Blossom server.

## Identity and signing certificates

A catalog event carries its author's Nostr signature. An Android APK carries a separate signature made with the private key for its signing certificate. Android assets list the certificate's SHA-256 hash in `apk_certificate_hash` tags. A kind 30509 proof event links the certificate to the publisher's key with a signature made by the certificate's private key, an expiry and an optional revocation marker. Before installing an Android asset, clients SHOULD fetch this proof by certificate hash and verify its signature against the certificate embedded in the APK. They SHOULD also confirm that the asset publisher authored the proof and that it has not expired or been revoked. Whether to trust a publisher remains a decision for clients and users.

## Curation sets and relay lists

Kind 30267 is a NIP-51 set in which a curator orders applications for one platform. It may reference only kind 32267 events. Kind 10067 is a separate replaceable list of relays for fetching catalog events, with `r` tags as in NIP-65.

## Relation to NIP-89

[NIP-89](/en/topics/nip-89/) handler events advertise which applications can handle which event kinds. NIP-82 describes installable software, its releases and its files. An asset can declare the NIPs its software supports with `supported_nip` tags.

---

**Primary sources:**
- [NIP-82 at commit adf7c72](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/82.md)
- [nostr-protocol/nips PR #2526: Zapstore spec](https://github.com/nostr-protocol/nips/pull/2526) (merged December 13, 2026, supersedes [PR #1336](https://github.com/nostr-protocol/nips/pull/1336))
- [Zapstore Android certificate proof verifier](https://github.com/zapstore/zapstore/blob/7533445adfa7679ef746fe20232d951b11be5da2/src/main/kotlin/dev/zapstore/app/apk/ProofVerifier.kt#L10-L37)
- [Amethyst desktop release and asset discovery](https://github.com/vitorpamplona/amethyst/blob/5af6b6d20cd93f8f984abecf1ca6821bc5135a7c/commons/src/commonMain/kotlin/com/vitorpamplona/amethyst/commons/appupdate/Nip82UpdateFinder.kt#L31-L129)
- [ngit software publishing protocol](https://ngit.dev/protocol/software-publishing)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#block-21-launcher)

- [Newsletter #53: NIP-82 merges](/en/newsletters/2026-12-16-newsletter/#nip-82-merged)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#arbadacarbayk-gittr)
- [Newsletter #27: Amethyst v1.12.0 release coverage (historical reference)](/en/newsletters/2026-06-17-newsletter/#amethyst-v1120-ships-cashu-wallets-nutzaps-a-clink-driver-and-tor-self-heal)
- [Newsletter #46: Software application catalog proposed as NIP-82](/en/newsletters/2026-10-28-newsletter/#software-application-catalog-proposed-as-nip-82)

**See also**
- [NIP-89: Application Handlers](/en/topics/nip-89/)
