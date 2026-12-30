---
title: "NIP-65: Relay List Metadata"
date: 2026-01-13
draft: false
categories:
  - Protocol
  - Discovery
---

NIP-65 defines kind 10002 events that advertise which relays a user prefers for reading and writing. This metadata helps other users and clients locate your content across the distributed relay network, enabling the "outbox model" that distributes load and improves censorship resistance.

## Structure

A relay list is a replaceable event (kind 10002) containing `r` tags for each relay the user wants to advertise. The event replaces any previous relay list from the same pubkey.

```json
{
  "id": "a1b2c3d4e5f6...",
  "pubkey": "abcd1234...",
  "created_at": 1736726400,
  "kind": 10002,
  "tags": [
    ["r", "wss://relay.damus.io", "read"],
    ["r", "wss://nos.lol"],
    ["r", "wss://relay.nostr.band", "write"]
  ],
  "content": "",
  "sig": "sig1234..."
}
```

Each `r` tag contains a relay WebSocket URL and an optional marker indicating how the user interacts with that relay. The `read` marker means the user consumes events from this relay, so others should publish there to reach the user. The `write` marker means the user publishes to this relay, so others should subscribe there to see the user's content. Omitting the marker indicates both read and write.

The `content` field is empty for relay list events.

## The Outbox Model

NIP-65 enables a decentralized content distribution pattern called the "outbox model." Users publish to their preferred relays and clients discover where to read each user's content.

When Alice wants to find Bob's posts, her client first fetches Bob's kind 10002 event from any relay that has it. She then extracts the relays Bob marked for `write` since those are where he publishes. Her client subscribes to those relays for Bob's events. When Alice wants to send Bob a direct message, her client looks for his `read` relays instead and publishes the message there.

Clients following the outbox model maintain connections to relays listed in their followed users' NIP-65 events. As they discover new accounts, they dynamically connect to new relays. Relays that appear in multiple followed users' lists get prioritized since connecting to them serves more of the user's social graph.

This architecture improves censorship resistance because no single relay needs to store or serve everyone's content. If one relay goes offline or blocks a user, their content remains available on their other listed relays.

## Routing behavior

NIP-65 changes relay selection from a hardcoded client default into user-published routing metadata. Clients adapt to each account's published read and write preferences.

It also shifts complexity to clients. To use the outbox model well, a client needs relay caching, retry logic, and fallback behavior when a relay list is missing or stale. The spec improves discoverability, but it does not remove the need for good relay selection heuristics.

## Relationship to Relay Hints

NIP-65 complements the relay hints found throughout other NIPs. When you tag someone with `["p", "pubkey", "wss://hint.relay"]`, the hint tells clients where to look for that specific reference. NIP-65 provides the authoritative, user-controlled list of preferred relays, while hints offer shortcuts embedded in individual events for faster discovery.

For private messaging, NIP-65 is not the whole story. Public content routing uses kind 10002, but modern private messaging stacks often rely on separate inbox metadata such as [NIP-17](/en/topics/nip-17/) relay lists so users can keep DM routing distinct from public posting relays.

## Proposed public archive relays

The [December 6 archive relay list proposal](https://github.com/nostr-protocol/nips/pull/2573) lets authors opt in to advertising public relays that retain their history, independently of their read and write relay lists. It is a proposed separate event type; the kind assignment is tentative and the list does not guarantee complete history.

## Best Practices

Keep your relay list current since stale entries pointing to defunct relays make you harder to find. Include at least two or three relays for redundancy so that if one relay goes offline, your content remains accessible through the others.

Avoid listing too many relays. When you list ten or fifteen relays, every client that wants to fetch your content must connect to all of them, slowing down their experience and increasing load across the network. A focused list of three to five well-chosen relays serves you better than an exhaustive list that burdens everyone who follows you.

Mix general-purpose relays with any specialized relays you use. For instance, you might list a popular general relay like `wss://relay.damus.io`, a relay focused on your geographic region, and a relay for a specific community you participate in.

## Observed Adoption

[Nostrology's relay observatory](https://dev.nostrolo.gy/relays) aggregates each profile's latest kind `10002` event and separates relay entries by read, write, or combined use. Its sortable table and distribution charts expose both relay concentration and the long tail of published relay URLs. NIP-65 records preferences and does not probe endpoints, so these counts do not establish whether a listed relay is reachable or compliant.

---

**Primary sources:**
- [Proposed public author archive relay list](https://github.com/nostr-protocol/nips/pull/2573)
- [NIP-65 Specification](https://github.com/nostr-protocol/nips/blob/master/65.md)
- [Nostrology relay observatory](https://dev.nostrolo.gy/relays) - Aggregated kind `10002` relay-list adoption and role counts

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#flox1an-nostube)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#nip34-discovery-26-nostrauction-prototype)

- [Newsletter #53: T-Post 0.8.15](/en/newsletters/2026-12-16-newsletter/#toddsmith456-t-post)
- [Newsletter #52: CustID](/en/newsletters/2026-12-09-newsletter/#custid)
- [Newsletter #52: Author Archive Relay List Separates Public History From Outbox](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2573)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#imattau-ncc-browser)
- [Newsletter #48: Streets separates outbox relay budgets](/en/newsletters/2026-11-11-newsletter/#streets)
- [Newsletter #46: Linky](/en/newsletters/2026-10-28-newsletter/#linky)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nappletsoy)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#ants)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#nip-deep-dive-nip-05-and-nip-24)
- [Newsletter #39: Nostr Implementation Possibilities](/en/newsletters/2026-09-09-newsletter/#nostr-implementation-possibilities)
- [Newsletter #38: Voca 1.0 reads verified Nostr notes and subscriptions aloud on Android](/en/newsletters/2026-09-02-newsletter/#voca-10-reads-verified-nostr-notes-and-subscriptions-aloud-on-android)
- [Newsletter #37: Postr launches as a small Android composer](/en/newsletters/2026-08-26-newsletter/#postr-launches-as-a-small-android-composer)
- [Newsletter #5: NIP Deep Dive](/en/newsletters/2026-01-13-newsletter/#nip-65-relay-list-metadata)
- [Newsletter #12: Outbox Model Benchmarks](/en/newsletters/2026-03-04-newsletter/)
- [Newsletter #19: Wisp inbox-relay broadcasting](/en/newsletters/2026-04-22-newsletter/#wisp-v0180-beta-adds-normie-mode-for-you-feed-and-nip-29-group-config)
- [Newsletter #32: Tagged releases](/en/newsletters/2026-07-22-newsletter/#amber-v630-groups-bunker-signing-approvals-and-adds-expert-list-support)
- [Newsletter #33: Nostrology relay-list adoption](/en/newsletters/2026-07-29-newsletter/#nostrology-maps-relay-list-concentration-from-published-nip-65-events)
- [Newsletter #36: Nail brings email onto Nostr as gift-wrapped events](/en/newsletters/2026-08-19-newsletter/#nail-brings-email-onto-nostr-as-gift-wrapped-events)

- [Newsletter #40: LibreNostr routes feeds through author write relays](/en/newsletters/2026-09-16-newsletter/#librenostr-0517-routes-feeds-through-author-write-relays)
- [Newsletter #42: September 2023 relay lists](/en/newsletters/2026-09-30-newsletter/#september-2023-clients-grow-up-around-relay-discovery-and-metadata)

**See also:**
- [NIP-11: Relay Information](/en/topics/nip-11/)
- [NIP-17: Private Direct Messages](/en/topics/nip-17/)
