---
title: "NIP-51: Lists"
date: 2025-12-17
draft: false
categories:
  - Protocol
  - Social
---

NIP-51 defines list events for organizing users, events, relays, hashtags, and other references. It is the main protocol for bookmarks, mute lists, follow sets, relay sets, and several other user-curated collections.

## Standard Lists and Sets

- **Standard lists** use replaceable event kinds such as kind `10000` mute lists, kind `10003` bookmarks, and kind `10007` search relays.
- **Sets** use addressable kinds with `d` tags, such as kind `30000` follow sets, kind `30003` bookmark sets, and kind `30030` emoji sets.

The distinction matters in client behavior. Standard lists imply one canonical list per user and kind. Sets imply many named collections, so clients must preserve each list's `d` tag.

## Structure

Lists use tags to reference content:

- `p` tags for pubkeys
- `e` tags for events
- `a` tags for addressable events
- `t` tags for hashtags
- `word` tags for muted words
- `relay` tags for relay URLs in relay-oriented list kinds

Some list kinds have narrower allowed tag shapes than others. For example, relay-oriented lists use `relay` tags, while bookmarks are expected to point to notes or addressable events. Clients that treat every NIP-51 list as arbitrary free-form tags will lose interoperability.

## Public vs Private

Lists can have public tags and private items. Private items are serialized as a JSON array that mirrors the `tags` structure, encrypted, and stored in the event `content`. The current spec uses NIP-44 for this self-encryption model, with NIP-04 only as legacy compatibility.

That split lets users publish a visible list shell while hiding some entries. A bookmark list can stay public while private notes or private bookmarks remain in encrypted content.

## Useful Kinds

- **Kind 10000**: mute list for pubkeys, threads, hashtags, and muted words
- **Kind 10003**: bookmarks for notes and addressable content
- **Kind 10007**: preferred search relays
- **Kind 10026**: subscriptions to shareable mute sets, alongside the personal mute list
- **Kind 30002**: relay sets for named relay groups
- **Kind 30006**: picture curation sets
- **Kind 30029**: shareable mute sets for pubkeys, threads, hashtags and words
- **Kind 39089**: starter packs for shareable follow bundles

Recent spec changes moved hashtags out of generic bookmarks and into interest sets, and added kind `30006` for picture curation. Both changes reduce ambiguity in how clients interpret list contents.

A [September 2026 correction](https://github.com/nostr-protocol/nips/pull/2417) moved the favorite-follow-sets list to kind `10021` because its earlier kind was already in use. The list's `a` tags still reference kind `30000` follow sets. This resolves a collision without changing what a follow set contains.

---

**Primary sources:**
- [NIP-51 Specification](https://github.com/nostr-protocol/nips/blob/master/51.md)
- [Favorite follow sets PR #2413](https://github.com/nostr-protocol/nips/pull/2413)
- [Kind-collision renumbering PR #2417](https://github.com/nostr-protocol/nips/pull/2417)

**Mentioned in:**

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#divinevideo-divine-mobile)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#com-librenostr-android)
- [Newsletter #51: Shareable mute sets](/en/newsletters/2026-12-02-newsletter/#nip-51-shareable-mute-sets)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#coracle-social-coracle)

- [Newsletter #46 (2026-10-28): nip cd adds optional installed command lists](/en/newsletters/2026-10-28-newsletter/#nip-cd-adds-optional-installed-command-lists)
- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Newsletter #1: NIP Updates](/en/newsletters/2025-12-17-newsletter/#nip-updates)
- [Newsletter #2: NIP Updates](/en/newsletters/2025-12-24-newsletter/#nip-updates)
- [Newsletter #5: NIP Deep Dive](/en/newsletters/2026-01-13-newsletter/#nip-deep-dive-nip-51-and-nip-65)
- [Newsletter #8: njump Adds NIP-51 Support](/en/newsletters/2026-02-04-newsletter/#njump)
- [Newsletter #27: Citrine v3.0.0 ships Negentropy, NIP-42 AUTH, and onion-relay filtering](/en/newsletters/2026-06-17-newsletter/#citrine-v3-0-0-ships-negentropy-nip-42-auth-and-onion-relay-filtering)
- [Newsletter #32: News](/en/newsletters/2026-07-22-newsletter/#the-favorite-follow-sets-list-kind-merges-and-immediately-moves-house)
- [Newsletter #33: Six Years of Nostr Julys](/en/newsletters/2026-07-29-newsletter/#six-years-of-nostr-julys)
- [Newsletter #36: Nostter adds bookmark lists, profile badges, and Blossom uploads](/en/newsletters/2026-08-19-newsletter/#nostter-adds-bookmark-lists-profile-badges-and-blossom-uploads)
- [Newsletter #42: follow-set kind correction](/en/newsletters/2026-09-30-newsletter/#nip-51-moves-favorite-follow-sets-to-an-unused-event-kind)

- [Newsletter #50: Edufeed curates worksheets in sets](/en/newsletters/2026-11-25-newsletter/#edufeed-worksheet-editor)

**See also:**
- [NIP-02: Follow List](/en/topics/nip-02/)

- [Newsletter #42: Hidden replies proposal](/en/newsletters/2026-09-30-newsletter/#nip-51-proposes-hidden-replies-for-each-thread)
