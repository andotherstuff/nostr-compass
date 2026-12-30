---
title: "NIP-40: Expiration Timestamp"
date: 2025-12-17
draft: false
categories:
  - Protocol
---

NIP-40 defines an expiration tag that tells relays when an event should be deleted.

## How It Works

Events include an `expiration` tag with a Unix timestamp:

```json
["expiration", "1734567890"]
```

After this time, relays should delete the event and refuse to serve it.

## Why It Matters

- Ephemeral content that should disappear after a set time
- Time-limited offers or announcements
- Listing expiration in marketplaces (e.g., Shopstr)
- Reducing relay storage requirements

Expiration is a retention hint, not a revocation system. It helps align relay behavior around stale content, but it does not guarantee erasure once another relay, client, or archive has already copied the event.

## Trust and Security Notes

- Relays are not required to honor expiration (but most do)
- Clients should not rely on expiration for security-critical content deletion
- Once content is fetched by another client, it may be cached or re-published
- Expiration does not hide that an event existed. Event ids, quotes, or off-relay copies may still survive after the timestamp passes

---

**Primary sources:**
- [NIP-40 Specification](https://github.com/nostr-protocol/nips/blob/master/40.md)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#greenart7c3-amber)

- [Newsletter #53: Getupcha lists public audio and video rooms](/en/newsletters/2026-12-16-newsletter/#kojira-getupcha)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#nbd-wtf-nostr-tools)
- [Newsletter #48: NoorNote expiring notes](/en/newsletters/2026-11-11-newsletter/#noornote)
- [Newsletter #46: nosfry](/en/newsletters/2026-10-28-newsletter/#nosfry)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nip-37-draft-wraps)
- [Newsletter #1: News](/en/newsletters/2025-12-17-newsletter/#news)
- [Newsletter #3: Notable Code Changes](/en/newsletters/2025-12-31-newsletter/#rust-nostr-library)
- [Newsletter #24: MDK Disappearing Messages](/en/newsletters/2026-05-28-newsletter/)
- [Newsletter #30: NIP Deep Dive](/en/newsletters/2026-07-08-newsletter/#nip-deep-dive-nip-40-expiration-timestamp)
- [Newsletter #34: Concord disappearing messages](/en/newsletters/2026-08-05-newsletter/#concord-community-planes)
- [Newsletter #38: Mostro](/en/newsletters/2026-09-02-newsletter/#mostro-validates-signed-orders-before-expensive-work-and-preserves-order-audit-events)
- [Newsletter #42: Road-event proposal](/en/newsletters/2026-09-30-newsletter/#road-event-reports-seek-a-shared-nostr-format)

- [Newsletter #50: Algia adds expiry to posts and replies](/en/newsletters/2026-11-25-newsletter/#mattn-algia)

**See also:**
- [NIP-01: Basic Protocol](/en/topics/nip-01/)
