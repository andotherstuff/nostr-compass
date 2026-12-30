---
title: "NIP-86: Relay Management API"
date: 2026-04-01
draft: false
categories:
  - Relays
  - Protocol
---

NIP-86 defines a JSON-RPC interface for relay management, letting authorized clients send administrative commands to relays over a standardized API. Relay operators can ban or allow pubkeys, manage access lists, and query relay state without relay-specific tooling.

## How It Works

The management API uses JSON-RPC-like requests over HTTP on the same URI as the relay websocket endpoint. Requests use the `application/nostr+json+rpc` content type and authenticate with a [NIP-98](/en/topics/nip-98/) (HTTP Auth) signed event in the `Authorization` header. The relay verifies the requesting pubkey against its admin list before executing commands.

Available methods include banning and allowing pubkeys, listing banned users, and querying relay configuration. The standardized interface means a single client implementation can manage any NIP-86-compatible relay.

A [September 2026 merge](https://github.com/nostr-protocol/nips/pull/2408) added `listclaims`, `createclaim`, and `deleteclaim` for the NIP-43 invite codes a relay accepts. A relay operator can issue and revoke those claims through the same management interface. Support remains optional for individual relay implementations.

## Implementations

- [Amethyst](https://github.com/vitorpamplona/amethyst) - Android client with NIP-86 relay management UI (v1.07.0+)

---

**Primary sources:**
- [NIP-86 Specification](https://github.com/nostr-protocol/nips/blob/master/86.md)
- [Amethyst v1.07.0](https://github.com/vitorpamplona/amethyst/releases/tag/v1.07.0) - Client-side NIP-86 support
- [PR #2039](https://github.com/vitorpamplona/amethyst/pull/2039) - Relay management user search dialog
- [Citrine PR #150](https://github.com/greenart7c3/Citrine/pull/150) - Android NIP-86 relay management
- [NIP-86 claim management merge](https://github.com/nostr-protocol/nips/pull/2408)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#ngit-newlay-ui)

- [Newsletter #54: Nostream adds event moderation](/en/newsletters/2026-12-23-newsletter/#cameri-nostream)

- [Newsletter #53: Nostream 3.18.0](/en/newsletters/2026-12-16-newsletter/#cameri-nostream)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#vaalrl-cinderous-sdk)
- [Newsletter #46: nosfry](/en/newsletters/2026-10-28-newsletter/#nosfry)
- [Newsletter #16: Amethyst ships relay management](/en/newsletters/2026-04-01-newsletter/#amethyst-ships-pinned-notes-relay-management-and-request-to-vanish)
- [Newsletter #33: Unreleased app/client changes](/en/newsletters/2026-07-29-newsletter/#in-development)
- [Newsletter #36: Citrine 3.1.0 turns a phone relay into a group host and a site host](/en/newsletters/2026-08-19-newsletter/#citrine-310-turns-a-phone-relay-into-a-group-host-and-a-site-host)
- [Newsletter #41: Relay clear and list methods](/en/newsletters/2026-09-23-newsletter/#nip-86-adds-clear-and-list-methods-for-relay-management)
- [Newsletter #42: invite-code management](/en/newsletters/2026-09-30-newsletter/#nip-86-adds-invite-code-management-for-relay-administrators)

**See also:**
- [NIP-11: Relay Information Document](/en/topics/nip-11/)
- [NIP-98: HTTP Auth](/en/topics/nip-98/)
- [NIP-42: Authentication of Clients to Relays](/en/topics/nip-42/)
