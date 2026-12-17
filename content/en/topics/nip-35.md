---
title: "NIP-35: Torrents"
date: 2026-10-21
draft: false
categories: ["NIPs"]
---

NIP-35 is a draft, optional NIP for torrent index events. A kind 2003 event carries a BitTorrent v1 infohash in an `x` tag along with file paths, and it may name trackers. The events hold index metadata, and peers fetch the file contents over BitTorrent. Comments on a torrent use kind 2004 and follow NIP-10 threading.

Both kinds are regular events under [NIP-01](/en/topics/nip-01/). The `x` value identifies the encoded BitTorrent info dictionary, which describes a file collection. It is distinct from the per-image SHA-256 hash in [NIP-68](/en/topics/nip-68/). The signature binds the listing's metadata to the signing key; peer availability and file contents require separate checks.

The [December 7 torrent discovery proposal](https://github.com/nostr-protocol/nips/pull/2574) would advertise available peers for torrents using a SHA-256 profile distinct from NIP-35's conventional v1 infohash. It is still open.

The number has an earlier history. Draft Wraps held NIP-35 until a 2024 renumbering moved that proposal to NIP-37. A reference to NIP-35 from before that change may mean Draft Wraps. Today the number belongs to Torrents.

The [current NIP-35 text](https://github.com/nostr-protocol/nips/blob/master/35.md) defines the event format. The [renumbering commit](https://github.com/nostr-protocol/nips/commit/48674e563865b1cb7bb3c5c7869d20055446f408) records the earlier assignment.

## Primary sources

- [Pinned NIP-35 text](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/35.md)
- [Current Torrents text introduced in April 2024](https://github.com/nostr-protocol/nips/commit/824d0b7eacceed0dd4ae3d3a4225f6c9722d05c2)
- [BEP 53: BitTorrent magnet URI](https://www.bittorrent.org/beps/bep_0053.html)
- [Torrent discovery proposal](https://github.com/nostr-protocol/nips/pull/2574)
- [noStrudel torrent metadata helper](https://github.com/hzrd149/nostrudel/blob/51889de6e5a0dbe9b427b5afbfd693a348477b7a/src/helpers/nostr/torrents.ts#L19-L70)
- [Magnetar NIP-35 parser](https://github.com/Awake-Devel/magnetar/blob/bee655949349b6260aad34d87a391a1d12523eeb/crates/core/src/nip35.rs)
- [NIP-35: Torrents](https://github.com/nostr-protocol/nips/blob/master/35.md)
- [nostr-protocol/nips commit 48674e5 (2024 renumbering)](https://github.com/nostr-protocol/nips/commit/48674e563865b1cb7bb3c5c7869d20055446f408)

## Mentioned in

- [Newsletter #53: NostrFace model listing](/en/newsletters/2026-12-16-newsletter/#nostrface-nip35-model)
- [Newsletter #53: Jumble displays BitTorrent posts](/en/newsletters/2026-12-16-newsletter/#codytseng-jumble)
- [Newsletter #52: Torrent Peer Discovery Proposal Differs From Indexing](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2574)
- [Newsletter #52: NIP Deep Dive: Media metadata outside relays: NIP-68 and NIP-35](/en/newsletters/2026-12-09-newsletter/#media-metadata-outside-relays)
- [Newsletter #52: NIP-35: torrent index entries that contain no torrent files](/en/newsletters/2026-12-09-newsletter/#nip-35)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#awake-devel-magnetar)
- [Newsletter #46: Magnetar](/en/newsletters/2026-10-28-newsletter/#magnetar)

- [Newsletter 45](/en/newsletters/2026-10-21-newsletter/#short-history)
