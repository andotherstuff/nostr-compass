---
title: "NIP-88: 投票"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88は、nostr-protocol/nipsリポジトリにマージされたドラフト段階の任意NIPです。kind 1068の投票では、`content`にラベルを記載し、英数字のIDとラベルをペアにした`option`タグとして選択肢を列挙します。`relay`タグは回答の送信先を示します。`polltype`では`singlechoice`（デフォルト）または`multiplechoice`を選び、`endsAt`で締め切りを設定します。

kind 1018の回答は、`e`タグで投票を参照し、選択したIDを`response`タグに列挙します。クライアントはこれを投票のリレーへ公開します。集計では公開鍵ごとに一票を数え、投票の制限内にある最新の回答を採用します。一人一票の証明や秘密投票には、別の仕組みが必要です。

一次資料は[NIP-88本文](https://github.com/nostr-protocol/nips/blob/master/88.md)です。ニュースレター45ではFeatherの実装を取り上げています。ニュースレター48では、Amethyst、noStrudel、Coracle、Wisp for iOSによる回答の集計方法を比較しています。

## 一次資料

- [NIP-88: 投票](https://github.com/nostr-protocol/nips/blob/master/88.md)

## 言及箇所

- [ニュースレター#55](/ja/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [ニュースレター#54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [ニュースレター#53: iris-kitが投票、通報、記事、Cashuウォレットブリッジを共有](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [ニュースレター#49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [ニュースレター45](/en/newsletters/2026-10-21-newsletter/#feather)
- [ニュースレター48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
