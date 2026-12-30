---
title: "Blossom Protocol"
date: 2025-12-17
draft: false
categories:
  - Media
  - Protocol
---

Blossom is a media hosting protocol for Nostr that stores blobs on ordinary HTTP servers and addresses them by SHA-256 hash instead of server-assigned IDs.

## How It Works

Blossom servers expose a small HTTP interface for blob retrieval, upload, and management. The canonical identifier is the file hash, so the same blob keeps the same address on every compliant server.

- `GET /<sha256>` retrieves a blob by hash
- `PUT /upload` uploads a blob
- kind `24242` Nostr events authorize uploads and management actions
- kind `10063` events, defined in [BUD-03](/en/topics/bud-03/), let users publish their preferred servers

Because the hash is the identifier, clients can verify integrity locally after download and can try another server without changing the underlying reference.

## Why It Matters

Blossom separates blob storage from social events. A note or profile can point at media without tying that media to one host's URL design.

This also changes failure handling. If a server disappears, clients can fetch the same hash from a mirror, a cache, or a server discovered through the author's [BUD-03](/en/topics/bud-03/) list. That is a practical improvement over media systems where the original host URL is the only locator.

## Interop Notes

Blossom is modular. Core retrieval and upload behavior lives in BUD-01 and BUD-02, while mirroring, media optimization, authorization, and URI sharing are split into separate BUDs.

That split lets clients implement the minimum needed for basic interoperability, then add optional pieces such as [BUD-10](/en/topics/bud-10/) URI hints or local caching as support matures.

---

**Primary sources:**
- [Blossom Repository](https://github.com/hzrd149/blossom)
- [BUD-01: Server requirements and blob retrieval](https://github.com/hzrd149/blossom/blob/master/buds/01.md)
- [BUD-02: Blob upload and management](https://github.com/hzrd149/blossom/blob/master/buds/02.md)
- [Local Blossom Cache guide](https://github.com/hzrd149/blossom/blob/master/implementations/local-blossom-cache.md)
- [Hanami for Android](https://github.com/Letdown2491/hanami-android) - NIP-55 signer bridge and NIP-98 Blossom sessions
- [Formstr Drive 0.0.2](https://github.com/formstr-hq/formstr-drive/releases/tag/v0.0.2) - chunked Blossom storage and authenticated deletion
- [Code Call 0.2.66](https://github.com/tidley/nostr-codex-phone/releases/tag/v0.2.66) - encrypted Blossom attachments for remote work sessions
- [flower-cache inventory snapshots](https://github.com/hzrd149/flower-cache/commit/f4045baf6d5dac0a9627c6718bc0871403b640b0)
- [Nosnya photo posting](https://github.com/kojira/nosnya/commit/bd92d73fb474e3fda29003e5fc41780c6652953b)
- [NIP-B7: Blossom URLs](https://github.com/nostr-protocol/nips/blob/adf7c72659a9b4e61231bbf042b9af31e66bd082/B7.md)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#dergigi-naan)
- [Newsletter #54: NIP-5A proposes directory tree roots](/en/newsletters/2026-12-23-newsletter/#nostr-protocol-nips-2588)

- [Newsletter #54: Nostrcheck Server adds blob-report review](/en/newsletters/2026-12-23-newsletter/#quentintaranpino-nostrcheck-server)

- [Newsletter #53: NIP-B7 and Blossom fallback](/en/newsletters/2026-12-16-newsletter/#nip-deep-dive-nip-b7)

- [Newsletter #52: Nosra / Nosnya](/en/newsletters/2026-12-09-newsletter/#kojira-nosra)

- [Newsletter #52: flower-cache](/en/newsletters/2026-12-09-newsletter/#hzrd149-flower-cache)
- [Newsletter #52: Citrine](/en/newsletters/2026-12-09-newsletter/#greenart7c3-citrine)
- [Newsletter #52: Hashtree](/en/newsletters/2026-12-09-newsletter/#mmalmi-hashtree)
- [Newsletter #52: Pages by Form](/en/newsletters/2026-12-09-newsletter/#formstr-hq-nostr-docs)
- [Newsletter #52: Postilla](/en/newsletters/2026-12-09-newsletter/#isolabellart-postilla-android)
- [Newsletter #52: T-Post](/en/newsletters/2026-12-09-newsletter/#toddsmith456-t-post)
- [Newsletter #52: SkateSpots](/en/newsletters/2026-12-09-newsletter/#skatespots)
- [Newsletter #52: Unchain](/en/newsletters/2026-12-09-newsletter/#lwb89dev-unchain)
- [Newsletter #51: Bitchat uses compatible upload servers](/en/newsletters/2026-12-02-newsletter/#permissionlesstech-bitchat)
- [Newsletter #51: Fire Wisp uploads](/en/newsletters/2026-12-02-newsletter/#mptfire-wisp)
- [Newsletter #50: Blossom upload and mirroring methods](/en/newsletters/2026-11-25-newsletter/#hzrd149-blossom-100)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#flox1an-nostube)
- [Newsletter #48: Route96 security fixes](/en/newsletters/2026-11-11-newsletter/#route96)
- [Newsletter #46: Ark payment header proposed for Blossom servers](/en/newsletters/2026-10-28-newsletter/#ark-payment-header-proposed-for-blossom-servers) [Newsletter 45](/en/newsletters/2026-10-21-newsletter/#nostube),
- [Newsletter #44](/en/newsletters/2026-10-14-newsletter/#amethyst)
- [Newsletter #43](/en/newsletters/2026-10-07-newsletter/#top-stories)
- [Newsletter #39: Signed git workflows move CI, private repositories, and releases onto Nostr](/en/newsletters/2026-09-09-newsletter/#signed-git-workflows-move-ci-private-repositories-and-releases-onto-nostr)
- [Newsletter #1: News](/en/newsletters/2025-12-17-newsletter/#news)
- [Newsletter #2: Notable Code Changes](/en/newsletters/2025-12-24-newsletter/#notable-code-and-documentation-changes)
- [Newsletter #10: Blossom local cache layer emerges](/en/newsletters/2026-02-18-newsletter/#blossom-local-cache-layer-emerges)
- [Newsletter #33: Lead stories](/en/newsletters/2026-07-29-newsletter/#top-stories)
- [Newsletter #36: Morganite 0.0.4: verifying a blob before it is cached](/en/newsletters/2026-08-19-newsletter/#morganite-004-verifying-a-blob-before-it-is-cached)
- [Newsletter #37: Postr launches as a small Android composer](/en/newsletters/2026-08-26-newsletter/#postr-launches-as-a-small-android-composer)
- [Newsletter #42: Hubstr media origin](/en/newsletters/2026-09-30-newsletter/#hubstr-blossom-opens-a-personal-media-origin)

- [Newsletter #50: Notedeck Headway uploads encrypted screenshots](/en/newsletters/2026-11-25-newsletter/#damus-io-notedeck)

**See also:**
- [BUD-03: User Server List](/en/topics/bud-03/)
- [BUD-10: Blossom URI Scheme](/en/topics/bud-10/)
