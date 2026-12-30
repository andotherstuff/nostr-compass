---
title: "NIP-55: Android Signer Application"
date: 2025-12-17
draft: false
categories:
  - Signing
  - Mobile
---

NIP-55 defines how Android apps request signing and encryption operations from a separate signer application. It gives Android clients a native alternative to browser extensions and remote bunkers.

## How It Works

NIP-55 uses two Android mechanisms:

- **Intents** for foreground flows with explicit user approval
- **Content resolvers** for background flows after the user grants persistent permission

The usual connection flow starts with `get_public_key`. The signer returns both the user pubkey and the signer package name, and the client is expected to cache both. Repeating `get_public_key` in background loops is a common implementation mistake the spec explicitly warns against.

## Key Operations

- **get_public_key** - Retrieve the user's pubkey and signer package name
- **sign_event** - Sign a Nostr event
- **nip04_encrypt/decrypt** - Encrypt or decrypt NIP-04 messages
- **nip44_encrypt/decrypt** - Encrypt or decrypt NIP-44 messages
- **decrypt_zap_event** - Decrypt zap-related event payloads

## Security and UX Notes

NIP-55 keeps keys on-device, but it still depends on Android app boundaries and signer permission handling. Content resolver support gives a much smoother UX than repeated intent prompts, but only after the user has granted durable approval to that client.

For web apps on Android, NIP-55 is less ergonomic than NIP-46. Browser-based flows cannot receive direct background responses the way native Android apps can, so many implementations fall back to callback URLs, clipboard transfer, or manual paste.

The [December 3 Unix socket signing proposal](https://github.com/nostr-protocol/nips/pull/2565) adopts a similar account-selection model for local desktop programs. Each request would identify its selected account, and the proposal defines ways to check a login and disconnect. This remains a separate open proposal.

---

**Primary sources:**
- [Unix socket signing proposal](https://github.com/nostr-protocol/nips/pull/2565)
- [NIP-55 Specification](https://github.com/nostr-protocol/nips/blob/master/55.md)
- [Hanami for Android](https://github.com/Letdown2491/hanami-android) - native signer bridge for authenticated Blossom sessions
- [GitWorkshop July 27 release](https://primal.net/e/869e01f9a74d98f468a66f3b83865d198a82cc718c1db36324398b1b88a17c60) - Android signer login for repository collaboration

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#greenart7c3-amber)
- [Newsletter #54: AQSTR for Android 2.0.0](/en/newsletters/2026-12-23-newsletter/#aqstr-com-aqstr-mobile-app)

- [Newsletter #53: NIP-82 asset declarations](/en/newsletters/2026-12-16-newsletter/#nip-deep-dive-nip-82)

- [Newsletter #52: Amber](/en/newsletters/2026-12-09-newsletter/#greenart7c3-amber)
- [Newsletter #52: Unchain](/en/newsletters/2026-12-09-newsletter/#lwb89dev-unchain)
- [Newsletter #52: Kinko](/en/newsletters/2026-12-09-newsletter/#gitraijin-kinko)
- [Newsletter #52: Unix Socket Signing Proposal Adds Accounts](/en/newsletters/2026-12-09-newsletter/#nostr-protocol-nips-2565)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#greenart7c3-amber)
- [Newsletter #48: Keep Android separates NIP-55 approvals](/en/newsletters/2026-11-11-newsletter/#keep-android)
- [Newsletter #46: Amethyst](/en/newsletters/2026-10-28-newsletter/#amethyst)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#custid)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#cambium)
- [Newsletter #37: Postr launches as a small Android composer](/en/newsletters/2026-08-26-newsletter/#postr-launches-as-a-small-android-composer)
- [Newsletter #1: Releases](/en/newsletters/2025-12-17-newsletter/#releases)
- [Newsletter #2: News](/en/newsletters/2025-12-24-newsletter/#news)
- [Newsletter #2: NIP Updates](/en/newsletters/2025-12-24-newsletter/#nip-updates)
- [Newsletter #3: December Recap](/en/newsletters/2025-12-31-newsletter/#december-recap-five-years-of-nostr-decembers)
- [Newsletter #4: NIP Updates](/en/newsletters/2026-01-07-newsletter/#nip-updates)
- [Newsletter #11: NIP Deep Dive](/en/newsletters/2026-02-25-newsletter/#nip-deep-dive-nip-55-android-signer-application)
- [Newsletter #13: Samizdat v1.0.0-alpha](/en/newsletters/2026-03-11-newsletter/#samizdat-v100-alpha)
- [Newsletter #27: NIP deep dive: NIP-55 (Android Signer Application)](/en/newsletters/2026-06-17-newsletter/#nip-deep-dive-nip-55-android-signer-application)
- [Newsletter #31: Cambium v0.3.2 pairs with Heartwood as a keyless NIP-55 signer](/en/newsletters/2026-07-15-newsletter/#cambium-v032-pairs-with-heartwood-as-a-keyless-nip-55-signer)
- [Newsletter #33: Lead stories](/en/newsletters/2026-07-29-newsletter/#top-stories)
- [Newsletter #34: nostr-mill and nostrord signer updates](/en/newsletters/2026-08-05-newsletter/#top-stories)
- [Newsletter #36: Amber 6.5.0 closes a relay-auth confused deputy and encrypts stored secrets](/en/newsletters/2026-08-19-newsletter/#amber-650-closes-a-relay-auth-confused-deputy-and-encrypts-stored-secrets)

**See also:**
- [NIP-46: Nostr Connect](/en/topics/nip-46/)

- [Newsletter #42: Mangatsu and Noteds Android signing](/en/newsletters/2026-09-30-newsletter/#mangatsu-and-noteds-reach-android)
