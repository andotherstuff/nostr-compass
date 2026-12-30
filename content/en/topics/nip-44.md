---
title: "NIP-44: Encrypted Payloads"
date: 2025-12-31
draft: false
categories:
  - NIP
  - Cryptography
  - Privacy
---

NIP-44 defines a versioned encryption standard for Nostr payloads, replacing the flawed NIP-04 encryption scheme with modern cryptographic primitives.

## How It Works

NIP-44 version 2 uses a multi-step encryption process:

1. **Key Agreement**: Each party uses their own private key and the peer's public key in secp256k1 ECDH to derive the same shared secret
2. **Key Derivation**: HKDF-extract with SHA256 and salt `nip44-v2` creates a conversation key
3. **Per-Message Keys**: HKDF-expand derives ChaCha key, nonce, and HMAC key from a random nonce
4. **Padding**: Content is padded to hide message length
5. **Encryption**: ChaCha20 encrypts the padded content
6. **Authentication**: HMAC-SHA256 provides message integrity

The output is a versioned base64 payload that goes inside a normal signed Nostr event. The spec requires clients to validate the outer NIP-01 event signature before decrypting the inner NIP-44 payload.

## Cryptographic Choices

- **ChaCha20** over AES: Faster, better multi-key attack resistance
- **HMAC-SHA256** over Poly1305: Polynomial MACs are easier to forge
- **SHA256**: Consistent with existing Nostr primitives
- **Versioned Format**: Allows future algorithm upgrades

## Security Properties

- **Authenticated Encryption**: Messages cannot be tampered with
- **Length Hiding**: Padding obscures message size
- **Conversation Keys**: Same key for ongoing conversations reduces computation
- **Audited**: Cure53 security audit found no exploitable vulnerabilities

## Implementation Notes

NIP-44 is not a drop-in replacement for NIP-04 payloads. It defines an encryption format, not a direct-message event kind. Protocols such as [NIP-17](/en/topics/nip-17/) and [NIP-59](/en/topics/nip-59/) define how encrypted payloads are used in actual message flows.

The [version 2 plaintext format](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/44.md) accepts UTF-8 text from 1 to 4,294,967,295 bytes. Lengths below 65,536 bytes use a two-byte prefix. Larger inputs use a six-byte prefix. Applications can set smaller resource limits. Arbitrary binary data needs an encoding or a different container format.

## Limitations

NIP-44 does not provide:
- **Forward Secrecy**: Compromised keys expose past messages
- **Post-Compromise Security**: Recovery after key compromise
- **Deniability**: Messages are provably signed by specific keys
- **Metadata Hiding**: Relay architecture limits privacy

For high-security needs, NIP-104 (double ratchet) or MLS-based protocols like Marmot offer stronger guarantees.

## History

NIP-44 revision 3 was merged in December 2023 following an independent Cure53 security audit. It forms the cryptographic foundation for NIP-17 private DMs and NIP-59 gift wrapping.

---

**Primary sources:**

- [NIP-44 Specification](https://github.com/nostr-protocol/nips/blob/master/44.md)
- [NIP-44 Reference Implementations](https://github.com/paulmillr/nip44)
- [Cure53 Audit Report](https://cure53.de/audit-report_nip44-implementations.pdf)
- [swift-nostr 0.7.0](https://github.com/yysskk/swift-nostr/releases/tag/0.7.0) - strict NIP-44 test vectors
- [pakstr 0.3.1](https://git.nostrdev.com/stuff/pakstr/releases/tag/v0.3.1) - Android encryption support
- [Device pairing PR #2328](https://github.com/nostr-protocol/nips/pull/2328) - encrypted one-time device transfer channel
- [Private location PR #2309](https://github.com/nostr-protocol/nips/pull/2309) - recipient-specific encrypted location payloads
- [noble-ciphers 2.5.0](https://github.com/paulmillr/noble-ciphers/releases/tag/2.5.0)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#humansinstitute-ambulando-android)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#forgesworn-kithmoot)
- [Newsletter #53: NIP-82 asset declarations](/en/newsletters/2026-12-16-newsletter/#nip-deep-dive-nip-82)
- [Newsletter #52: noble-ciphers](/en/newsletters/2026-12-09-newsletter/#paulmillr-noble-ciphers)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#dmnyc-sidecar)
- [Newsletter #47: Post-quantum signature and encryption limits](/en/newsletters/2026-11-04-newsletter/#post-quantum-event-signatures-gain-exact-validation-rules)
- [Newsletter #46: Conduit](/en/newsletters/2026-10-28-newsletter/#conduit)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#nomisma)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#meiso)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #39: Nostr Implementation Possibilities](/en/newsletters/2026-09-09-newsletter/#nostr-implementation-possibilities)
- [Newsletter #37: Infans encrypts family tracking and co-parent sync over Nostr](/en/newsletters/2026-08-26-newsletter/#infans-encrypts-family-tracking-and-co-parent-sync-over-nostr)
- [Newsletter #4: NIP Deep Dive](/en/newsletters/2026-01-07-newsletter/#nip-44-versioned-encryption)
- [Newsletter #3: December 2023](/en/newsletters/2025-12-31-newsletter/#december-2023-ecosystem-maturation)
- [Newsletter #3: December 2024](/en/newsletters/2025-12-31-newsletter/#december-2024-protocol-advancement)
- [Newsletter #12: Marmot](/en/newsletters/2026-03-04-newsletter/#marmot-development-kit-ships-first-public-release)
- [Newsletter #13: Vector](/en/newsletters/2026-03-11-newsletter/#vector-v032-ships-nip-77-negentropy-sync-and-mls-improvements)
- [Newsletter #19: nostter NIP-44 migration](/en/newsletters/2026-04-22-newsletter/#nostter-adds-nip-44-encryption-across-people-lists-bookmarks-and-mutes)
- [Newsletter #19: nowhere encrypts Nostr traffic](/en/newsletters/2026-04-22-newsletter/#nowhere-encodes-full-websites-into-url-fragments-and-routes-orders-through-nostr)
- [Newsletter #27: Signet v1.11.0 patches a NIP-17 admin-command signature bypass](/en/newsletters/2026-06-17-newsletter/#signet-v1-11-0-patches-a-nip-17-admin-command-signature-bypass)
- [Newsletter #33: Tagged releases](/en/newsletters/2026-07-29-newsletter/#tagged-releases)
- [Newsletter #35: Tagged releases](/en/newsletters/2026-08-12-newsletter/#tagged-releases)
- [Newsletter #36: nwc-kit keeps a wallet-connect client on one encryption version](/en/newsletters/2026-08-19-newsletter/#nwc-kit-keeps-a-wallet-connect-client-on-one-encryption-version)
- [Newsletter #38: Mostro](/en/newsletters/2026-09-02-newsletter/#mostro-validates-signed-orders-before-expensive-work-and-preserves-order-audit-events)

**See also:**
- [NIP-04: Encrypted Direct Messages (deprecated)](/en/topics/nip-04/)
- [NIP-17: Private Direct Messages](/en/topics/nip-17/)
- [NIP-59: Gift Wrap](/en/topics/nip-59/)
- [NIP-104: Double Ratchet Encryption](/en/topics/nip-104/)
- [MLS: Message Layer Security](/en/topics/mls/)
