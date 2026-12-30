---
title: "NIP-01: Basic Protocol"
date: 2025-12-17
draft: false
categories:
  - Protocol
---

NIP-01 defines the base event model and relay protocol that the rest of Nostr builds on. If a client, relay, or library speaks Nostr at all, it starts here.

## How It Works

Events are the only object type in Nostr. Profiles, notes, reactions, relay lists, and many application-specific payloads all use the same seven-field envelope:

- **id**: SHA256 hash of the serialized event (unique identifier)
- **pubkey**: The creator's public key (32-byte hex, secp256k1)
- **created_at**: Unix timestamp
- **kind**: Integer categorizing the event type
- **tags**: Array of arrays for metadata
- **content**: The payload (interpretation depends on kind)
- **sig**: Schnorr signature proving authenticity

The event `id` is the SHA256 hash of the serialized event data, not an arbitrary identifier. That matters in practice: changing any field, including a tag order or timestamp, produces a different event and requires a new signature.

## Kinds

Kinds determine how relays store and handle events:

- **Regular events** (1, 2, 4-44, 1000-9999): Stored normally, all versions kept
- **Replaceable events** (0, 3, 10000-19999): Only the latest per pubkey is kept
- **Ephemeral events** (20000-29999): Not stored, just forwarded to subscribers
- **Addressable events** (30000-39999): Latest per pubkey + kind + `d` tag combination

Core kinds include: 0 (user metadata), 1 (text note), and 3 (follow list).

## Client-Relay Communication

Clients communicate with relays over WebSocket connections using JSON arrays:

**Client to relay:**
- `["EVENT", <event>]` - Publish an event
- `["REQ", <sub-id>, <filter>, ...]` - Subscribe to events
- `["CLOSE", <sub-id>]` - End a subscription

**Relay to client:**
- `["EVENT", <sub-id>, <event>]` - Deliver matching event
- `["EOSE", <sub-id>]` - End of stored events (now streaming live)
- `["OK", <event-id>, <true|false>, <message>]` - Accept/reject acknowledgment
- `["NOTICE", <message>]` - Human-readable message

In practice, most higher-level NIPs do not change the transport layer. They define new event kinds, tags, or interpretation rules while still using the same `EVENT`, `REQ`, and `CLOSE` messages from NIP-01.

## Filters

Filters specify which events to retrieve, with fields including `ids`, `authors`, `kinds`, `#e`/`#p`/`#t`, `since`, `until`, and `limit`. Conditions inside one filter use AND logic. Multiple filters inside one `REQ` use OR logic.

## Interop Notes

Two details cause many implementation bugs. First, clients should expect different relays to return different subsets of history without a global ordering guarantee. Second, replaceable and addressable events mean "latest" is part of the protocol model, so clients need deterministic rules for picking the newest valid event when several relays disagree.

---

**Primary sources:**
- [Rotatable identity proposal](https://github.com/nostr-protocol/nips/pull/2566)
- [Alternative binary protocol migration proposal](https://github.com/nostr-protocol/nips/pull/2567)
- [Opt-in HTML note proposal](https://github.com/nostr-protocol/nips/pull/2570)
- [NIP-01 Specification](https://github.com/nostr-protocol/nips/blob/master/01.md)
- [Deterministic ordering commit](https://github.com/nostr-protocol/nips/commit/9c54549f1842245b842d8a66f3bade744da24189)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#nogringo-dumb-relay)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#sandwichfarm-nostr-watch)

- [Newsletter #53: Granary hashes NIP-01 event IDs over compact JSON](/en/newsletters/2026-12-16-newsletter/#snarfed-granary)
- [Newsletter #52: nostrwire](/en/newsletters/2026-12-09-newsletter/#darashi-nostrwire)
- [Newsletter #52: Rotatable Identities Proposal Separates Root and Working Keys](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2566)
- [Newsletter #52: Alternative Post-Quantum Proposal Uses a Migration Cutoff](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2567)
- [Newsletter #52: Opt-In HTML for Rich Notes](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2570)
- [Newsletter #51: GRAIN query limits](/en/newsletters/2026-12-02-newsletter/#0ceanslim-grain)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#nostr-protocol-nips-2540)
- [Newsletter #48: relay back-off hints proposed](/en/newsletters/2026-11-11-newsletter/#nip-01-relays-can-tell-clients-how-long-to-back-off)
- [Newsletter #47: NIP-01 signatures and public alt tags](/en/newsletters/2026-11-04-newsletter/#what-an-alt-tag-carries)
- [Newsletter #46: eventstore](/en/newsletters/2026-10-28-newsletter/#eventstore)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nostr-relay)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#nosvelte)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#nip-deep-dive-nip-05-and-nip-24)
- [Newsletter #39: Nostr Implementation Possibilities](/en/newsletters/2026-09-09-newsletter/#nostr-implementation-possibilities)
- [Newsletter #1: NIP Deep Dive](/en/newsletters/2025-12-17-newsletter/#nip-deep-dive-nip-01-and-nip-19)
- [Newsletter #19: NIP-67 EOSE completeness hint proposal](/en/newsletters/2026-04-22-newsletter/#nip-updates)
- [Newsletter #27: Clave 1.0 ships to the App Store](/en/newsletters/2026-06-17-newsletter/#clave-1-0-ships-to-the-app-store-with-push-woken-background-signing)
- [Newsletter #33: Six Years of Nostr Julys](/en/newsletters/2026-07-29-newsletter/#six-years-of-nostr-julys)
- [Newsletter #37: August 2023](/en/newsletters/2026-08-26-newsletter/#august-2023)
- [Newsletter #42: nostter event ordering](/en/newsletters/2026-09-30-newsletter/#nostter-improves-signer-checks-and-event-retrieval)

**See also:**
- [NIP-19: Bech32-Encoded Entities](/en/topics/nip-19/)
- [Kind Registry](/en/kind-registry/)
