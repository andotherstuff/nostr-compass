---
title: "NIP-98: HTTP Auth"
date: 2026-03-25
draft: false
categories:
  - NIPs
  - Authentication
---

NIP-98 defines HTTP authentication using Nostr events. It allows servers to verify a client's Nostr identity on standard HTTP requests without passwords, API keys, or OAuth flows.

## How It Works

When a client needs to authenticate an HTTP request, it creates a kind 27235 event. This event contains the target URL and HTTP method in its tags, binding the authentication to a specific request.

```json
{
  "id": "<64-char hex>",
  "pubkey": "<64-char hex>",
  "created_at": 1742860800,
  "kind": 27235,
  "tags": [
    ["u", "https://files.example.com/upload"],
    ["method", "POST"],
    ["payload", "<sha256-hash-of-request-body>"]
  ],
  "content": "",
  "sig": "<128-char hex>"
}
```

The client signs this event, base64-encodes it, and sends it in the HTTP `Authorization` header with the `Nostr` scheme:

```
Authorization: Nostr <base64-encoded-signed-event>
```

The server decodes the event, verifies the signature, checks that the URL and method match the actual request, and confirms the timestamp is recent. If all checks pass, the server knows which Nostr pubkey made the request.

The optional `payload` tag contains a SHA-256 hash of the request body, which prevents the auth event from being reused with different content. The timestamp check (servers typically reject events older than a few minutes) prevents replay attacks.

## Use Cases

Blossom servers use NIP-98 to authenticate file uploads and deletions, tying stored media to a specific Nostr identity. Routstr uses it for per-request HTTP API access control with npub-level RBAC — admins grant roles to pubkeys and the relay enforces them on every signed request. Sprout replaced its entire Bearer token auth system with NIP-98 for git transport and REST relay access. Clave uses it to authenticate proxy pairing calls between the iOS signer and its relay proxy. Alby Hub uses NIP-98-derived authentication for its admin API. Nostr.build uses it for upload authorization.

---

**Primary sources:**

- [NIP-98 Specification](https://github.com/nostr-protocol/nips/blob/master/98.md) - HTTP Auth
- [Hanami for Android](https://github.com/Letdown2491/hanami-android) - native kind 27235 session handshake
- [Formstr Drive 0.0.2](https://github.com/formstr-hq/formstr-drive/releases/tag/v0.0.2) - authenticated file deletion
- [swift-nostr 0.7.0](https://github.com/yysskk/swift-nostr/releases/tag/0.7.0) - Swift HTTP-authentication support
- [Zap Cooking PR #599](https://github.com/zapcooking/frontend/pull/599) - scanner authentication bound to the request body
- [rust-nostr HTTP DELETE support](https://github.com/nostrdevkit/nostr/pull/1535)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#2ro-floonet-strfry)

- [Newsletter #53: Nostream 3.18.0](/en/newsletters/2026-12-16-newsletter/#cameri-nostream)

- [Newsletter #52: rust-nostr](/en/newsletters/2026-12-09-newsletter/#rust-nostr-nostr)
- [Newsletter #52: Remedy](/en/newsletters/2026-12-09-newsletter/#derekross-remedy)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#humansinstitute-ambulando-android)
- [Newsletter #47: Buzz agent credential routes](/en/newsletters/2026-11-04-newsletter/#buzz-defines-owner-authorized-agent-credential-routes)
- [Newsletter #46: Nostr WoT Extension](/en/newsletters/2026-10-28-newsletter/#nostr-wot-extension)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#tollbooth-dpyc)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #41: Buzz adds authenticated relay moderation controls](/en/newsletters/2026-09-23-newsletter/#buzz-adds-authenticated-relay-moderation-controls)
- [Newsletter #39: Wingman App joins browsing, signing, and files](/en/newsletters/2026-09-09-newsletter/#wingman-app-joins-browsing-signing-and-files)
- [Newsletter #15](/en/newsletters/2026-03-25-newsletter/)
- [Newsletter #22: NIP-98 Deep Dive](/en/newsletters/2026-05-13-newsletter/#nip-deep-dive-nip-98-http-auth)
- [Newsletter #31: NIP Deep Dive, NIP-99 and Gamma Markets (Shopstr's NIP-98 auth parser test coverage)](/en/newsletters/2026-07-15-newsletter/#nip-deep-dive-nip-99-and-the-gamma-markets-commerce-extension)
- [Newsletter #33: Lead stories](/en/newsletters/2026-07-29-newsletter/#top-stories)
- [Newsletter #36: Zap Cooking binds admin routes to signed requests and encrypts stored wallet connections](/en/newsletters/2026-08-19-newsletter/#zap-cooking-binds-admin-routes-to-signed-requests-and-encrypts-stored-wallet-connections)
- [Newsletter #38: nostream and Zap Cooking](/en/newsletters/2026-09-02-newsletter/#nostream-expands-relay-side-dvm-routing-and-authenticated-operation)
- [Newsletter #42: Buzz HTTP authorization](/en/newsletters/2026-09-30-newsletter/#buzz-extends-its-relays-channel-and-identity-controls)
