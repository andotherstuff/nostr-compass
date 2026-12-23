# Compass publication log for 2026-12-23

Issue: Nostr Compass #54
Draft PR: https://github.com/andotherstuff/nostr-compass/pull/223
Deployed page: https://nostrcompass.org/en/newsletters/2026-12-23-newsletter/

## Publication prerequisites

- Quality composite SHA-256 `b1100c40318ca73c4c695ede748f9917e02f32fc33efb492f9ac3cb174a5c120`
- Feedback snapshot SHA-256 `e637f3c7761b0002a16da4cae2bacf7c84d43453214d0c599f7c309b2fc6edf0`
- Edition authorization SHA-256 `f6fc176de07b641ac2a2f2d5a61f592e2afdcd92a3430367ac81c22d82cf8530`

## Merge and deployment

- PR #223 merged into `main` as merge commit `720ba8a`.
- GitHub Pages workflow https://github.com/andotherstuff/nostr-compass/actions/runs/51379851175 concluded `success`.
- The canonical URL returned HTTP 200 and contained `Nostr Compass #54`.

## Nostr publication

- Kind 30023 event ID: `c75cc5db797911f46340e4f8fee18acab54094d02c624435126dbb6d25fb1341`
  - `d` tag `newsletter-54`, `published_at` `1798042862` (2026-12-23T16:21:02Z)
  - Banner image https://image.nostr.build/fbf98ad0d8f84fd6b60fd920c0364df3549ea7a2e0ca16a159202a2cd87b8baf.png
- Kind 1 event ID: `0b52af3b3e21e59c93e1bd199ec7f4a77371686f1a7432f0de52abbb7fae77df`
  - Created at `1798042889` (2026-12-23T16:21:29Z)
- Article: https://njump.me/naddr1qvzqqqr4gupzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyxhwumn8ghj7mn0wvhxcmmvqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqqddejhwumvv468getj956nghufss9
- Announcement: https://njump.me/nevent1qgs8wk257uc5zyjgnf9znmrf9dersm7kp0xwkqcg6s33q84f08zh4qqpp4mhxue69uhkummn9ekx7mqpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqpqpdf27we7y8jeeylph5vea3l55aehz6r0rf6r9ux7224mklawwl0sfntj8z
- Signed events and receipts: `publish/out/54/`; ledger entry in `publish/published.json`.

### Broadcast fan-out

This edition targeted 19 relays. The article was accepted by 10 and the announcement by 13.

Rejections and failures:

- article, `wss://nostr.sathoarder.com`: invalid: event too large: 99026
- article, `wss://wot.nostr.party`: socket: error:10000458:SSL routines:OPENSSL_internal:TLSV1_ALERT_UNRECOGNIZED_NAME
- article, `wss://nostr.oxtr.dev`: blocked
- article, `wss://nostr.data.haus`: invalid: event too large: 99026
- article, `wss://relay.mostr.pub`: socket: Unexpected server response: 301
- article, `wss://relay.damus.io`: socket: Unexpected server response: 503
- article, `wss://relay.nostr.com`: invalid: event too large: 99026
- article, `wss://nos.lol`: socket: Opening handshake has timed out
- article, `wss://nostr.mom`: socket: Opening handshake has timed out
- announcement, `wss://wot.nostr.party`: socket: error:10000458:SSL routines:OPENSSL_internal:TLSV1_ALERT_UNRECOGNIZED_NAME
- announcement, `wss://relay.damus.io`: socket: Unexpected server response: 503
- announcement, `wss://nostr.oxtr.dev`: blocked
- announcement, `wss://relay.mostr.pub`: socket: Unexpected server response: 301
- announcement, `wss://nos.lol`: socket: Opening handshake has timed out
- announcement, `wss://nostr.mom`: socket: Opening handshake has timed out

`wss://nos.lol` is also an `naddr` hint relay, so that hint will not resolve there until the event is rebroadcast.

`wss://sendit.nosflare.com` is a write-only NIP-66 blaster; acceptance counts as fan-out and is excluded from readback evidence.

### Independent readback

Exact-id queries against the 18 durable configured relays after broadcast:

- both events returned by 9: `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://offchain.pub`, `wss://relay.ditto.pub`, `wss://relay.illuminodes.com`, `wss://nostr.hifish.org`, `wss://nostr.bitcoiner.social`, `wss://relay.nos.social`
- only the announcement returned by `wss://nostr.data.haus`
- only the announcement returned by `wss://relay.nostr.com`
- only the announcement returned by `wss://nostr.sathoarder.com`
- neither event returned by: `wss://nos.lol`, `wss://nostr.mom`, `wss://relay.mostr.pub`, `wss://wot.nostr.party`, `wss://nostr.oxtr.dev`, `wss://relay.damus.io`

The signed events are archived to the untracked local store at `data/newsletter_workspace/published/2026-12-23_30023.json` and `data/newsletter_workspace/published/2026-12-23_1.json`, byte-identical to `publish/out/54/event.json` and `publish/out/54/announcement.json`.

GATE: PASS (merge and deploy verified; article accepted by 10/19 and announcement by 13/19 configured relays; exact-id readback article=9, announcement=12, floor=5)
