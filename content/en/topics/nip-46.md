---
title: "NIP-46: Nostr Connect"
date: 2025-12-17
draft: false
categories:
  - Signing
  - Protocol
---

NIP-46 defines remote signing over Nostr relays. A client talks to a separate signer, often called a bunker, so signing keys can stay outside the app the user is actively using.

## How It Works

1. The client generates a local keypair used only for the bunker session.
2. The connection is established with either a `bunker://` or `nostrconnect://` URI.
3. Client and signer exchange encrypted kind `24133` request and response events over relays.
4. After connecting, the client calls `get_public_key` to learn the actual user pubkey it is signing for.

## Connection Methods

- **bunker://** - Signer-initiated connection
- **nostrconnect://** - Client-initiated connection via QR code or deep link

`nostrconnect://` flows include a required shared secret so the client can verify that the first response really came from the intended signer. That prevents simple connection spoofing.

## Supported Operations

- `sign_event` - Sign an arbitrary event
- `get_public_key` - Retrieve the user's pubkey from the signer
- `nip04_encrypt/decrypt` - NIP-04 encryption operations
- `nip44_encrypt/decrypt` - NIP-44 encryption operations
- `switch_relays` - Ask the signer for an updated relay set

Many implementations also use permission strings such as `sign_event:1` or `nip44_encrypt` during setup so the signer can approve a narrow scope instead of full access.

## Relay and Trust Model

NIP-46 moves private keys out of the client, but it does not remove trust from the signer. The signer can approve, deny, or delay requests, and it sees every operation the client asks it to perform. Relay choice also matters because the protocol depends on request and response delivery over relays both sides can reach.

The `switch_relays` method exists so the signer can move the session to a different relay set over time. Clients that ignore it will work less reliably when signer relay preferences change.

---

**Primary sources:**
- [NIP-46 Specification](https://github.com/nostr-protocol/nips/blob/master/46.md)
- [swift-nostr 0.7.0](https://github.com/yysskk/swift-nostr/releases/tag/0.7.0) - remote signer API coverage
- [Nosnya remote-signer source](https://github.com/kojira/nosnya/commit/dc2c481383d3e9431d6b45823e91240a17bd2b4e)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#gitraijin-kinko-desktop)
- [Newsletter #54: AQSTR for Android 2.0.0](/en/newsletters/2026-12-23-newsletter/#aqstr-com-aqstr-mobile-app)

- [Newsletter #54: Amber transfers app permissions](/en/newsletters/2026-12-23-newsletter/#greenart7c3-amber)

- [Newsletter #53: NIP-82 asset declarations](/en/newsletters/2026-12-16-newsletter/#nip-deep-dive-nip-82)

- [Newsletter #52: Nosra / Nosnya](/en/newsletters/2026-12-09-newsletter/#kojira-nosra)
- [Newsletter #52: sigport](/en/newsletters/2026-12-09-newsletter/#sandwichfarm-sigport)
- [Newsletter #52: Unchain](/en/newsletters/2026-12-09-newsletter/#lwb89dev-unchain)
- [Newsletter #52: Kinko](/en/newsletters/2026-12-09-newsletter/#gitraijin-kinko)
- [Newsletter #52: nostr-bunker-relay](/en/newsletters/2026-12-09-newsletter/#nogringo-nostr-bunker-relay)
- [Newsletter #51: diVine restores signer subscriptions](/en/newsletters/2026-12-02-newsletter/#divinevideo-divine-mobile)
- [Newsletter #51: White Noise remote signing](/en/newsletters/2026-12-02-newsletter/#marmot-protocol-mdk)
- [Newsletter #50: Amber shares relay subscriptions](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber)
- [Newsletter #50: zsp-nsd bridges a USB signer over localhost](/en/newsletters/2026-11-25-newsletter/#zsp-nsd)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#marmot-protocol-whitenoise)
- [Newsletter #48: Amber local relay for on-phone bunker clients](/en/newsletters/2026-11-11-newsletter/#amber)
- [Newsletter #47: swift-nostr-client remote signer handshakes](/en/newsletters/2026-11-04-newsletter/#swift-nostr-client)
- [Newsletter #46: Amethyst](/en/newsletters/2026-10-28-newsletter/#amethyst)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#my-signet)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#amethyst)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #41: nostter ties remote signing to the active session](/en/newsletters/2026-09-23-newsletter/#nostter-ties-remote-signing-to-the-active-session)
- [Newsletter #39: cal.emre.xyz publishes NIP-52 appointment availability](/en/newsletters/2026-09-09-newsletter/#calemrexyz-publishes-nip-52-appointment-availability)
- [Newsletter #37: Shopstr keeps remote-signer and wallet secrets out of browser storage](/en/newsletters/2026-08-26-newsletter/#shopstr-keeps-remote-signer-and-wallet-secrets-out-of-browser-storage)
- [Newsletter #1: Notable Code Changes](/en/newsletters/2025-12-17-newsletter/#amethyst-android)
- [Newsletter #3: December Recap](/en/newsletters/2025-12-31-newsletter/#december-recap-five-years-of-nostr-decembers)
- [Newsletter #4: Primal Android Becomes a Full Signing Hub](/en/newsletters/2026-01-07-newsletter/#primal-android-becomes-a-full-signing-hub)
- [Newsletter #12: NDK Collaborative Events and NIP-46 Timeout](/en/newsletters/2026-03-04-newsletter/#ndk-collaborative-events-and-nip-46-timeout)
- [Newsletter #19: NipLock signer support](/en/newsletters/2026-04-22-newsletter/#niplock-ships-a-nip-17-based-password-manager)
- [Newsletter #19: Forgesworn Heartwood signer](/en/newsletters/2026-04-22-newsletter/#forgesworn-publishes-a-29-repo-cryptographic-toolkit-for-nostr)
- [Newsletter #19: Flotilla Aegis NIP-46 login](/en/newsletters/2026-04-22-newsletter/#flotilla-173-and-174-add-kind-9-wrapping-for-richer-nip-29-rooms)
- [Newsletter #27: NIP deep dive: NIP-46 (Nostr Connect)](/en/newsletters/2026-06-17-newsletter/#nip-deep-dive-nip-46-nostr-connect)
- [Newsletter #31: Vector v0.4.0 moves Group Chats from Marmot to Concord, and Amethyst ships its own Concord client days later](/en/newsletters/2026-07-15-newsletter/#vector-v040-moves-group-chats-from-marmot-to-concord-and-amethyst-ships-its-own-concord-client-days-later)
- [Newsletter #31: n_cord v1.1 adds NSEC Bunker support](/en/newsletters/2026-07-15-newsletter/#n_cord-v11-adds-nsec-bunker-support)
- [Newsletter #32: News](/en/newsletters/2026-07-22-newsletter/#zapstore-110-makes-the-device-key-portable-and-adds-background-auto-updates)
- [Newsletter #33: Tagged releases](/en/newsletters/2026-07-29-newsletter/#tagged-releases)
- [Newsletter #35: Tagged releases](/en/newsletters/2026-08-12-newsletter/#tagged-releases)
- [Newsletter #36: Amber 6.5.0 closes a relay-auth confused deputy and encrypts stored secrets](/en/newsletters/2026-08-19-newsletter/#amber-650-closes-a-relay-auth-confused-deputy-and-encrypts-stored-secrets)
- [Newsletter #38: Zap Cooking](/en/newsletters/2026-09-02-newsletter/#zap-cooking-scopes-bunker-relays-and-signs-paid-endpoints)

- [Newsletter #40: Keycast 2.0.0-rc.1 remote signer](/en/newsletters/2026-09-16-newsletter/#keycast-publishes-its-rebuilt-signer-release-candidate)
- [Newsletter #42: Conduit remote signing](/en/newsletters/2026-09-30-newsletter/#conduit-advances-checkout-after-relay-acceptance)

- [Newsletter #51: My Signet improves remote signer recovery](/en/newsletters/2026-12-02-newsletter/#forgesworn-signet-app)

**See also:**
- [NIP-55: Android Signer](/en/topics/nip-55/)
