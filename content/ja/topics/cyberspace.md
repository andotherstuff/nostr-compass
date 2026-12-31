---
title: "Cyberspaceプロトコル"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspaceは共有3D空間のためのNostrプロトコルであり、[arkin0x/cyberspaceリポジトリ](https://github.com/arkin0x/cyberspace)で仕様が定められ、ONOSENDAIクライアントと関連付けられています。署名付きNostrイベントが空間内にオブジェクトを配置し、アバターの移動をホップの連鎖として記録します。各ホップには検証者が確認する証明が含まれます。

## オブジェクトとドア

[携行オブジェクトのマージ](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)は、SNOオブジェクトが携行するオブジェクトを親ペイロードの一部とします。ルートテーブルはリレーから取得する前に `a` アドレスの配置を解決します。各エントリは携行元の作成者の鍵をキーとして管理されるため、取得される参照よりもルート側のコピーが優先されます。エントリが存在しても無効な場合はプレースホルダーが生成され、取得は行われません。携行オブジェクトはバッグ内に封印されており、バッグからオブジェクトを再公開する際は、ユーザーが別の選択をしない限りそのテーブルは省略されます。

[ドアとチェスト外観のマージ](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)は、kind `3341` のドアを追加します。各ドアは特定の高さにある一つのルームを識別し、ルーム鍵はロケーション鍵とドアシークレットから導出されます。ルームのバッグは封印されており、複数のドアや入れ子のドアもサポートされます。ロックをローテーションする際は、シークレットもローテーションしてルームを再封印すべき（SHOULD）です。チェストは、閉じた形状または開いた形状に対して整形式である最初のlookタグを使用し、無効なペイロードの場合は外観なしとなります。ドアのテストベクターは最初の実装を待っています。

いずれの変更も十月時点では検討中の提案でしたが、現在は規範的な仕様テキストとなっています。

## 移動証明

[サンプリング剰余の改訂](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)は、ホップ証明のコミットメントを16個のサンプルオープニングを備えたMerkle封印のモジュラー剰余に変更します。検証者は、巨大なルートを再構築することなくワードサイズの剰余を確認します。ツリーとロケーション鍵に変更はなく、新しい `proof`、`mn`、`mp` の各タグが必須となります。

唯一の例外は[レガシーホップの完全一致IDリスト](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)で、プロジェクトが公開した監査を通過した2658件のバージョン1ホップIDを収め、失敗した8件のホップを除外しています。日付に基づく猶予期間はありません。その監査の調査は一つのリレーを読み取り、フィードリレーを見落としていたため、リストは履歴の完全な網羅を証明するものではありません。

[規範的な署名付きチェーンベクター](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)は、158件の合成移動チェーン（移植140件、新規18件）について判定結果、位置、失敗箇所を固定しています。別の[非規範的なゴールデンホップ証明ベクター](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)は、他言語への移植版が正確なエンコーディングを比較できるよう、7件の証明者ホップと26件の検証者ケースを網羅しています。両者に差異がある場合、仕様テキストが優先されます。

これらのマージは仕様を変更するものです。どのクライアントが新しい証明を検証するか、またはドアを描画するかを示すものではなく、ハードウェア性能に関する主張も含みません。

---

**一次情報源:**
- [リージョンマーカーのドラフト](https://github.com/arkin0x/cyberspace/pull/159)
- [署名付きワールドデータの入場ルール](https://github.com/arkin0x/cyberspace/pull/104)
- [必須および任意のワールドルール](https://github.com/arkin0x/cyberspace/pull/105)
- [鍵サービスと暗号化オブジェクトのプレビュー](https://github.com/arkin0x/cyberspace/pull/70)
- [Cyberspace仕様リポジトリ](https://github.com/arkin0x/cyberspace)
- [親ペイロード内の携行SNOオブジェクト](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [ドアとチェスト外観](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [サンプリング剰余ホップ証明](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [監査済みレガシーホップIDリスト](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [規範的な署名付きチェーンベクター](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [移植可能なホップ証明ゴールデンベクター](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**言及された記事:**

- [ニュースレター #55](/ja/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [ニュースレター #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [ニュースレター #53: Cyberspaceが移動とビルダー名をインデックス化](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [ニュースレター #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [ニュースレター #46](/en/newsletters/2026-10-28-newsletter/)
