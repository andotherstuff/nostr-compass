# Compass publication log for 2026-12-30

Issue: Nostr Compass #55
Draft PR: https://github.com/andotherstuff/nostr-compass/pull/229
Deployed page: https://nostrcompass.org/en/newsletters/2026-12-30-newsletter/

## Publication prerequisites

- Quality composite SHA-256 `0932f9484d49cfafdb58eae83615943ba563eeb8a0db0b18e3f7b6f7b1406956`
- Feedback snapshot SHA-256 `d3a66cb1c7f4cfb1cc2e486f78db3591fedc67192d986d5dfd09db731a972681`
- Edition authorization SHA-256 `04c771cf926c7fff00d091bf3c0541f16de27f71f4b0849d071a392fb1ffc7ae`

## Merge and deployment

- PR #229 merged into `main` as merge commit `1711fa5`.
- GitHub Pages workflow https://github.com/andotherstuff/nostr-compass/actions/runs/52824969089 concluded `success`.
- The canonical URL returned HTTP 200 and contained `Nostr Compass #55`.

## Nostr publication

- Kind 30023 event ID: `8cf702d38c568a5762d9c4d65fc799e82c98aa4359f5aec4ca047e6588601307`
  - `d` tag `newsletter-55`, `published_at` `1798659536` (2026-12-30T19:38:56Z)
  - Banner image https://image.nostr.build/fbf98ad0d8f84fd6b60fd920c0364df3549ea7a2e0ca16a159202a2cd87b8baf.png
- Kind 1 event ID: `c84d10dbb16993ef4974a1d92312dca32e631b2ca9374bf8178885071a46f44b`
  - Created at `1798659582` (2026-12-30T19:39:42Z)
- Article: https://njump.me/naddr1qvzqqqr4gupzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqgjwaehxw309ahkvenrdpskjm3wwp6kyqqddejhwumvv468getj956n2vsqqhw
- Announcement: https://njump.me/nevent1qvzqqqqqqypzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqgjwaehxw309ahkvenrdpskjm3wwp6kyqpqepx3pka3dxf77jt558vjxyku5vhxxxev4ym5h7qh3zzswxjx739stx0tzd
- Signed events and receipts: `publish/out/55/`; ledger entry in `publish/published.json`.

### Broadcast fan-out

Five of twelve direct targets accepted the article. Twelve of seventeen accepted the announcement. Ditto also returned the article during readback, bringing the durable total to five.

#### Rejections and connection failures

- article, `wss://nostr.data.haus`: invalid: event too large: 180655
- article, `wss://relay.mostr.pub`: socket: Unexpected server response: 301
- article, `wss://wot.nostr.party`: socket: error:10000458:SSL routines:OPENSSL_internal:TLSV1_ALERT_UNRECOGNIZED_NAME
- article, `wss://relay.nostr.com`: invalid: event too large: 180655
- article, `wss://nostr.oxtr.dev`: blocked
- article, `wss://nos.lol`: socket: Opening handshake has timed out
- article, `wss://nostr.mom`: socket: Opening handshake has timed out
- announcement, `wss://nostr.oxtr.dev`: blocked
- announcement, `wss://wot.nostr.party`: socket: error:10000458:SSL routines:OPENSSL_internal:TLSV1_ALERT_UNRECOGNIZED_NAME
- announcement, `wss://relay.mostr.pub`: socket: Unexpected server response: 301
- announcement, `wss://nos.lol`: socket: Opening handshake has timed out
- announcement, `wss://nostr.mom`: socket: Opening handshake has timed out

`wss://sendit.nosflare.com` is a write-only NIP-66 blaster. Its acceptance counts toward fan-out.

### Independent readback

Exact ID queries covered sixteen durable relays.

- both events returned by 5: `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://offchain.pub`, `wss://relay.ditto.pub`
- only the announcement returned by `wss://nostr.data.haus`
- only the announcement returned by `wss://relay.nostr.com`
- only the announcement returned by `wss://nostr.bitcoiner.social`
- only the announcement returned by `wss://nostr.hifish.org`
- only the announcement returned by `wss://relay.illuminodes.com`
- only the announcement returned by `wss://relay.nos.social`
- neither event returned by: `wss://nos.lol`, `wss://nostr.mom`, `wss://relay.mostr.pub`, `wss://wot.nostr.party`, `wss://nostr.oxtr.dev`

GATE: PASS (merge and deploy verified; article accepted by 5/12 and announcement by 12/17 direct targets; exact-id readback article=5, announcement=11, floor=5)
