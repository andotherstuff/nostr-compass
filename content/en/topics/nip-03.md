---
title: "NIP-03: OpenTimestamps Attestations for Events"
date: 2026-10-28
draft: false
categories:
  - Protocol
---

NIP-03 describes how to publish an [OpenTimestamps](https://opentimestamps.org/) proof for a Nostr event. The current proof is evidence that the event id was committed by the time of a particular Bitcoin block.

**Warning:** the current specification is labelled `draft`, `optional` and `unrecommended`. Its header says it is vulnerable to one specific attack and needs an update. Treat the format as a historical reference. Avoid using it for new work until the specification is revised.

## How It Works

A proof is published as a separate kind 1040 event. Its `e` tag names the target event id, with a relay URL, and its `k` tag records the target event's kind. The OpenTimestamps proof must prove the target event id itself as its digest. The id is not hashed again.

The `content` holds the full `.ots` file, base64-encoded, with at least one Bitcoin attestation. The specification recommends exactly one attestation and no pending attestations, which add bytes without helping verification.

A verifier fetches the kind 1040 event, decodes its content and checks the proof against Bitcoin. A valid proof shows the event id was committed by the attested block. This gives an upper bound on when the unsigned event data existed, independent of the claimed `created_at` value. The current proof establishes neither the presence of the author's signature at that time nor the truth of the event's content.

## Proposed revisions

A [December 4 proposal](https://github.com/nostr-protocol/nips/pull/2569) would bind a versioned attestation to the event's signature as well as its id. The proposal is open; the current NIP remains unrecommended.

A separate [December 3 proposal](https://github.com/nostr-protocol/nips/pull/2568) describes optional Bitcoin block-height metadata. An optional block hash can establish an earliest possible time, complementing the upper bound provided by OpenTimestamps. A height without a hash remains self-reported metadata. This proposal is also open.

## History

An [October 11, 2023 commit](https://github.com/nostr-protocol/nips/commit/09ffb951c69343312486aaff2726dca04bc42f6e) changed where proofs live. Before it, a proof was an `ots` field attached to the event itself. After it, each proof is a separate kind 1040 event that points to its target.

## Primary Sources

- [Proposed block-height timestamps](https://github.com/nostr-protocol/nips/pull/2568)
- [Proposed signature-bound OpenTimestamps attestation revision](https://github.com/nostr-protocol/nips/pull/2569)
- [Current NIP-03 specification](https://github.com/nostr-protocol/nips/blob/master/03.md)
- [October 11, 2023 commit moving proofs to kind 1040 events](https://github.com/nostr-protocol/nips/commit/09ffb951c69343312486aaff2726dca04bc42f6e)

## Mentioned in Newsletters

- [Newsletter #53: NIP-03 timestamp draft aligns its digest with Inkan](/en/newsletters/2026-12-16-newsletter/#nostr-protocol-nips-2569)

- [Newsletter #52: Bitcoin Block-Height Timestamps Proposal](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2568)
- [Newsletter #52: OpenTimestamps Attestation Binding Revision](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2569)
- [Newsletter #46 (2026-10-28): October 2023, events carry evidence and requests for work](/en/newsletters/2026-10-28-newsletter/#october-2023-events-carry-evidence-and-requests-for-work)

## See Also

- [NIP-01: Basic Protocol](/en/topics/nip-01/)
