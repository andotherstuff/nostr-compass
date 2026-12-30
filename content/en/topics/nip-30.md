---
title: "NIP-30: Custom Emoji"
date: 2026-03-04
draft: false
categories:
  - NIP
  - Social
---

NIP-30 defines how clients display custom emoji in Nostr events. Custom emoji are referenced in event content using shortcodes (`:shortcode:`) and resolved through `emoji` tags mapping each shortcode to an image URL.

## How It Works

An event using custom emoji includes `emoji` tags alongside the shortcode references in content:

```json
{
  "content": "Hello :gleam: world :nostrich:",
  "tags": [
    ["emoji", "gleam", "https://example.com/gleam.png"],
    ["emoji", "nostrich", "https://example.com/nostrich.png"]
  ]
}
```

Clients replace `:gleam:` and `:nostrich:` in the rendered content with inline images from the specified URLs. Shortcodes may contain letters, numbers, hyphens, and underscores, and the image URLs should point to small, square images suitable for inline display.

## Emoji Sets

Custom emoji can be organized into named sets published as kind 30030 parameterized replaceable events. Each set groups related emoji under a `d` tag identifier:

```json
{
  "kind": 30030,
  "tags": [
    ["d", "nostr-animals"],
    ["emoji", "nostrich", "https://example.com/nostrich.png"],
    ["emoji", "nostrcat", "https://example.com/nostrcat.png"]
  ]
}
```

A March 2026 update ([PR #2247](https://github.com/nostr-protocol/nips/pull/2247)) added optional emoji set address references in emoji tags, letting clients open the originating set for browsing or bookmarking when a user clicks an emoji.

## Interop Notes

Custom emoji are a presentation feature, not a transport guarantee. If a client does not understand NIP-30 or cannot fetch the image URL, it should still show the raw `:shortcode:` text. That fallback is why readable shortcodes matter.

The tag is event-local unless it references a set. Reusing `:fire:` in two different events does not imply a shared global meaning unless both point at the same image or set. Clients should resolve the emoji definition from the current event first.

## Reactions

NIP-30 custom emoji also work in kind 7 reaction events. A reaction with `content` set to a shortcode and a matching `emoji` tag renders as a custom emoji reaction on the referenced event:

```json
{
  "kind": 7,
  "content": ":fire:",
  "tags": [
    ["emoji", "fire", "https://example.com/fire.gif"],
    ["e", "<event-id>"]
  ]
}
```

## Implementations

[Amethyst](https://github.com/vitorpamplona/amethyst/blob/96bec0cc7c1df4c05d4208fb1cfd6aac06fe97e7/quartz/src/commonMain/kotlin/com/vitorpamplona/quartz/nip30CustomEmoji/EmojiUrlTag.kt) parses each emoji URL tag, validates the shortcode, and preserves an optional emoji-set address. [Wisp](https://github.com/barrydeen/wisp/blob/b48be58271131c6062be2cc5449777cdd4fe6d31/app/src/main/kotlin/com/wisp/app/nostr/Nip30.kt) builds and parses emoji sets and removes duplicate shortcodes during rendering. [Nostria](https://github.com/nostria-app/nostria/blob/e861946f4ef4e70f3ec49997a4be27615b9b6f5e/src/app/utils/emoji-shortcode.ts) normalizes separators before validation, so a producer should test its chosen shortcode against the clients it expects readers to use.

---

**Primary sources:**
- [NIP-30 Specification](https://github.com/nostr-protocol/nips/blob/master/30.md)
- [PR #2247](https://github.com/nostr-protocol/nips/pull/2247) - Emoji set address in tags

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#haven-organization-matrix-appservice-nostr)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#com-librenostr-android)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#nbd-wtf-nostr-tools)
- [Newsletter #41: NIP Deep Dive](/en/newsletters/2026-09-23-newsletter/#nip-deep-dive-custom-emoji-and-video-events)
- [Newsletter #12: NoorNote v0.5.x](/en/newsletters/2026-03-04-newsletter/#noornote-v05x)
- [Newsletter #12: NIP Updates](/en/newsletters/2026-03-04-newsletter/#nip-updates)
- [Newsletter #37: NIPs](/en/newsletters/2026-08-26-newsletter/#nips)
- [Newsletter #38: NIP Deep Dive](/en/newsletters/2026-09-02-newsletter/#reactions-nip-25)
