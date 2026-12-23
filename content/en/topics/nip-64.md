---
title: "NIP-64 Chess Game Records"
date: 2026-12-23
draft: false
categories:
  - Game
  - Protocol
---

NIP-64 defines `kind 64` events for publishing chess games as PGN databases. A signed record describes play and identifies its publisher, leaving opponent co-signatures and live match protocols outside the spec.

## How it works

Publishers export strict PGN in `content` for board rendering and replay. Readers accept permissive input and check PGN syntax and legal moves, because relay validation is optional. Events may include an `alt` tag.

## Implementations

- [Sifaka Chess](https://sifaka.live/games/chess/) publishes standard `kind 64` public snapshots separately from live invitations and privately encrypted games.
- [dart_nostr](https://pub.dev/documentation/dart_nostr/latest/nostr_nips_nip64_nip64/) provides a PGN model exposing ordered tag pairs and movetext.

---

**Primary sources:**

- [NIP-64 draft specification](https://github.com/nostr-protocol/nips/blob/master/64.md)
- [Sifaka Chess](https://sifaka.live/games/chess/)
- [dart_nostr PGN model](https://pub.dev/documentation/dart_nostr/latest/nostr_nips_nip64_nip64/)
- [Published kind 64 test record (Argutus Book)](https://primal.net/e/nevent1qqs9rqy6hltvqjdrjqh9z940vdde7zj6ljsl3rjla4wfq6j6nj0za4gpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhg6gqz0z)

**Mentioned in:**

- [Nostr Compass #54 (December 23, 2026)](/en/newsletters/2026-12-23-newsletter/#nip-64)
