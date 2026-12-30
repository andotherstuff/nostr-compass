---
title: "NIP-77: Negentropy Reconciliation"
date: 2026-05-14
draft: false
categories:
  - NIPs
  - Sync
---

NIP-77 defines how Nostr relays and clients use the [Negentropy](/en/topics/negentropy/) set-reconciliation protocol to efficiently sync event sets, finding which events each side is missing without resending the full dataset.

## How It Works

Negentropy reconciliation runs over a WebSocket connection using a dedicated message type. The client and relay exchange compact range fingerprints over their sorted event sets, narrowing in on only the ranges that differ. Once the differences are identified, only the missing event IDs (and then the missing events themselves) are transferred.

NIP-77 standardizes the message framing so any client and relay that implement the spec can negotiate an efficient sync session. The protocol uses `NEG-OPEN`, `NEG-MSG`, and `NEG-CLOSE` message types over the existing Nostr WebSocket connection.

## Why It Matters

Traditional Nostr sync uses timestamp-based `since` filters, which can miss events due to clock drift, events with identical timestamps, or events arriving out of order. Negentropy compares actual event sets rather than relying on timestamps, giving a provably complete sync in significantly fewer round trips than naive polling.

This is especially useful for:
- Mobile clients catching up after going offline
- Relay-to-relay replication
- Local relay sync (as in Citrine's relay aggregator)

## Implementations

- [Citrine](https://github.com/greenart7c3/Citrine) — [PR #139](https://github.com/greenart7c3/Citrine/pull/139) added NIP-77 support for efficient set-reconciliation sync in the Android relay node
- [strfry](https://github.com/hoytech/strfry) — relay-side negentropy support
- [nostr-tools](https://github.com/nbd-wtf/nostr-tools) — client-side negentropy implementation

---

**Primary sources:**
- [NIP-77 Specification](https://github.com/nostr-protocol/nips/blob/master/77.md)
- [Negentropy protocol](https://github.com/hoytech/negentropy)
- [Amethyst PR #3747](https://github.com/vitorpamplona/amethyst/pull/3747) - closes a refusal-stalled reconciliation path

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#marmot-protocol-mdk)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#0ceanslim-grain)

- [Newsletter #53: Bigbrotr](/en/newsletters/2026-12-16-newsletter/#bigbrotr-bigbrotr)
- [Newsletter #52: SkateSpots](/en/newsletters/2026-12-09-newsletter/#skatespots)
- [Newsletter #52: Yawmiya](/en/newsletters/2026-12-09-newsletter/#nostrnative-yawmiya)
- [Newsletter #50: Quartz splits weekly score reconciliation by event count](/en/newsletters/2026-11-25-newsletter/#vitorpamplona-quartz)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#cameri-nostream)
- [Newsletter #48: nostr-social-graph bounded catch-up](/en/newsletters/2026-11-11-newsletter/#nostr-social-graph)
- [Newsletter #47: nostream outbound peer sync](/en/newsletters/2026-11-04-newsletter/#nostream)
- [Newsletter #46: nosfry](/en/newsletters/2026-10-28-newsletter/#nosfry)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nostream)
- [Newsletter #44: nostream reconciliation core](/en/newsletters/2026-10-14-newsletter/#nostream)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #22: Citrine v3.0.0-pre1](/en/newsletters/2026-05-13-newsletter/#citrine-v300-pre1-lands-built-in-tor-and-relay-aggregation)
- [Newsletter #27: Citrine v3.0.0 ships Negentropy, NIP-42 AUTH, and onion-relay filtering](/en/newsletters/2026-06-17-newsletter/#citrine-v300-ships-negentropy-nip-42-auth-and-onion-relay-filtering)
- [Newsletter #33: Unreleased app/client changes](/en/newsletters/2026-07-29-newsletter/#in-development)
- [Newsletter #38: NDK for Dart](/en/newsletters/2026-09-02-newsletter/#ndk-for-dart-fixes-negentropy-multi-relay-request-lifetimes-and-signature-verification)
- [Newsletter #42: Meshstr relay sync](/en/newsletters/2026-09-30-newsletter/#meshstr-experiments-with-a-permissionless-relay-mesh)

**See also:**
- [Negentropy](/en/topics/negentropy/)
