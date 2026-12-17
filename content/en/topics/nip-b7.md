---
title: "NIP-B7: Blossom Media"
date: 2026-12-16
draft: false
categories:
  - NIP
  - Media
---

NIP-B7 describes how to recover a file from an author's [Blossom](/en/topics/blossom/) servers when a URL in their event fails. The URL must end in a 64-character hexadecimal SHA-256 hash, optionally followed by an extension.

The client fetches the author's signed kind 10063 list and tries the hash on the servers in list order. It should hash the returned bytes and compare them with the URL's digest before use. [BUD-03](/en/topics/bud-03/) specifies the server list and allows a client to try a known public server when an author has no list.

The [NIP-B7 pull request](https://github.com/nostr-protocol/nips/pull/1822) merged on April 24, 2025. The specification is marked draft and optional.

**Primary sources:**

- [NIP-B7 at commit adf7c72](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/B7.md)
- [NIP-B7 addition](https://github.com/nostr-protocol/nips/pull/1822)
- [BUD-03 at commit 72ccc5d](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/03.md)
- [Jumble media fallback](https://github.com/codytseng/jumble/blob/f852c5a0a84f4e148467144b61ec214ed04de34c/src/services/blossom.service.ts#L68-L119)
- [Amethyst fallback and integrity checks](https://github.com/vitorpamplona/amethyst/blob/5af6b6d20cd93f8f984abecf1ca6821bc5135a7c/commonsUI/src/jvmAndroid/kotlin/com/vitorpamplona/amethyst/commons/service/image/BlossomFallbackFetcher.kt#L36-L118)

**Mentioned in:**

- [Newsletter #53: NIP-B7 deep dive](/en/newsletters/2026-12-16-newsletter/#nip-deep-dive-nip-b7)
