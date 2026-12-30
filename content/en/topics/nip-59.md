---
title: "NIP-59: Gift Wrap"
date: 2025-12-17
draft: false
categories:
  - Privacy
  - Protocol
---

NIP-59 defines gift wrap, a way to encapsulate an event so relays and outside observers do not learn the real sender from the outer event they receive.

## Structure

A gift-wrapped event has three layers:

1. **Rumor** - The target event without a signature.
2. **Seal** (kind `13`) - The rumor encrypted to the recipient and signed by the real sender.
3. **Gift Wrap** (kind `1059`) - The seal encrypted again and signed by a random one-time key.

The seal must have empty tags. The outer gift wrap usually carries the recipient `p` tag so relays can route it.

## What It Hides

Gift wrap hides the sender from relays and network observers because the outer event is signed by a disposable key. The recipient, however, can still decrypt the inner seal and learn which long-term key signed it. So the privacy gain is metadata protection on the transport layer, not anonymity from the recipient.

The spec also recommends randomizing wrapper timestamps and, when possible, using relays that require authentication and only serve wrapped events to the intended recipient. Without those relay behaviors, recipient metadata can still leak.

## Operational Notes

Gift wrap is not a messaging protocol by itself. Other protocols, such as private messaging systems, use it as a building block.

Relays may choose not to store wrapped events for long because they are not publicly useful. The spec also allows proof-of-work on the outer wrapper when implementations want extra spam resistance.

## Use Cases

- Private direct messages (NIP-17)
- Friends-only notes (NIP-FR proposal)
- Push notification payloads (NIP-9a proposal)
- Any scenario requiring sender privacy from the network

---

**Primary sources:**

- [NIP-59 Specification](https://github.com/nostr-protocol/nips/blob/master/59.md)
- [PR #2399](https://github.com/nostr-protocol/nips/pull/2399) - proposal to reject standalone seals
- [Post-quantum Welcome envelopes](https://github.com/marmot-protocol/marmot/pull/553)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#lonniev-homedata-agent)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#fiatjaf-relayer)

- [Newsletter #52: Marmot Draft Defines Post-Quantum Welcome Envelopes](/en/newsletters/2026-12-09-newsletter/#marmot-protocol-marmot-553)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#formstr-hq-nail)
- [Newsletter #47: Post-quantum signature and gift-wrap limits](/en/newsletters/2026-11-04-newsletter/#post-quantum-event-signatures-gain-exact-validation-rules)
- [Newsletter #46: October 2025: Collaboration Updates and Private-Message Metadata](/en/newsletters/2026-10-28-newsletter/#october-2025-collaboration-updates-and-private-message-metadata)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nomisma)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#mdk)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #37: nostr-tools binds gift-wrap rumors to their seals](/en/newsletters/2026-08-26-newsletter/#nostr-tools-binds-gift-wrap-rumors-to-their-seals)
- [Newsletter #8: NIP Deep Dive](/en/newsletters/2026-02-04-newsletter/#nip-deep-dive-nip-59-gift-wrap)
- [Newsletter #1: News](/en/newsletters/2025-12-17-newsletter/#news)
- [Newsletter #1: NIP Updates](/en/newsletters/2025-12-17-newsletter/#nip-updates)
- [Newsletter #3: December Recap](/en/newsletters/2025-12-31-newsletter/#december-recap-five-years-of-nostr-decembers)
- [Newsletter #12: Open PRs](/en/newsletters/2026-03-04-newsletter/#open-prs-and-project-updates)
- [Newsletter #31: Amethyst ships a clean-room Concord implementation](/en/newsletters/2026-07-15-newsletter/#amethyst-ships-a-clean-room-concord-implementation-for-end-to-end-encrypted-communities)
- [Newsletter #33: Protocol work and NIP updates](/en/newsletters/2026-07-29-newsletter/#protocol-and-spec-work)
- [Newsletter #35: Pact brings mutually consented agent bonds to Nostr](/en/newsletters/2026-08-12-newsletter/#pact-brings-mutually-consented-agent-bonds-to-nostr)
- [Newsletter #36: Mostro moves dispute chat off gift wrap](/en/newsletters/2026-08-19-newsletter/#mostro-moves-dispute-chat-off-gift-wrap)
- [Newsletter #38: Divine Mobile](/en/newsletters/2026-09-02-newsletter/#divine-mobile-makes-wrapped-direct-message-deletion-and-signing-deterministic)
- [Newsletter #42: Mostro gift wraps](/en/newsletters/2026-09-30-newsletter/#mostro-removes-its-first-generation-daemon-transport)

**See also:**
- [NIP-17: Private Direct Messages](/en/topics/nip-17/)
