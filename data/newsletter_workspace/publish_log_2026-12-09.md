# Compass publication log for 2026-12-09

The complete Nostr Compass #52 is live on the website. A condensed Nostr edition links readers to the full issue. This log records publication and relay verification.

- [Newsletter PR](https://github.com/andotherstuff/nostr-compass/pull/217) merged as `b5b934f26039c38a2654cef4823e7f650550c084`.
- [GitHub Pages deployment](https://github.com/andotherstuff/nostr-compass/actions/runs/48358937882) succeeded for that commit.
- The [published newsletter](https://nostrcompass.org/en/newsletters/2026-12-09-newsletter/) matched the rendered article from the merge.
- Published Markdown SHA-256 `ca53f1ad06f35147c7c765d019ea3ed7764fba5e9851a369770f2d4ec4a3fd7e`.

## Nostr publication

- The [article](https://njump.me/naddr1qvzqqqr4gupzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyxhwumn8ghj7mn0wvhxcmmvqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqqddejhwumvv468getj956nyxz06pz) has kind 30023 and identifier `newsletter-52`. Event `562c1c03e264ff3a1af97d59bcf237cdfb89414e904a1aae9735b0a944f09f88` records 2026-12-09 18:07:54 UTC in its `published_at` tag. The condensed text contains 18,437 bytes and links to the complete web edition. The signature and exact unsigned intent were independently verified. Relay broadcasts completed at 2026-12-09T18:10:11.715Z.
- The [announcement](https://njump.me/nevent1qvzqqqqqqypzqa6e2nmnzsgjfzdy520vdy4hywr06c9ue6crpr2zxyq749uu275qqyxhwumn8ghj7mn0wvhxcmmvqyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqprpmhxue69uhhyetvv9ujuumwdae8gtnnda3kjctvqy2hwumn8ghj7un9d3shjtnwdaehgu3wdejhgqpqwewllhkhkxt6npsdax44lyr2m3nshpyv4wu74q0vx30cl75ncymsvh2j0w) has kind 1. Event `765dffded7b197a9860de9ab5f906adc670b848cabb9ea81ec345f8ffa93c137` was created at 2026-12-09 18:10:19 UTC. Its inline Nostr address and address tag both point to the article. Its website link points to the English edition above.

## Relay verification

- Article. 11 of 15 targets acknowledged the event. 10 durable relays returned the exact signed event.
  - Configured relays `wss://nos.lol`, `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://nostr.mom`, `wss://nostr.data.haus`, `wss://wot.nostr.party`.
  - Supplemental relays `wss://relay.damus.io`, `wss://relay.ditto.pub`, `wss://relay.illuminodes.com`.
- Announcement. 11 of 15 targets acknowledged the event. 10 durable relays returned the exact signed event.
  - Configured relays `wss://nos.lol`, `wss://relay.primal.net`, `wss://relay.snort.social`, `wss://relay.nostr.net`, `wss://nostr.mom`, `wss://offchain.pub`, `wss://nostr.data.haus`, `wss://wot.nostr.party`.
  - Supplemental relays `wss://relay.ditto.pub`, `wss://relay.illuminodes.com`.

Both events met the configured readback floor of 5 durable relays. Relay readbacks matched the event IDs, signatures and signed fields.
