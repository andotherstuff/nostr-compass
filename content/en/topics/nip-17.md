---
title: "NIP-17: Private Direct Messages"
date: 2025-12-17
draft: false
categories:
  - Privacy
  - Messaging
---

NIP-17 defines private direct messages using NIP-59 gift wrapping for sender privacy. Unlike NIP-04 DMs, which expose the sender in the outer event, NIP-17 hides the sender from relays and casual observers.

## How It Works

Messages are wrapped in multiple encryption layers:
1. The actual message content lives in a rumor event of kind 14.
2. A seal encrypts that content to the recipient.
3. A gift wrap encrypts the seal again and publishes it from a disposable keypair.

The outer gift wrap uses a random, disposable keypair so relays and observers cannot determine who sent the message.

## Message Structure

- **Kind 14** - The actual DM content inside the wrapped layers
- **Kind 1059** - The outer gift wrap event published to relays
- Uses NIP-44 encryption for the payloads inside the wrapping flow
- The spec has been refined to better support interactive DM features such as reactions

## Security and Trust Model

- Relays cannot see the sender (hidden by gift wrap's disposable keypair)
- Recipient is visible (in the `p` tag of the gift wrap)
- Message timestamps are randomized within a window
- No visible threading or conversation grouping on the relay

The recipient still learns who sent the message after unwrapping it. NIP-17 hides sender identity from the network, not from the other participant. That is an important distinction when people describe it as "private DMs."

## Why It Matters

NIP-04 DMs encrypt content but leave metadata visible:
- Sender pubkey is public
- Recipient pubkey is in the `p` tag
- Timestamps are exact

NIP-17 hides the sender at the cost of more complex implementation.

That complexity buys a real privacy improvement. A relay can still see that a wrapped message is addressed to a recipient, but it cannot directly build a sender-recipient graph from outer event metadata the way it can with kind 4 messages.

## Interop Notes

NIP-17 also defines inbox relay lists for private messaging. Clients can publish a kind 10050 event so senders know which relays to target for DM delivery. Keeping DM relay routing separate from public content routing helps avoid publishing private traffic to the wrong places.

---

**Primary sources:**
- [NIP-17 Specification](https://github.com/nostr-protocol/nips/blob/master/17.md)
- [PR #2098](https://github.com/nostr-protocol/nips/pull/2098) - wording cleanup and reaction support update
- [Nostur 1.30.1](https://github.com/nostur-com/nostur-ios-public/releases/tag/1.30.1) - disappearing direct-message behavior
- [Code Call 0.2.66](https://github.com/tidley/nostr-codex-phone/releases/tag/v0.2.66) - encrypted remote-work requests and replies

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#chebizarro-nostrc)
- [Newsletter #54: Arduino Nostr 2.0.0](/en/newsletters/2026-12-23-newsletter/#lnbits-arduino-nostr)
- [Newsletter #54: MiniPod 2.0 for iPhone](/en/newsletters/2026-12-23-newsletter/#minipodnet-minipod)

- [Newsletter #53: LNbits Multirelay](/en/newsletters/2026-12-16-newsletter/#lnbits-multirelay)
- [Newsletter #52: Equinox](/en/newsletters/2026-12-09-newsletter/#newrizen-equinox)
- [Newsletter #52: Cladonia: Nostr Notifications](/en/newsletters/2026-12-09-newsletter/#nogringo-cladonia-app)
- [Newsletter #52: Mialuna](/en/newsletters/2026-12-09-newsletter/#lwb89dev-mialuna)
- [Newsletter #52: SkateSpots](/en/newsletters/2026-12-09-newsletter/#skatespots)
- [Newsletter #52: post](/en/newsletters/2026-12-09-newsletter/#imattau-post)
- [Newsletter #52: Fujin Air](/en/newsletters/2026-12-09-newsletter/#gitraijin-fujin-air)
- [Newsletter #52: nostr-dm-backup-delete](/en/newsletters/2026-12-09-newsletter/#mattn-nostr-dm-backup-delete)
- [Newsletter #52: nostr-radio-kit](/en/newsletters/2026-12-09-newsletter/#smartalb-nostr-radio-kit)
- [Newsletter #52: ona](/en/newsletters/2026-12-09-newsletter/#galetaire-ona)
- [Newsletter #51: Local assistant bridge](/en/newsletters/2026-12-02-newsletter/#smartalb-nostr-agent-bridge)
- [Newsletter #51: Bitchat direct messages](/en/newsletters/2026-12-02-newsletter/#permissionlesstech-bitchat)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#77elements-noornote)
- [Newsletter #47: Amethyst](/en/newsletters/2026-11-04-newsletter/#amethyst)
- [Newsletter #46: Emanator](/en/newsletters/2026-10-28-newsletter/#emanator)
- [Newsletter #44: MintRadar alerts](/en/newsletters/2026-10-14-newsletter/#mintradar)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #39: TWENTY ONE Companion 1.12.0 separates encrypted DMs from legacy chat](/en/newsletters/2026-09-09-newsletter/#twenty-one-companion-1120-separates-encrypted-dms-from-legacy-chat)
- [Newsletter #1: NIP Updates](/en/newsletters/2025-12-17-newsletter/#nip-updates)
- [Newsletter #2: News](/en/newsletters/2025-12-24-newsletter/#news)
- [Newsletter #3: December Recap](/en/newsletters/2025-12-31-newsletter/#december-recap-five-years-of-nostr-decembers)
- [Newsletter #3: Notable Code Changes](/en/newsletters/2025-12-31-newsletter/#shopstr-marketplace)
- [Newsletter #5: News](/en/newsletters/2026-01-13-newsletter/#news)
- [Newsletter #13: Vector](/en/newsletters/2026-03-11-newsletter/#vector-v032-ships-nip-77-negentropy-sync-and-mls-improvements)
- [Newsletter #19: NipLock password manager](/en/newsletters/2026-04-22-newsletter/#niplock-ships-a-nip-17-based-password-manager)
- [Newsletter #27: Signet v1.11.0 patches a NIP-17 admin-command signature bypass](/en/newsletters/2026-06-17-newsletter/#signet-v1110-patches-a-nip-17-admin-command-signature-bypass)
- [Newsletter #31: Bitcoin-Safe reaches Flathub, spotlighting its Nostr Sync & Chat plugin](/en/newsletters/2026-07-15-newsletter/#bitcoin-safe-reaches-flathub-spotlighting-its-nostr-sync--chat-plugin)
- [Newsletter #33: Lead stories](/en/newsletters/2026-07-29-newsletter/#top-stories)
- [Newsletter #36: NIPs](/en/newsletters/2026-08-19-newsletter/#nips)
- [Newsletter #37: nostr-tools binds gift-wrap rumors to their seals](/en/newsletters/2026-08-26-newsletter/#nostr-tools-binds-gift-wrap-rumors-to-their-seals)
- [Newsletter #38: Divine Mobile](/en/newsletters/2026-09-02-newsletter/#divine-mobile-makes-wrapped-direct-message-deletion-and-signing-deterministic)
- [Newsletter #42: Holoboard private messages](/en/newsletters/2026-09-30-newsletter/#holoboard-adds-nostr-promotion-commands-and-an-android-app)
- [Newsletter #48: LNbits security release ships NIP-17 notifications](/en/newsletters/2026-11-11-newsletter/#lnbits)

**See also:**
- [NIP-04: Encrypted Direct Messages (Deprecated)](/en/topics/nip-04/)
- [NIP-44: Encrypted Payloads](/en/topics/nip-44/)
- [NIP-59: Gift Wrap](/en/topics/nip-59/)
