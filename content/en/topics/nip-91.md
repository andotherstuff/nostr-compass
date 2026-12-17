---
title: "NIP-91: AND Operator for Filters"
date: 2026-03-04
draft: false
categories:
  - NIP
  - Protocol
---

The [open NIP-91 proposal](https://github.com/nostr-protocol/nips/pull/2252) adds AND matching for tag values in Nostr relay subscriptions. An earlier version merged on March 3, 2026, and the repository reverted it the following day.

## The Problem

Nostr's filter system ([NIP-01](/en/topics/nip-01/)) combines multiple values within a single tag filter using OR logic. If a client specifies two `p` tag values in a filter, the relay returns events matching either pubkey. There was no way to request events that reference both pubkeys simultaneously.

This forced clients to over-fetch events from relays and filter locally, increasing bandwidth use and processing time.

## How It Works

NIP-91 introduces AND semantics for tag arrays. When a client needs events matching all specified tag values, it can opt into intersection matching instead of the default union behavior.

That matters for queries such as "events that tag both participants in a conversation" or "events carrying two required labels at once." Before this change, relays could only answer the broader superset and leave the precise intersection to the client.

## Why It Matters

AND filters make relay-side indexes more useful. Clients can ask a relay for a smaller, already-relevant result set, which cuts down bandwidth and local post-processing. The gain is most noticeable on mobile clients and on queries over large tag-heavy datasets.

## Interop Notes

The [earlier proposal](https://github.com/nostr-protocol/nips/pull/1365) was numbered NIP-119 before renumbering. Implementations were reported in nostr-rs-relay, satellite-node, worker-relay and Applesauce. [Applesauce's current source implementation](https://github.com/hzrd149/applesauce/pull/127) identifies the open proposal when describing its compatibility path.

Clients should still expect mixed support while relay adoption catches up. A practical fallback is to keep the old client-side intersection path for relays that have not implemented the new semantics yet.

---

**Primary sources:**
- [PR #1365](https://github.com/nostr-protocol/nips/pull/1365)
- [March 4 revert](https://github.com/nostr-protocol/nips/commit/c0398b4)
- [Open NIP-91 proposal](https://github.com/nostr-protocol/nips/pull/2252)
- [Applesauce AND-filter compatibility](https://github.com/hzrd149/applesauce/pull/127)

**Mentioned in:**

- [Newsletter #53: Applesauce](/en/newsletters/2026-12-16-newsletter/#hzrd149-applesauce)
- [Newsletter #12: NIP Updates](/en/newsletters/2026-03-04-newsletter/#nip-updates)
- [Newsletter #13: NIP Updates](/en/newsletters/2026-03-11-newsletter/#nip-updates)

**See also:**
- [NIP-01: Basic Protocol](/en/topics/nip-01/)
