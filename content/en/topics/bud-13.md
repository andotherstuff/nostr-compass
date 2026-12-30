---
title: "BUD-13: Path-based Blossom uploads"
date: 2026-10-21
draft: false
categories:
  - Protocols
---

BUD-13 is an optional Blossom specification for uploading a blob with `PUT /<sha256>`, where the path carries the lowercase hex hash of the body. The server hashes the exact bytes it receives. On a hash mismatch it returns `409 Conflict` and must discard the blob. Clients probe `OPTIONS /<sha256>`, and support is indicated when both `Allow` and `Access-Control-Allow-Methods` include `PUT`. The specification also defines optional `POST /<sha256>` mirroring from remote sources. Route96 merged an implementation in its PR #101 that hashes each upload in a request-owned temporary file before commit and keeps legacy endpoints. On November 22, 2026, the [merged specification](https://github.com/hzrd149/blossom/pull/100) pull request added [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) for hash-addressed uploads and optional mirroring to the Blossom repository, alongside [method discovery](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) so clients can check which operations a server supports.

## Primary sources

- [hzrd149/blossom PR #100: BUD-13 proposal](https://github.com/hzrd149/blossom/pull/100)
- [BUD-13 merged specification](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: path-based uploads](https://github.com/v0l/route96/pull/101)

## Mentioned in

- [Newsletter #55](/en/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#route96)
