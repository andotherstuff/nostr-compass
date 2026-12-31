---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordnはコーディネーター支援型の[MLS](/ja/topics/mls/)メッセージングプロトコルで、[ContextVM](/ja/topics/contextvm/)とNostr上で動作します。開発は[Cordnリポジトリ](https://github.com/Cordn-msg/cordn)で行われています。名称が似ているものの、Concordとは別のプロジェクトです。他者から招待を受けられるよう、ユーザーは一つ以上のコーディネーターにラストリゾートKeyPackageを公開できます。

## デバイス間でのコーディネーター宣言

ユーザーの各デバイスは、ラストリゾートKeyPackageと、その現在の公開先コーディネーターの集合を収めた暗号化メタドキュメントを共有します。[PR #12](https://github.com/Cordn-msg/cordn/pull/12)は十月30日にマージされ、この集合を累積的な和集合から現在の公開宣言へと変更しました。ピアの集合を採用すると、取り下げを含めてローカルの宣言が置き換えられるため、連携デバイスが削除されたコーディネーターとの関係を復活させなくなります。

`coordinators` フィールドの欠落はレガシーまたは不明なエントリを示しており、取り下げとして解釈してはなりません。明示的な空配列は、そのパッケージがどこにも公開されていないことを意味します。完全に公開を解除する際、デバイスは宣言集合を空にした状態で同じKeyPackageエントリを保持します。より新しいエントリが宣言を伴う場合、明示的なローテーションとして古いエントリに取って代わりますが、未公開のまま新規生成されただけのエントリは現在の招待窓口を置き換えません。

自身の公開が反映されるまで、未公開の取り下げやローテーションをローカルに持つデバイスは、ピア側のより古い宣言集合の採用を保留します。各取り下げは、以前の明示的な宣言集合から新しい集合を差し引いた差分であり、可変なローカルマーカーではありません。

到達不能なコーディネーターには、孤立したリモートコピーが依然として残っている場合があります。取り下げはそのコピーが削除された証明にはならず、自動解決でそれを再採用してはなりません。明示的な再追加によって後から整合させられます。クライアントは、採用した取り下げに合わせて自動カバレッジを終了してもよく、これはローカルポリシーに委ねられます。

この変更はマージされたプロトコル仕様テキストであり、クライアントのリリースには対応していません。

---

**一次情報源:**
- [ライブグループシグナル草案](https://github.com/Cordn-msg/cordn/pull/19)
- [Cordnリポジトリ](https://github.com/Cordn-msg/cordn)
- [Cordn PR #12](https://github.com/Cordn-msg/cordn/pull/12) - デバイス間で収束するコーディネーター宣言集合

**言及された号:**

- [ニュースレター #55](/ja/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [ニュースレター #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [ニュースレター #52: CordnコーディネーターとアドホックCVM](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [ニュースレター #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [ニュースレター #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**関連項目:**
- [MLS (Message Layer Security)](/ja/topics/mls/)
- [ContextVM](/ja/topics/contextvm/)
