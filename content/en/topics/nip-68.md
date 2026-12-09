---
title: "NIP-68: Picture-first Feeds"
date: 2026-07-29
draft: false
categories:
  - Media
  - Protocol
---

NIP-68 defines regular kind 20 picture events. It gives clients a portable way to publish image metadata, captions, labels, and references to image files while keeping the event itself separate from blob storage.

## How It Works

A picture uses kind `20` and carries a `title` tag with a description in `content`. The `imeta` tag describes each image with fields such as `url`, `m` for MIME type, `dim` for dimensions, `alt` text, and an optional SHA-256 hash. Multiple `imeta` tags let one event represent an image set. Under [NIP-01](/en/topics/nip-01/), each picture post has its own event id; picture events are not addressable or replaceable.

The event can include `p` tags for people depicted or credited, `t` tags for topics, and ordinary Nostr references. It can also include media-type, hash, location, and content-warning tags so clients can filter and render image posts consistently.

NIP-68 does not prescribe a storage backend. Clients can reference ordinary HTTPS URLs or a content-addressed system such as Blossom, as long as they publish enough `imeta` metadata for another client to display and verify the image.

## Download verification

A picture event's signed metadata can contain the image's SHA-256 hash in the `imeta` entry as well as a top-level `x` tag for relay filtering. A client can compare downloaded bytes with that hash before displaying the image. The hash binds those bytes to the event's signed metadata; it gives no guarantee of future host availability or image authorship. Relays hold the event, while external hosts serve the image.

A [December 7 kind 20 event](https://njump.me/nevent1qqszql5kyymw4t2h24rh4zygcx5fyg3x5ysurtrgvdlkzju8xygda5qpp4mhxue69uhkummn9ekx7mqeqp06w) includes one JPEG's URL, hash and dimensions. The downloaded file matched both the signed hash and dimensions (4080x3072), although no top-level hash or MIME tag was provided. Clients need to handle optional metadata.

## Implementations

[NoorNote 1.3.0](https://github.com/77elements/noornote/releases/tag/v1.3.0) added NIP-68 image tagging alongside its image-oriented client features.

[Unfiltered Android](https://github.com/dmcarrington/unfiltered/blob/2094d6d3a541bc418c41309b3c2f15235c251165/app/src/main/java/com/nostr/unfiltered/viewmodel/CreatePostViewModel.kt#L647-L680) publishes picture events alongside kind 1 notes for compatibility. [Zappix](https://github.com/derekross/zappix/blob/026ca3a6ac659ed524657ec8873d515a57e5f18a/src/hooks/useImagePosts.ts#L37-L53) and [nostr.blue](https://github.com/patrickulrich/nostr.blue/blob/c74fa5031eace823dbc8506ec6a1985e3d171a34/src/routes/photos/home.rs#L368-L451) query kind 20 feeds.

---

**Primary sources:**
- [Pinned NIP-68 text](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/68.md)
- [Pinned NIP-01 event kinds](https://github.com/nostr-protocol/nips/blob/7b2b4633a305db26e8356bb5454a6c190ad6083e/01.md)
- [Picture-first feeds introduced October 2024](https://github.com/nostr-protocol/nips/commit/66c5cc637f118add2d2cade2210d21da7e25917b)
- [December 7 kind 20 picture event](https://njump.me/nevent1qqszql5kyymw4t2h24rh4zygcx5fyg3x5ysurtrgvdlkzju8xygda5qpp4mhxue69uhkummn9ekx7mqeqp06w)
- [Unfiltered kind 20 publication](https://github.com/dmcarrington/unfiltered/blob/2094d6d3a541bc418c41309b3c2f15235c251165/app/src/main/java/com/nostr/unfiltered/viewmodel/CreatePostViewModel.kt#L647-L680)
- [Zappix picture feed](https://github.com/derekross/zappix/blob/026ca3a6ac659ed524657ec8873d515a57e5f18a/src/hooks/useImagePosts.ts#L37-L53)
- [nostr.blue photo feeds](https://github.com/patrickulrich/nostr.blue/blob/c74fa5031eace823dbc8506ec6a1985e3d171a34/src/routes/photos/home.rs#L368-L451)
- [NIP-68 Specification](https://github.com/nostr-protocol/nips/blob/master/68.md)
- [NoorNote 1.3.0](https://github.com/77elements/noornote/releases/tag/v1.3.0)

**Mentioned in:**
- [Newsletter #52: NIP-35: torrent index entries that contain no torrent files](/en/newsletters/2026-12-09-newsletter/#nip-35)
- [Newsletter #52: NIP Deep Dive: Media metadata outside relays: NIP-68 and NIP-35](/en/newsletters/2026-12-09-newsletter/#media-metadata-outside-relays)
- [Newsletter #52: NIP-68: picture events that reference hashed external images](/en/newsletters/2026-12-09-newsletter/#nip-68)
- [Newsletter #33: Tagged releases](/en/newsletters/2026-07-29-newsletter/#tagged-releases)

**See also:**
- [Blossom Protocol](/en/topics/blossom/)
- [NIP-94: File Metadata](/en/topics/nip-94/)
