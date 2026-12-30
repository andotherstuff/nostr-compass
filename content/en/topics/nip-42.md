---
title: "NIP-42: Authentication of clients to relays"
date: 2026-01-21
draft: false
categories:
  - NIPs
  - Authentication
---

NIP-42 defines how clients authenticate to relays. Relays can require authentication to provide access control, prevent abuse, or implement paid relay services.

## How It Works

The authentication flow begins when a relay sends an `AUTH` message to the client. This message contains a challenge string that the client must sign. The client creates a kind 22242 authentication event containing the challenge and signs it with their private key. The relay verifies the signature and challenge, then grants access.

```json
{
  "kind": 22242,
  "tags": [
    ["relay", "wss://relay.example.com"],
    ["challenge", "random-challenge-string"]
  ],
  "content": "",
  "pubkey": "<client_pubkey>",
  "created_at": 1736784000,
  "sig": "<signature>"
}
```

The challenge prevents replay attacks. The relay URL in the tags prevents the same signed event from being reused across different relays.

## Protocol Notes

Authentication is connection-scoped. A challenge stays valid for the duration of the connection, or until the relay sends a new one. The signed event is ephemeral and must not be broadcast as a normal event.

Relays that advertise `auth_required: true` in their [NIP-11 document](/en/topics/nip-11/) must send a challenge immediately after connection. Clients should wait for that challenge before sending requests or events. Relays that only protect some operations can challenge clients on demand.

The spec also defines machine-readable error prefixes. `auth-required:` means the client has not authenticated yet. `restricted:` means it did authenticate, but that pubkey still lacks permission for the requested action.

## Use Cases

Paid relays use NIP-42 to verify subscribers before granting access. Private relays use it to limit reads or writes to approved pubkeys. It also improves rate limiting because relays can track behavior per authenticated key instead of per IP address.

Combined with [NIP-11](/en/topics/nip-11/) metadata, clients can discover whether a relay supports NIP-42 before attempting protected queries. In practice, support is still uneven, so clients need a fallback path when a relay advertises NIP-42 but handles protected events incorrectly.

---

**Primary sources:**
- [NIP-42 Specification](https://github.com/nostr-protocol/nips/blob/master/42.md) - Authentication of clients to relays
- [algia 0.0.133](https://github.com/mattn/algia/releases/tag/v0.0.133) - relay pre-authentication

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#kojira-nosnya)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#forgesworn-signet-app)

- [Newsletter #53: Fire Wisp 1.3.14](/en/newsletters/2026-12-16-newsletter/#mptfire-wisp)
- [Newsletter #52: Nostr Vault](/en/newsletters/2026-12-09-newsletter/#btcforplebs-nostr-vault)
- [Newsletter #52: SkateSpots](/en/newsletters/2026-12-09-newsletter/#skatespots)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#dmnyc-sidecar)
- [Newsletter #47: nostream peer authentication](/en/newsletters/2026-11-04-newsletter/#nostream)
- [Newsletter #46: Nostr WoT Extension](/en/newsletters/2026-10-28-newsletter/#nostr-wot-extension)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nip-37-draft-wraps)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#amethyst)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#in-development)
- [Newsletter #39: Nostr Implementation Possibilities](/en/newsletters/2026-09-09-newsletter/#nostr-implementation-possibilities)
- [Newsletter #6: Relay Information Documents](/en/newsletters/2026-01-21-newsletter/#relay-information-documents-get-formalized)
- [Newsletter #9: Marmot Relay Status Testing](/en/newsletters/2026-02-11-newsletter/#nip-70-relay-support-critical-for-encrypted-messaging-security)
- [Newsletter #10: Nostr MCP Server](/en/newsletters/2026-02-18-newsletter/#nostr-mcp-server)
- [Newsletter #13: Relay AUTH Starts Reaching Real Apps](/en/newsletters/2026-03-11-newsletter/#relay-auth-starts-reaching-real-apps)
- [Newsletter #27: Citrine v3.0.0 ships Negentropy, NIP-42 AUTH, and onion-relay filtering](/en/newsletters/2026-06-17-newsletter/#citrine-v300-ships-negentropy-nip-42-auth-and-onion-relay-filtering)
- [Newsletter #32: NIP Deep Dive](/en/newsletters/2026-07-22-newsletter/#nip-deep-dive-nip-42-and-nip-43)
- [Newsletter #33: Tagged releases](/en/newsletters/2026-07-29-newsletter/#tagged-releases)
- [Newsletter #33: Unreleased app/client changes](/en/newsletters/2026-07-29-newsletter/#in-development)
- [Newsletter #36: Amber 6.5.0 closes a relay-auth confused deputy and encrypts stored secrets](/en/newsletters/2026-08-19-newsletter/#amber-650-closes-a-relay-auth-confused-deputy-and-encrypts-stored-secrets)
- [Newsletter #38: nostream](/en/newsletters/2026-09-02-newsletter/#nostream-expands-relay-side-dvm-routing-and-authenticated-operation)
- [Newsletter #38: NIP Updates](/en/newsletters/2026-09-02-newsletter/#nostr-implementation-possibilities)
- [Newsletter #42: September 2025 relay authentication](/en/newsletters/2026-09-30-newsletter/#september-2025-access-controls-and-payment-context-become-more-precise)

- [Newsletter #50: Mail by Form* waits for relay authentication](/en/newsletters/2026-11-25-newsletter/#formstr-hq-nail)

- [Newsletter #50: Trustroots and Nostroots authenticate a service identity](/en/newsletters/2026-11-25-newsletter/#trustroots-nostroots)

- [Newsletter #51: NIP-42 clarifies authentication challenge timing](/en/newsletters/2026-12-02-newsletter/#nip-42-authentication-timing)

**See also:**
- [NIP-11: Relay Information Document](/en/topics/nip-11/)
- [NIP-50: Search Capability](/en/topics/nip-50/)
