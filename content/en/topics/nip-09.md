---
title: "NIP-09: Event Deletion Request"
date: 2026-02-25
draft: false
categories:
  - Moderation
  - Protocol
---

NIP-09 defines a way for authors to request deletion of events they previously published. It is a relay-side deletion signal, not a network-wide erase function.

## How It Works

Users publish kind 5 events containing references to events they want deleted. Relays that support NIP-09 should stop serving matching events from the same author and may remove them from storage.

Deletion is a request, not a guarantee. Relays may ignore deletion requests, and events may already have propagated to relays that do not support deletion. Users should not rely on NIP-09 for privacy-sensitive content removal.

## Why It Matters

NIP-09 gives clients and relays a common way to express "this event should no longer appear," which is useful for accidental posts, wallet state rollover, and moderation workflows. But the author can only request deletion of their own events. It is not a general-purpose takedown mechanism for third-party content.

## Tradeoffs

The weak point is propagation. Once an event has been mirrored across multiple relays, deletion becomes best-effort. Some relays will delete it, some will tombstone it, and some will keep serving it indefinitely. Clients that present deletion as final are overstating what the protocol guarantees.

Another practical issue is references. Users and apps may still hold the deleted event locally, or quote it elsewhere, even after a compliant relay stops serving it.

---

**Primary sources:**
- [NIP-09 Specification](https://github.com/nostr-protocol/nips/blob/master/09.md)
- [Nosnya deletion handling](https://github.com/kojira/nosnya/commit/e9da55d31773801f07137a8bf7660e23754eeddd)

**Mentioned in:**

- [Newsletter #53: rust-nostr restores Cashu and LMDB interoperability](/en/newsletters/2026-12-16-newsletter/#rust-nostr-nostr)

- [Newsletter #52: Nosra / Nosnya](/en/newsletters/2026-12-09-newsletter/#kojira-nosra)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#chiefmonkeyart-torii-hibiki)
- [Newsletter #48: NIP-D9 deletion-resistant events](/en/newsletters/2026-11-11-newsletter/#nip-d9-proposes-events-that-resist-deletion)
- [Newsletter #47: Buzz atomic deletion changes](/en/newsletters/2026-11-04-newsletter/#buzz)
- [Newsletter #46: nosfry](/en/newsletters/2026-10-28-newsletter/#nosfry)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#marmot-multi-device-account-proposal)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#in-development)
- [Newsletter #11: NIP-60 Deep Dive](/en/newsletters/2026-02-25-newsletter/#nip-deep-dive-nip-60-cashu-wallet)
- [Newsletter #12: News](/en/newsletters/2026-03-04-newsletter/#news)
- [Newsletter #32: News](/en/newsletters/2026-07-22-newsletter/#indiesats-drops-its-publisher-role-and-relaunches-as-open-nostr-music-infrastructure)
- [Newsletter #33: Kairos 0.1.1 adds reminders and a local Astraea instruction](/en/newsletters/2026-07-29-newsletter/#kairos-011-adds-reminders-and-a-local-astraea-instruction)
- [Newsletter #35: Event Deletion Requests deep dive](/en/newsletters/2026-08-12-newsletter/#event-deletion-requests-nip-09)
- [Newsletter #37: August 2021](/en/newsletters/2026-08-26-newsletter/#august-2021)
- [Newsletter #38: Divine Mobile](/en/newsletters/2026-09-02-newsletter/#divine-mobile-makes-wrapped-direct-message-deletion-and-signing-deterministic)

- [Newsletter #50: Shopstr uses the target event kind when requesting deletions](/en/newsletters/2026-11-25-newsletter/#shopstr-eng-shopstr)

**See also:**
- [NIP-01: Basic Protocol](/en/topics/nip-01/)
- [NIP-60: Cashu Wallet](/en/topics/nip-60/)
