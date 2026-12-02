# Compass publication log for 2026-12-02

Nostr Compass #51 is live on the website and on Nostr. This log records the manual publication and relay verification.

- [Newsletter PR](https://github.com/andotherstuff/nostr-compass/pull/210) merged as `6220b670a15288b206a20284dee9c9568d0cefc2`.
- [GitHub Pages deployment](https://github.com/andotherstuff/nostr-compass/actions/runs/46921734921) succeeded for that commit.
- The [published newsletter](https://nostrcompass.org/en/newsletters/2026-12-02-newsletter/) matched the rendered article from the merge.
- Published Markdown SHA-256 `31dbd33d600e154aafa97a2dc0e4d0c61ea3721ce3339eafcc457c7bb01bed04`.

## Nostr publication

- The [article](https://njump.me/naddr1qvzqqqr4gupzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyxhwumn8ghj7mn0wvhxcmmvqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqqddejhwumvv468getj956nz6dvla4) has kind 30023 and identifier `newsletter-51`. Event `b2aafd3813c5e62bca9972c1f085909f18852b1618af534d83607ad06fe0df87` records 2026-12-02 16:04:00 UTC in its `published_at` tag. The original signature was recovered after the signer response timed out. Relay broadcasts completed at 2026-12-02 16:27:08 UTC.
- The [announcement](https://njump.me/nevent1qvzqqqqqqypzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyxhwumn8ghj7mn0wvhxcmmvqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqpqd3z6w7replev8zdyhgs0z223xmund0mpha2ys2d8phkuecm0ghsqa6z8t3) has kind 1. Event `6c45a778790ff2c389a4ba20f1295136f936bf61bf544829a70dedcce36f45e0` was created at 2026-12-02 16:27:25 UTC. Its inline Nostr address and address tag both point to the article. Its website link points to the English edition above.

## Relay verification

- Article. 14 of 15 targets acknowledged the event. 12 durable relays returned the exact signed event.
  - Configured relays `wss://nos.lol`, `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://nostr.mom`, `wss://offchain.pub`, `wss://nostr.data.haus`, `wss://wot.nostr.party`, `wss://nostr.oxtr.dev`, `wss://relay.nostr.com`.
  - Supplemental relays `wss://relay.ditto.pub`, `wss://relay.illuminodes.com`.
- Announcement. 13 of 15 targets acknowledged the event. 11 durable relays returned the exact signed event.
  - Configured relays `wss://nos.lol`, `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://nostr.mom`, `wss://offchain.pub`, `wss://wot.nostr.party`, `wss://nostr.oxtr.dev`, `wss://relay.nostr.com`.
  - Supplemental relays `wss://relay.ditto.pub`, `wss://relay.illuminodes.com`.

Both events met the configured readback floor of 5 durable relays. Relay readbacks matched the event IDs, signatures and signed fields.
