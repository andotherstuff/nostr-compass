---
title: "NIP-47: Nostr Wallet Connect"
date: 2025-12-17
draft: false
categories:
  - Wallet
  - Lightning
---

NIP-47 defines Nostr Wallet Connect, a protocol for letting a Nostr app talk to a remote Lightning wallet service without exposing the wallet's main credentials to every client.

## How It Works

A wallet service publishes a replaceable kind `13194` info event describing the methods and encryption modes it supports. A client connects using a `nostr+walletconnect://` URI that contains the wallet service pubkey, one or more relays, and a dedicated secret for that connection. Requests are sent as kind `23194` events and responses come back as kind `23195` events.

## Commands and Notifications

Common methods include `pay_invoice`, `pay_keysend`, `make_invoice`, `lookup_invoice`, `list_transactions`, `get_balance`, and `get_info`. Wallet services can also push notifications such as `payment_received`, `payment_sent`, and `hold_invoice_accepted`.

The spec originally grew several optional methods over time, but recent cleanup removed the `multi_` payment methods. In practice, interoperability is better when clients stick to the commands advertised by the wallet's info event instead of assuming a broad method set.

## Use Cases

- **Zapping** - Send sats to posts, profiles, or content creators
- **Payments** - Pay Lightning invoices from any Nostr app
- **Wallet UX separation** - Use one wallet service across many Nostr clients

## Security and Interop Notes

The connection URI contains a dedicated secret that the client uses for signing and encryption. That gives each app its own wallet identity, which helps both revocation and privacy. A wallet can cap spending, disable methods, or revoke one connection without affecting another.

NIP-44 is now the preferred encryption mode. The spec still documents NIP-04 fallback for older implementations, so clients need to inspect the wallet's advertised `encryption` tag instead of assuming every wallet has migrated.

---

**Primary sources:**
- [NIP-47 Specification](https://github.com/nostr-protocol/nips/blob/master/47.md)
- [PR #1913: Hold Invoice Support](https://github.com/nostr-protocol/nips/pull/1913)
- [PR #2210: Simplification](https://github.com/nostr-protocol/nips/pull/2210)
- [NIP-44 negotiation commit](https://github.com/nostr-protocol/nips/commit/f30a43bd37e08516923b96dd0d860122c9ffe04e)
- [Transaction-state commit](https://github.com/nostr-protocol/nips/commit/0595d438aaa163dd33ed00748026698a411a0861)
- [LaWallet NWC 2.0.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.0.0) - passkey-derived Nostr keys and a standalone NWC relay bridge
- [Nosnya NWC support](https://github.com/kojira/nosnya/commit/ea13c572b20e9e2f31116d9c009bab1b215781f5)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#dergigi-feather-desktop)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#org-fedimint-app)

- [Newsletter #53: NWC Lab](/en/newsletters/2026-12-16-newsletter/#ajaysehwal-nwc-check)

- [Newsletter #52: Nosra / Nosnya](/en/newsletters/2026-12-09-newsletter/#kojira-nosra)
- [Newsletter #52: Alby Hub](/en/newsletters/2026-12-09-newsletter/#getalby-hub)
- [Newsletter #52: Equinox](/en/newsletters/2026-12-09-newsletter/#newrizen-equinox)
- [Newsletter #52: Allod](/en/newsletters/2026-12-09-newsletter/#allod)
- [Newsletter #52: nwc-check](/en/newsletters/2026-12-09-newsletter/#ajaysehwal-nwc-check)
- [Newsletter #52: lightning-identity-startos](/en/newsletters/2026-12-09-newsletter/#start9-community-lightning-identity-startos)
- [Newsletter #52: nwc-telegram-paywall](/en/newsletters/2026-12-09-newsletter/#rolznz-nwc-telegram-paywall)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#zeusln-zeus)
- [Newsletter #47: Alby Hub wallet app migration and notifications](/en/newsletters/2026-11-04-newsletter/#alby-hub)
- [Newsletter #46: swift-nostr](/en/newsletters/2026-10-28-newsletter/#swift-nostr)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#zeus)
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#alby-hub)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#tagged-releases)
- [Newsletter #39: Primal Android 3.5.27 checks signer and wallet identity](/en/newsletters/2026-09-09-newsletter/#primal-android-3527-checks-signer-and-wallet-identity)
- [Newsletter #37: Shopstr keeps remote-signer and wallet secrets out of browser storage](/en/newsletters/2026-08-26-newsletter/#shopstr-keeps-remote-signer-and-wallet-secrets-out-of-browser-storage)
- [Newsletter #1: News](/en/newsletters/2025-12-17-newsletter/#news)
- [Newsletter #2: Releases](/en/newsletters/2025-12-24-newsletter/#releases)
- [Newsletter #3: December Recap](/en/newsletters/2025-12-31-newsletter/#december-recap-five-years-of-nostr-decembers)
- [Newsletter #8: NIP Deep Dive](/en/newsletters/2026-02-04-newsletter/#nip-deep-dive-nip-47-nostr-wallet-connect)
- [Newsletter #10: NIP Updates](/en/newsletters/2026-02-18-newsletter/#nip-updates)
- [Newsletter #13: Shopstr and Milk Market Open MCP Commerce Surfaces](/en/newsletters/2026-03-11-newsletter/#shopstr-and-milk-market-open-mcp-commerce-surfaces)
- [Newsletter #19: ShockWallet Nostr-native wallet sync](/en/newsletters/2026-04-22-newsletter/#shockwallet-ships-nostr-native-lightning-wallet-sync-and-multi-node-connections)
- [Newsletter #27: Alby Hub v1.23.0 fixes NIP-47 publish for deleted apps and switches Bitrefill to NWC](/en/newsletters/2026-06-17-newsletter/#alby-hub-v1230-fixes-nip-47-publish-for-deleted-apps-and-switches-bitrefill-to-nwc)
- [Newsletter #31: cdk v0.17.3 adds NIP-47 wallet-service support across cdk, cdk-nwc, and cdk-ffi](/en/newsletters/2026-07-15-newsletter/#cdk-v0173-adds-nip-47-wallet-service-support-across-cdk-cdk-nwc-and-cdk-ffi)
- [Newsletter #32: NIP Updates](/en/newsletters/2026-07-22-newsletter/#protocol-work-and-nip-updates)
- [Newsletter #33: Tagged releases](/en/newsletters/2026-07-29-newsletter/#tagged-releases)
- [Newsletter #33: Six Years of Nostr Julys](/en/newsletters/2026-07-29-newsletter/#six-years-of-nostr-julys)
- [Newsletter #35: Tagged releases](/en/newsletters/2026-08-12-newsletter/#tagged-releases)
- [Newsletter #36: Bray 3.0.0 and Toll Booth 6.0.0 move to a shared wallet-connect library](/en/newsletters/2026-08-19-newsletter/#bray-300-and-toll-booth-600-move-to-a-shared-wallet-connect-library)
- [Newsletter #38: Amethyst](/en/newsletters/2026-09-02-newsletter/#amethyst-ships-nip-84-highlights-and-fixes-two-relay-facing-failure-paths)

- [Newsletter #40: lookup_payment, BOLT12, and client-initiated connections merge](/en/newsletters/2026-09-16-newsletter/#nwc-adds-payment-lookup-and-bolt12-records)
- [Newsletter #41: NWC connection budget queries](/en/newsletters/2026-09-23-newsletter/#nwc-13-proposes-connection-budget-queries)
- [Newsletter #42: September 2025 wallet requests](/en/newsletters/2026-09-30-newsletter/#september-2025-access-controls-and-payment-context-become-more-precise)
- [Newsletter #48: NIP-47 logout method proposed](/en/newsletters/2026-11-11-newsletter/#nip-47-logout-method-proposed)

**See also:**
- [NIP-57: Zaps](/en/topics/nip-57/)
