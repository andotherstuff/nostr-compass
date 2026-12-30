---
title: "NIP-88: Polls"
date: 2026-10-21
draft: false
categories: ["NIPs"]
---

NIP-88 is a draft, optional NIP merged in the nostr-protocol/nips repository. A kind 1068 poll puts its label in `content` and lists choices as `option` tags, each pairing an alphanumeric ID with a label. `relay` tags name where responses go. `polltype` selects `singlechoice`, the default, or `multiplechoice`, and `endsAt` sets the cutoff.

A kind 1018 response references the poll with an `e` tag and lists chosen IDs in `response` tags. Clients publish it to the poll's relays. Tallies count one vote per pubkey, using the latest within poll limits. Proof of one vote per person or a secret ballot requires separate mechanisms.

Primary source: the [NIP-88 text](https://github.com/nostr-protocol/nips/blob/master/88.md). Newsletter 45 covers the Feather implementation. Newsletter 48 compares how Amethyst, noStrudel, Coracle and Wisp for iOS tally responses.

## Primary sources

- [NIP-88: Polls](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Mentioned in

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Newsletter #53: iris-kit shares polls, reports, articles and a Cashu wallet bridge](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Newsletter 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Newsletter 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
