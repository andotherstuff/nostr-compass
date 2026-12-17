# Compass publication log for 2026-12-16

Issue: Nostr Compass #53
Draft PR: https://github.com/andotherstuff/nostr-compass/pull/220
Deployed page: https://nostrcompass.org/en/newsletters/2026-12-16-newsletter/

## Publication prerequisites

- Quality composite SHA-256 `51b1458ff7573c79eb6ed7a29afb5588da16cd2853f5dfd3aec433d064c70d8e`
- Feedback snapshot SHA-256 `bcfb53365dfd7b8da1263f0eaa362ad85ee7714203fefc8c297f94155be109d9`
- Edition authorization SHA-256 `29de35170663d174ac64f1e31157329b77810a7fa36e795b0d05d93266c66c4a`

## Merge and deployment

- PR #220 squash-merged into `main` as commit `ce98f1b`.
- GitHub Pages workflow https://github.com/andotherstuff/nostr-compass/actions/runs/50079043839 concluded `success`.
- The canonical URL returned HTTP 200 and contained `Nostr Compass #53`.

## Nostr publication

- Kind 30023 event ID: `58f012af9c222cf75bf697a4e9ed61659d2265017c2ed1422290e6ea933ee29e`
  - `d` tag `newsletter-53`, `published_at` `1797518725` (2026-12-17T14:45:25Z)
  - Banner image https://image.nostr.build/fbf98ad0d8f84fd6b60fd920c0364df3549ea7a2e0ca16a159202a2cd87b8baf.png
- Kind 1 event ID: `cac71eba1e5c51d66e1b7460734b4897b902b4c76f87659043a71dcb64767633`
  - Created at `1797518761` (2026-12-17T14:46:01Z)
- Article: https://njump.me/naddr1qvzqqqr4gupzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqg5waehxw309aex2mrp0yhxgctdw4eju6t0qqxkuethwdkx2ar5v4ez6dfnht34mr
- Announcement: https://njump.me/nevent1qgs8wk257uc5zyjgnf9znmrf9dersm7kp0xwkqcg6s33q84f08zh4qqpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqgcwaehxw309aex2mrp0yh8xmn0wf6zuum0vd5kzmqqyr9vw846rew9r4nwrd6xqu6tfztmjq45cahcwevsgwn3mjmywemrx32qm84
- Signed events and receipts: `publish/out/53/`; ledger entry in `publish/published.json`.

### Broadcast fan-out

This edition targeted 15 relays. The article was accepted by 5 and the announcement by 11.

Rejections and failures:

- article, `wss://nostr.mom`: invalid: event too large: 124768
- article, `wss://nostr.oxtr.dev`: Write error: mdb_txn_commit: No space left on device
- article, `wss://nostr.data.haus`: invalid: event too large: 124768
- article, `wss://nos.lol`: invalid: event too large: 124768
- article, `wss://relay.mostr.pub`: socket: Unexpected server response: 301
- article, `wss://relay.nostr.com`: invalid: event too large: 124768
- article, `wss://wot.nostr.party`: error: content is too large: 123059, max is 65535
- article, `wss://offchain.pub`: invalid: event too large: 124768
- article, `wss://relay.illuminodes.com`: timeout waiting for OK
- announcement, `wss://nostr.oxtr.dev`: socket: Unexpected server response: 502
- announcement, `wss://relay.mostr.pub`: socket: Unexpected server response: 301
- announcement, `wss://relay.illuminodes.com`: timeout waiting for OK
- announcement, `wss://relay.nostr.com`: timeout waiting for OK

`wss://sendit.nosflare.com` is a write-only NIP-66 blaster; acceptance counts as fan-out and is excluded from readback evidence.

### Independent readback

Exact-id queries against the 14 durable configured relays after broadcast:

- both events returned by 5: `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://relay.damus.io`, `wss://relay.ditto.pub`
- only the announcement returned by `wss://nos.lol`
- only the announcement returned by `wss://nostr.mom`
- only the announcement returned by `wss://offchain.pub`
- only the announcement returned by `wss://nostr.data.haus`
- only the announcement returned by `wss://wot.nostr.party`
- neither event returned by: `wss://relay.mostr.pub`, `wss://nostr.oxtr.dev`, `wss://relay.nostr.com`, `wss://relay.illuminodes.com`

The signed events are archived to the untracked local store at `data/newsletter_workspace/published/2026-12-16_30023.json` and `data/newsletter_workspace/published/2026-12-16_1.json`, byte-identical to `publish/out/53/event.json` and `publish/out/53/announcement.json`.

GATE: PASS (merge and deploy verified; article accepted by 5/15 and announcement by 11/15 configured relays; exact-id readback article=5, announcement=10, floor=5)
