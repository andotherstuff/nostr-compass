---
title: "NIP-23: Long-form Content"
date: 2026-04-08
description: "Defines kind 30023 for long-form text content on Nostr, supporting Markdown articles with metadata tags."
---

NIP-23 defines kind `30023` for long-form text content on Nostr. Unlike kind `1` short notes, long-form events are parameterized replaceable events (keyed by a `d` tag), support Markdown formatting, and include metadata tags for titles, summaries, images, and publication dates.

## How It Works

A long-form event uses kind `30023` with a `d` tag as a unique identifier, allowing the author to update the content by publishing a new event with the same `d` tag. The `content` field contains Markdown text. Standard tags include `title`, `summary`, `image` (header image URL), `published_at` (original publication timestamp), and `t` (hashtags). Because the event is parameterized replaceable, relays store only the latest version per `d` tag per author.

## Key Tags

- `d` - unique article identifier (slug)
- `title` - article title
- `summary` - short description
- `image` - header image URL
- `published_at` - original publication unix timestamp (distinct from `created_at` which updates on each edit)
- `t` - hashtag/topic tags

## Implementations

- [Habla](https://habla.news) - Long-form content reader and publisher
- [YakiHonne](https://yakihonne.com) - Long-form content platform
- [Highlighter](https://highlighter.com) - Reading and annotation tool

---

**Primary sources:**
- [NIP-23 specification](https://github.com/nostr-protocol/nips/blob/master/23.md)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#zapstore-voca)
- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#rinbal-my-editor)

- [Newsletter #53: iris-kit shares polls, reports, articles and a Cashu wallet bridge](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Newsletter #52: Fujin Air](/en/newsletters/2026-12-09-newsletter/#gitraijin-fujin-air)
- [Newsletter #46: xmradar](/en/newsletters/2026-10-28-newsletter/#xmradar)
- [Newsletter #38: Voca 1.0 reads verified Nostr notes and subscriptions aloud on Android](/en/newsletters/2026-09-02-newsletter/#voca-10-reads-verified-nostr-notes-and-subscriptions-aloud-on-android)

- [Newsletter #40: NIP-23 long-form content deep dive](/en/newsletters/2026-09-16-newsletter/#nip-23-long-form-content)

**See also:**
- [NIP-01 (Basic Protocol)](/en/topics/nip-01/)
