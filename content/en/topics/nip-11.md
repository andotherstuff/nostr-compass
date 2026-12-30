---
title: "NIP-11: Relay Information Document"
date: 2025-12-17
draft: false
categories:
  - Relay
  - Protocol
---

NIP-11 defines how relays publish a machine-readable description of themselves, including claimed feature support, limits, and operator metadata.

## How It Works

Clients fetch relay information by making an HTTP GET request to the relay's WebSocket URL with an `Accept: application/nostr+json` header. The relay returns a JSON document describing its capabilities.

## Useful Fields

- **name** - Human-readable relay name
- **description** - What the relay is for
- **supported_nips** - List of claimed NIP support
- **limitation** - Restrictions like max message size, required auth, etc.
- **pubkey** - Relay operator public key when provided
- **contact** - Operator contact address

## Trust Model

NIP-11 is self-reported metadata. It tells you what a relay says about itself, not what it has proven in live traffic. That is still useful for discovery and UX, but clients should not treat `supported_nips` as ground truth without testing behavior.

A client selecting relays must test advertised behavior. A relay can claim NIP-50 search support and advertise a message limit even if live requests behave differently.

## Relay discovery

- Clients can check if a relay supports required features before connecting
- Discovery services can index relay capabilities
- Users can see relay policies before publishing

## Recent Spec Direction

The specification has been trimmed over time. Older optional fields such as `software`, `version`, privacy policy details, and retention metadata were removed after years of weak adoption. That makes current NIP-11 documents smaller and more realistic, but it also means clients should not expect rich policy metadata from relays.

[PR #2318](https://github.com/nostr-protocol/nips/pull/2318) proposes adding an optional `access_control` object to the relay information document, listing the relay's gating mode (open, invite, payment, allowlist) and any endpoint a client can use to request access. The field is advisory only, intended to let clients and directories filter gated relays out of public-discovery lists and show users upfront why a relay refuses writes.

The [December 6 STUN proposal](https://github.com/nostr-protocol/nips/pull/2572) would let relay information documents advertise STUN services for WebRTC connection setup. A listed endpoint is a discovery hint; it does not establish connectivity. The proposal remains open.

## Implementations

- [nostream PR #557](https://github.com/Cameri/nostream/pull/557) brings nostream to complete NIP-11 relay info parity.

---

**Primary sources:**
- [Proposed STUN advertisement](https://github.com/nostr-protocol/nips/pull/2572)
- [NIP-11 Specification](https://github.com/nostr-protocol/nips/blob/master/11.md)
- [PR #1764](https://github.com/nostr-protocol/nips/pull/1764) - relay identity field update
- [PR #1946](https://github.com/nostr-protocol/nips/pull/1946) - cleanup of rarely used fields
- [PR #2231](https://github.com/nostr-protocol/nips/pull/2231) - removal of deprecated fields
- [PR #2318](https://github.com/nostr-protocol/nips/pull/2318) - `access_control` field for gated-relay discovery
- [nostream PR #557](https://github.com/Cameri/nostream/pull/557) - Complete NIP-11 relay info parity

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#ngit-newlay-ui)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#marmot-protocol-mdk)

- [Newsletter #53: LNbits Multirelay](/en/newsletters/2026-12-16-newsletter/#lnbits-multirelay)
- [Newsletter #52: SkateSpots](/en/newsletters/2026-12-09-newsletter/#skatespots)
- [Newsletter #52: Relay Information Documents Could Advertise STUN Services](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2572)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#rnostr-rnostr)
- [Newsletter #47: nostream](/en/newsletters/2026-11-04-newsletter/#nostream)
- [Newsletter #46: strfry hardening and NIP-11 proposals](/en/newsletters/2026-10-28-newsletter/#strfry-hardening-and-nip-11-proposals)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#zaplite)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#nostream)
- [Newsletter #39: GRAIN 0.8.0-rc2 closes an acknowledged-but-not-stored path](/en/newsletters/2026-09-09-newsletter/#grain-080-rc2-closes-an-acknowledged-but-not-stored-path)
- [Newsletter #1: NIP Updates](/en/newsletters/2025-12-17-newsletter/#nip-updates)
- [Newsletter #13: NIP Updates](/en/newsletters/2026-03-11-newsletter/#nip-updates)
- [Newsletter #19: NIP Updates (`access_control` proposal)](/en/newsletters/2026-04-22-newsletter/#nip-updates)
- [Newsletter #27: Citrine v3.0.0 ships Negentropy, NIP-42 AUTH, and onion-relay filtering](/en/newsletters/2026-06-17-newsletter/#citrine-v3-0-0-ships-negentropy-nip-42-auth-and-onion-relay-filtering)
- [Newsletter #32: NIP Updates](/en/newsletters/2026-07-22-newsletter/#protocol-work-and-nip-updates)
- [Newsletter #38: nostream](/en/newsletters/2026-09-02-newsletter/#nostream-expands-relay-side-dvm-routing-and-authenticated-operation)

**See also:**
- [NIP-66: Relay Discovery and Liveness Monitoring](/en/topics/nip-66/)
