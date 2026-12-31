---
title: "BUD-13: パスベースのBlossomアップロード"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13は、`PUT /<sha256>`を用いてブロブをアップロードするためのオプションのBlossom仕様であり、パスにボディの小文字の十六進ハッシュを含める。サーバーは受信したバイト列をそのままハッシュ化する。ハッシュが一致しない場合は`409 Conflict`を返し、ブロブを破棄しなければならない。クライアントが`OPTIONS /<sha256>`をプローブした際、`Allow`と`Access-Control-Allow-Methods`の両方に`PUT`が含まれていれば対応していることが示される。同仕様は、`POST /<sha256>`によるリモートソースからのオプションのミラーリングも定義している。Route96はPR #101で、各アップロードをコミット前にリクエスト所有の一時ファイルでハッシュ化し、従来のエンドポイントも維持する実装をマージした。2026年十一月22日、[マージされた仕様](https://github.com/hzrd149/blossom/pull/100)のプルリクエストにより、ハッシュアドレス指定のアップロードとオプションのミラーリングを定める[BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)に加え、サーバーが対応する操作をクライアントが確認できる[メソッド検出](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery)がBlossomリポジトリに追加された。

## 一次情報源

- [hzrd149/blossom PR #100: BUD-13提案](https://github.com/hzrd149/blossom/pull/100)
- [BUD-13のマージ済み仕様](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: パスベースのアップロード](https://github.com/v0l/route96/pull/101)

## 言及された号

- [ニュースレター #55](/ja/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [ニュースレター #45](/en/newsletters/2026-10-21-newsletter/#route96)
