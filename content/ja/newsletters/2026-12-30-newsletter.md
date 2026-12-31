---
title: "Nostr Compass #55"
date: 2026-12-30
publishDate: 2026-12-30
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-30-newsletter.md
translationDate: 2026-12-30
---

**今週：** [NAAN](#dergigi-naan)が初のページ保存向けLinuxパッケージを公開し、Nostrへの署名付き保存レシート公開と[Blossom](/ja/topics/blossom/)へのコピー保存をオプションで選べます。[Accanto](#detlev-funke-accanto)は、ユーザーが選んだNostrリレー経由のプライベートチャットとAndroidでのBluetooth検出を提供します。[Polaroids](#polaroids)は、Nostr投稿での写真共有とBlossom経由のアップロードに対応したウェブスクラップブックです。

## トップニュース

### NAAN {#dergigi-naan}

NAANは x86-64 Linuxパッケージを十二月 27 日に初公開し（[v0.20.0-rc.1](https://github.com/dergigi/naan/releases/tag/v0.20.0-rc.1)）、アーカイブ用デーモンとCLIに加え、ローカルダッシュボードを備えた安定版[v0.26.0](https://github.com/dergigi/naan/releases/tag/v0.26.0)に到達しました。初期状態はローカル限定で、ノードはページを保存するか、オプトインで[Blossom](/ja/topics/blossom/)へのコピーとNostrレシートの公開を選べます（デーモン用に別の署名鍵を使用し、可用性の保証はありません）。[ノードのカスタマイズ](https://github.com/dergigi/naan/blob/v0.26.0/README.md#customize-your-node)を通じて、運用者は公開アーカイブの範囲を確認しつつ、リレーとBlossomサーバーを選択できます。リクエストポリシーは、オーナーのみ、オーナーとNostrのフォロー先、または誰でも許可する設定に対応しています。ダッシュボードの NIP-05 照会ではオーナーの公開鍵をプレビューして固定するため、ドメインの変更で知らないうちにポリシーが書き換わるのを防ぎます。

### Accanto {#detlev-funke-accanto}

[Accanto v0.2.0.204](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.204)は、直接接続のWebRTCビデオ通話向け送信制御（解像度と圧縮）とAndroidでのアプリ横断ピクチャーインピクチャーを追加し、表示を閉じても音声を維持します。これに先立ち、Androidのバックグラウンド受信では、代替のオンラインリレーがある場合でも切断後に[他のリレーを確認する](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.190)ようになりました。バックグラウンド受信が無効だった場合は[一度だけ自動有効化](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.198)されますが、その後のオプトアウトは尊重されます。[v0.2.0.182](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.182)は、ウェブおよびAndroidのプライベートチャットをユーザー選択のNostrリレー経由でルーティングし、Android向けに[Bluetoothによる近接検出](https://github.com/detlev-funke/accanto/blob/v0.2.0.182/README.md#get-to-know-people-near-you)を追加しました。[v0.1.0.113](https://github.com/detlev-funke/accanto/releases/tag/v0.1.0.113)はAndroid APKを掲載しており、同じアカウント鍵を使う端末間で連絡先とグループをオプトインで暗号化同期できます。個人データも同期されます。長期間オフラインだった後は稼働中の別端末から未受信データが補完されますが、リクエストする二週間の保持期間はリレーに依存します。

### Polaroids {#polaroids}

ウェブスクラップブックの[Polaroids](https://njump.me/1aa439727d4c39d2a3dfebec03ed19f3c592f247960b11bc11b6e16190f97c5e)は、kind 20 の写真投稿を公開し、[Blossom](/ja/topics/blossom/)へのアップロードやアルバムにも対応します。オプションの共有機能は相互フォローを対象としており、対応サイナーが必要です。

## タグ付きリリース

### Bookshelf {#decent-newsroom-bookshelf-app}

Bookshelf のタグ付き Android プレリリースソース [v0.3.0](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.3.0) は、[EPUB インポート](https://github.com/decent-newsroom/bookshelf-app/commit/84d7e0ef9f103dfc2d329d889ed3208239629f02)と[リーダー操作](https://github.com/decent-newsroom/bookshelf-app/commit/cd8acf52662bda977ea3f2d10873c22fe58ca247)を扱っていますが、掲載されているのは二つのソースアーカイブのみです。確認済みの Android アセットと[署名付きアナウンス](https://njump.me/nevent1qqswuqwfgftcmjjlm0fx3du9dc83cefal2njfd8qnjp3eufg6tgfl4gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkwknhs)が指しているのは [v0.2.9](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.9) で、リレー経由の書籍をオフラインで開く処理と更新を改善し、My Books 外で開いた書籍を設定可能なストレージ上限のもとでキャッシュするとともに、書籍ごとのスナップショット上限を撤廃しています。それ以前の [v0.2.7](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.7) にはバージョン付き APK と AAB が掲載され、発行者メタデータとは別に同一鍵クライアント間で同期されるデフォルト無効の署名付き [kind-1985 個人ラベル](https://github.com/decent-newsroom/bookshelf-app/commit/22d03ac87d2484f4937e58ac9c4391063f5f9cfa)に加え、書籍や章のリレーヒントに従うかどうかを選べるリレー経由ディレクトリからの[コミュニティ本棚探索](https://github.com/decent-newsroom/bookshelf-app/commit/4b19c175a294e74457bdaa9aa3428f4a868b367b)が追加されました。続く v0.2.8 および v0.2.9 の変更では、最初に照会したリレーに存在しないレコードのフィルタリングと解決処理が洗練されています。別にマージされた Web/サーバー側ソースの [コミット c7c84c7](https://github.com/decent-newsroom/newsroom/commit/c7c84c7600ddb05f5f009f6ef82fcd0392b2be03) と [コミット cae3961](https://github.com/decent-newsroom/newsroom/commit/cae3961b13169e4dbb07ad115dfd45069359f412) では、対応する kind を Bookshelf のローカル状態に保持し、不足しているリーダー用レコードをブラウザから再取得できるようにしています。

### Kinko-Desktop {#gitraijin-kinko-desktop}

Kinko Desktop [v0.1.0](https://github.com/gitraijin/Kinko-Desktop/releases/tag/v0.1.0) は、Linux と macOS で動作する Kinko Nostr サイナー向けのベータ版コマンドラインコンパニオンです。アプリごとのルールと、リモート署名向けの [NIP-46](/ja/topics/nip-46/) 承認に対応しています。このリリースには Android バックアップの復元機能も含まれます。

### Alexandria {#humansinstitute-alexandria-android}

Alexandria は、ファーストパーティの署名と公証を受けた [Mac v0.2.0-build.18](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.18) アプリをリリースしました。選択したフォロー相手向けに、[Build 19 で一回限りの非公開な書籍・本棚スナップショットを追加](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.19)しています。スナップショットはライブラリも対象としています。公開されている [v0.2.0-build.20 ユニバーサル DMG](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.20) では、発行者が読者別に非公開共有を確認でき、失敗したバッチの後もフォロー中プロフィールの解決を継続しますが、署名は独自に検証されていません。[署名済み](https://njump.me/nevent1qqsq76lluvglyc6tfx0csmxu26prq3ejl0ce4yehp92ggv8kp36lr6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8ppyrr)の Android 版 [v0.7.2 リリース](https://github.com/humansinstitute/alexandria-android/releases/tag/v0.7.2) では、既知のプロフィール名または公開鍵を検索して受信者を確認しながら、Nostr のフォロー相手へ一回限りの非公開 EPUB を送信できます。

### Kyrn {#libro-society-kyrn-android}

[Kyrn v1.2.0](https://github.com/LiBro-Society/kyrn-android/releases/tag/v1.2.0) は、来歴証明付きのアーキテクチャ別 Android APK、ローカルでランク付けされた Nostr フィード、更新されたメッセージングトランスポート、オプトイン方式の Tor ルーティングを提供しています。プライベート拡張機能の相互運用性と匿名性に関する主張は未検証のままです。

### nokandro {#betonetojp-nokandro}

[v0.35.0](https://github.com/betonetojp/nokandro/releases/tag/v0.35.0) および [v0.35.1](https://github.com/betonetojp/nokandro/releases/tag/v0.35.1) では、内蔵タブブラウザにサイトごとの [NIP-07](/ja/topics/nip-07/) 署名権限が追加されました。[NIP-46](/ja/topics/nip-46/) のログアウト時には保存済みのペアリングが削除される一方、サイナーは受信リクエストを検証し、以前承認された権限を保持します。

### Nostr Vault {#btcforplebs-nostr-vault}

Nostr Vault の [v3.5.3-linux](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-linux) と Android 版 [v3.5.3-b169](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-b169) は、非公開ブックマークと [Web of Trust](/ja/topics/web-of-trust/) によるライブアクティビティを追加しました。Linux 版は低速なリレーをスキップし、同梱ウィンドウ型のリモートサイナーを必要とします（ブラウザに保存された鍵は手動移行が必要です）。`release/v3.5` 上の開発は `master` へまだ統合されていないものの、オプションの追加リレーチェック、[接続前の Never Connect](https://github.com/btcforplebs/nostr-vault/pull/4440)、[スコープ付きリレーガード](https://github.com/btcforplebs/nostr-vault/pull/4493)を追加しています。そこにマージされた[個別のウェブ復元保護機能](https://github.com/btcforplebs/nostr-vault/pull/4498)により、Recently Deleted は保存コピーを保持しつつ、選択したリレーへ送信済みとマークされたノートに対するウェブの Un-delete の署名や公開を防ぎ、マークのない通常の投稿は引き続き復元できます（このマーカーは導入以前の古い送信には適用されません）。同じブランチでは、Web/Apple/Android が[埋め込まれていないイベントコードをリンク化](https://github.com/btcforplebs/nostr-vault/pull/4494)し、ミュートワードを含むサブスレッドを折りたたみます（ミュート対象の投稿者は非表示になります）。エミュレータで確認された Android の Amber 修正では、サイナー権限を表示し、[保留中メッセージを再試行可能に保つ](https://github.com/btcforplebs/nostr-vault/pull/4497)ことで、復号拒否後も古いテキスト暗号化メッセージのブロックを解除します。Apple/Android の Groups フィードは一度に選択した一つのリレーだけを読み取り、作成した投稿もそのリレーのみに送信します（[#4484](https://github.com/btcforplebs/nostr-vault/pull/4484)、[#4485](https://github.com/btcforplebs/nostr-vault/pull/4485)）。内蔵メッシュは、アドバタイズが無効でピアも未設定のとき[公開リレーリストのアナウンスを停止](https://github.com/btcforplebs/nostr-vault/pull/4469)します。ネイティブ FIPS はポート 80 以外でも .fips サイトを開けます（[#4462](https://github.com/btcforplebs/nostr-vault/pull/4462)、[#4464](https://github.com/btcforplebs/nostr-vault/pull/4464)、[#4465](https://github.com/btcforplebs/nostr-vault/pull/4465)）。[リスト保存](https://github.com/btcforplebs/nostr-vault/pull/4513)では、Never Connect 以外でインデックスリレーへの公開を試み（拒否のみでは成否を判定できません）、直前のローカル保存より古いコピーで検索が早期完了するのを防ぎます。バックポートにより、[Apple 版で開いている投稿がスレッド再編成後も維持される](https://github.com/btcforplebs/nostr-vault/pull/4514)ようになりました。

### Groundhog / nostrc {#chebizarro-nostrc}

Groundhog [v0.15.0-alpha1](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.15.0-alpha1) は、オプトイン方式の [NIP-17](/ja/topics/nip-17/) DM エージェント活動（インメモリのライブ推論と [Marmot](/ja/topics/marmot/) グループ履歴）を追加し、単一リレーから拒否されても Grotto の署名を継続させます。アップグレードすると 0.14.x とのストレージ互換性が失われるため、以前のストアをバックアップしてください。ソースコード上では、Signet は一回限りのペアリングシークレットに対してのみ[オプトイン権限を保存](https://github.com/chebizarro/nostrc/pull/74)し、その後の接続は対象外としています。`master` では、ペアリング済みの NIP-46 クライアントが未ペアリングの呼び出し元の予算を使い切ることなく、設定済みの[リプレイキャッシュ予算](https://github.com/chebizarro/nostrc/pull/79)を得られます。

### swarmstr {#chebizarro-swarmstr}

エージェントプラットフォームの Metiq は、リモートサイナー経由を含め、Nostr 上でペアリング済みデバイスへメモリグラフを複製できるようになった。デスクトップでのペアリングと閲覧機能は、未署名の Linux 限定プレリリース [v0.1.0-alpha.13](https://github.com/chebizarro/swarmstr/releases/tag/v0.1.0-alpha.13) に含まれている。タグ付きソースでは [NIP-46](/ja/topics/nip-46/) サイナーの相互運用性を改善し、ピアツーピアのネットワークトランスポートである [FIPS](/ja/topics/fips/) 向けにインターフェースにバインドされたゲートウェイを追加した（[ソース差分](https://github.com/chebizarro/swarmstr/compare/v0.1.0-alpha.11...v0.1.0-alpha.13)）。このゲートウェイはパッケージでは未検証である。

### ngit {#danconwaydev-ngit-cli}

[v3.3.1](https://github.com/DanConwayDev/ngit-cli/releases/tag/v3.3.1) では、作成者検証とメンテナー認可チェックにより、ngit が適用済みの Git 提案を認識する仕組みが保護される。認証付きリレー経由のリモートサイナーも再び動作するようになった。

### Nevermore {#derekross-nevermore}

[Nevermore v1.0.23](https://github.com/derekross/nevermore/releases/tag/v1.0.23) では、なじみのない投稿者に対するユーザー視点の TrustR ランキングと、オプションの [NIP-85](/ja/topics/nip-85/) フォールバックを追加した。キャンセル可能な更新処理では以前のカバレッジが維持される。[v1.0.24](https://github.com/derekross/nevermore/releases/tag/v1.0.24)–[v1.0.25](https://github.com/derekross/nevermore/releases/tag/v1.0.25) は、小数スコアと 0–100 のスコアを区別し、不正な範囲を拒否する。保存済みのランキングは、起動時にコンタクトリストが返る前に読み込まれる。v1.0.25 以降の main コミットでは、まだフォローしていない投稿者向けの [個人用 TrustR 発見カラム](https://github.com/derekross/nevermore/commit/76b03b7c03169593533f90ad4d89ff6e2239de38) と、人物やノートに関する完全な TrustR 署名済み公開ランキングを読み込む [デスクトップ/Android 向けカラム](https://github.com/derekross/nevermore/commit/385e66e99b20544d7185428bc7df284862ed44bc) が追加された。各公開ランキングはそのカラムのみに適用され、対象人物の投稿または対象ノートを提供する。

### Feather {#dergigi-feather-desktop}

Feather Desktop [v0.172.0](https://github.com/dergigi/feather-desktop/releases/tag/v0.172.0) と Feather Android の [署名済みリリース](https://njump.me/nevent1qqsdwl790k54jhjm49m6vulcrs4nfqfrg8lga8z9cvg226hgtfz7ahgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkdl47y2) はいずれも、接続された [Nostr Wallet Connect](/ja/topics/nip-47/) ウォレット経由でノート内の固定額 Lightning インボイスを支払う前に、個別の確認を求めるようになった。両リリースとも、再支払いせずに不明な支払い結果を照会でき、スレッドや通知でスパムの疑いがある返信を一件ずつ表示できる。

### Sidecar {#dmnyc-sidecar}

Sidecar [v1.22.0](https://github.com/dmnyc/sidecar/releases/tag/v1.22.0) と [v1.22.2](https://github.com/dmnyc/sidecar/releases/tag/v1.22.2) では、アカウントのリレー群全体で下書き保存される [NIP-36](/ja/topics/nip-36/) の警告とタグを扱えるようになり、リダイレクトを伴わない [NIP-05](/ja/topics/nip-05/) 検証も備わる。拡張機能ではウォレットとリカバリーの承認を明示的なまま維持し、無人での削除署名を制限している。未リリースの `main`（[#939](https://github.com/dmnyc/sidecar/pull/939)、[#940](https://github.com/dmnyc/sidecar/pull/940)、[#941](https://github.com/dmnyc/sidecar/pull/941)、[#942](https://github.com/dmnyc/sidecar/pull/942)）には、暗号化された Zap Cooking の下書きと、識別可能なザッパーへの絵文字リアクションが追加された。別の引用を貼り付けた返信を除き、[貼り付けたリンクを含む解決済み投稿を返信と引用の間で切り替える](https://github.com/dmnyc/sidecar/commit/aeb38e1641b3b6660a7484a784d7b02c9acbbbda) こともできる。

### NosTube {#flox1an-nostube}

デスクトップ版の [v0.0.11](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.11) は、ローカルフォルダと Nostr オーディオを紐づける。ローカルリレーによる [Negentropy](/ja/topics/negentropy/) オーディオ同期では、再生キューと再生位置が保持される。[v0.0.12](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.12) では、プレビュー専用およびペイウォール付きの抜粋を除外する。署名済みの [nostube BETA](https://nostu.be) [0.0.7](https://njump.me/nevent1qqs9d0jpqm5tz9kc3rtsy35n070yvxymd56y6wqyal5l9atrd8l7xhcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkz7waez) は [Android ネイティブパッケージ](https://github.com/flox1an/nostube-android/commit/e4bfc3735734c2a0f0218706df0c8b0d57770555) を更新し、ライブエッジでのストリーム再生とチャンネルのライブ表示を追加した。Zap が強調表示されるリレーチャットも加わっている。[dev にマージ](https://github.com/flox1an/nostube/commit/b3139ba49868ca163c6f8bcdfba069d6c1a6977a) され [v0.2.115](https://github.com/flox1an/nostube/tree/v0.2.115) の Git タグが付いた Web ソースでは、[NIP-65](/ja/topics/nip-65/) アウトボックスルーティングが追加されたが、公開リリースや検証済みデプロイはない。このソースには公開配信トラッカーとインラインのチャットメディアも含まれる。

### Cambium {#forgesworn-cambium}

Cambium は Heartwood ハードウェアサイナー向けの Android コンパニオンアプリである。[v0.9.2](https://github.com/forgesworn/cambium/releases/tag/v0.9.2) はペアリング済みリレー全体へ並列にリクエストを送信し、Web サイトの現在のリクエストに追従するよう承認画面を更新する。

### Kithmoot {#forgesworn-kithmoot}

デスクトップ版 Kithmoot [v0.1.294](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.294) は、リンクやスナップショットなしで他の三つの npub 向けのルームを追加し、[v0.1.295](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.295) では Soapbox の [Blossom](/ja/topics/blossom/) アップロードをデフォルトにした。オーナー運営の Wildbloom オンボーディングが [v0.1.298](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.298) で導入された。[v0.1.304](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.304)–[v0.1.307](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.307) は、既存の古いルームにデフォルトリレーを割り当て、更新やクリーンアップ時に応答のないリレーを許容する。オーナー鍵によってノードアクセスが更新される。Android 版 [v0.6.268](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.268) ではノードルームのシール鍵を保持することで、バックグラウンド更新が完了する前に新しいルームを開けるようになり、再オープン時や認証情報の更新時に欠落した鍵を修復する。[v0.6.269](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.269) は公開チャットリレーのフラッドにレート制限を設け、ブロック済み連絡先の新しいプロフィールや添付ファイルの取得を停止する。以前にキャッシュされたファイルは引き続き利用できる。[v0.6.270](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.270) では公開 Blossom のデフォルト設定を Android にも導入し、ルームを開いたまま承認制参加へ切り替えた際の未確認ルーム鍵更新については、同一の署名済みイベントを再利用して再試行する。デバイスごとの承認を伴うセルフホスト Wildbloom アップロード設定は [v0.6.273](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.273) で Android にも対応し、[v0.6.276](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.276) はルームからの退出や削除時に端末からのアップロード分のストレージ削除を要求できるオプトイン設定を追加した。削除の再試行は再オープン後も継続され、待機中のメッセージは退出時も添付ファイルを保持する。グループモードのストレージはユニットテストのみ実施されている。[v0.6.280](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.280) は新たに追加されたルームリレーを告知し、そのルームが既に使用しているリレーから応答を受け取って初めて告知を確定する。さらに、ルームごとのリレー状態や未確認の古いリレーも表示される。[署名済み Android 版](https://njump.me/nevent1qqs240vjejahtyedse5t8aee5z7tzc79lsp6kx9t3yvccatt3ayc3rqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwxjgzv) [v0.6.282](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.282) は、記録を保持している終了済みの近距離・インターネット併用ルームについて、キーパーがオンラインの際に招待の失効処理を再試行する。以前に削除されたルームは修復できない。[v0.6.284](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.284) では、Bluetooth 経由の参加制限と三分間のホスト承認を伴い、キーパーがリンクと並べて近距離コードを共有できるようになった。このリリースはスマートフォン同士でのテストが実施されていない。[PR #661](https://github.com/forgesworn/kithmoot-android/pull/661) は十二月 30 日に未リリースの Android `main` へマージされ、鍵変更やメンバー削除、ルーム終了の最中に Bluetooth が再起動しても近距離ルームのホスト状態を回復できるようになった。メンテナーは署名済みビルドを用いて二台の実機スマートフォンでこれらのフローをテストしたと報告している。メンバーが終了通知を受け取るにはキーパーが退出する前に接続する必要があり、本番用の v0.6.285 タグは確認されていない。

### Amber {#greenart7c3-amber}

[v7.3.0](https://github.com/greenart7c3/Amber/releases/tag/v7.3.0) では、Android 用サイナー Amber がオンボーディングのデフォルトを手動承認とし、[NIP-55](/ja/topics/nip-55/) の呼び出し元を APK 証明書で識別します。広範な信頼設定よりも kind ごとのルールを優先しつつ、ユーザーが完全な信頼を取り消せるようになりました。キューに入った bunker リクエストは十分後に期限切れとなり、[NIP-40](/ja/topics/nip-40/) の有効期限タグにも従います。デスクトップ版には、サンドボックス化された Linux 向け Flatpak パッケージが追加されました。

### Hushroom {#hivetalk-hushroom}

Hushroom [v0.1.5](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.5)〜[v0.1.6](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.6) は、ログアウトせずにアイデンティティを暗号化ストアへ分離し、設定可能な [NIP-50](/ja/topics/nip-50/) 検索と直接参加チェックを追加しました。リリース [v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.7) では、バックグラウンド同期とリレー情報を含む Amber QR URI を備えた署名済み arm64 [Android アルファ版](https://github.com/HiveTalk/hushroom/pull/62)を提供しています（実機での音声通話は未実証）。一方の [ios-v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/ios-v0.1.7) では、iOS 16+ の iPhone 向けプレビュー IPA を未署名の[ビルド 2](https://github.com/HiveTalk/hushroom/commit/8043074fb48b91f5740f29a3861bd2168f25e449) に更新し、AltStore Classic または SideStore 向けの[プロジェクトフィード](https://github.com/HiveTalk/hushroom/blob/8043074fb48b91f5740f29a3861bd2168f25e449/ios/source.json)に掲載するとともに通話音声の修正を取り込みました（USB インストール経由でメンテナーが確認済み）。デスクトップ版 [v0.1.8-rc.1](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.8-rc.1) には添付ファイル付きのグループ転送が加わりましたが、エンドツーエンドでは未テストです。

### Ambulando {#humansinstitute-ambulando-android}

Ambulando [v0.9.215](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.215) は、インストール済みの nsite が [NIP-44](/ja/topics/nip-44/) でピアとの暗号化または復号を行うたびに承認を求めつつ、自己暗号化の権限は別個に保ちます。

### Iris Market {#irislib-iris-market}

Iris Market [v0.1.5-alpha.2](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.2) は、エスクローと配送担当の役割を備えた段階的なアルファ版の注文ワークフローを追加しました。これらのワークフローには、同期された状態と暗号化された添付ファイルが含まれます。[v0.1.5-alpha.3](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.3) では、読み取れない出品があっても起動を継続できるように修復し、応答しないリレーを待たずに出品を描画します。

### Nosnya {#kojira-nosnya}

[0.9.0 までの Android リリース](https://github.com/kojira/nosnya/releases/tag/android-v0.9.0)は、プッシュ通知なしでスレッド、ピン留め、検証済み Zap レシート、および [NIP-42](/ja/topics/nip-42/) 認証を搭載しています。arm64 Android 10+ 向けの[メンテナー運営 F-Droid リポジトリ](https://kojira.github.io/nosnya-fdroid/)は、フィンガープリントとあわせてリポジトリ追加リンクおよび QR コードを提供しており、フォトグリッドのパッチ 0.10.0 を最新として掲載しています。UnifiedPush 向けには、マージ済みの[サーバー PR #180](https://github.com/kojira/nosnya/pull/180) が変更のない登録を再署名せずに Web Push を追加しており（本番環境での利用可否は未確認）、オープン状態の [Android PR #181](https://github.com/kojira/nosnya/pull/181) は Google プッシュを使わないレシーバーを提案しています。作者が報告したテスト範囲は Android 13 エミュレータ上の ntfy のみです。メンテナーが特定した iOS TestFlight 0.57.6(250) のソースコードでは、キャッシュ使用量が 80% を超えると（基準は 512 MiB）、[LRU キャッシュ済み投稿を削減](https://github.com/kojira/nosnya/pull/176)して 60% まで減らし、アクティブなアカウントのフィールドを保持します。公開 TestFlight の利用可否は未確認です。

### lawalletio/lawallet-nwc {#lawalletio-lawallet-nwc}

リリース [v2.13.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.0) は、デフォルトでプライベートアドレスの NWC リレーを拒否し、設定済みサインインオリジンのセキュリティを強化するほか、古いペアリング済みカードトークンの置き換えと取りこぼしたウォレットリレーイベントの復旧も行います。パッチ [v2.13.1](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.1) では、初回セットアップを修正し、残高のあるウォレットや読み取れないウォレットでアカウント削除の確認を行うようにしました。

### Noscat {#letdown2491-noscat}

Noscat [v0.12.0](https://github.com/Letdown2491/noscat/releases/tag/v0.12.0) では、更新済みのピアがパブリックリレーを介さない暗号化ピアツーピア通信を通じ、個別のオプトイン権限のもとで Wayland デスクトップや Android デバイスを閲覧または操作できるようになりました。アップグレード済みのピアは、サービス名も認可済みデバイスに限定します（[デスクトップ](https://github.com/Letdown2491/noscat-desktop/releases/tag/v0.12.0)、[Android](https://github.com/Letdown2491/noscat-android/releases/tag/v0.12.0)）。

### Satori Android {#letdown2491-satori-android}

Satori Android [v1.11.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.0) は、閉じている間に届いた公開 Scruple eCash チップを、アプリを再度開いた際に回収します。[v1.11.1](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.1) では元の送信者のクレジットを修正し、応答しないミントが他の処理を妨げないようにしました。また、[v1.10.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.10.0) は対応する画像や MP4/MOV のアップロードから位置情報や識別につながるメタデータを除去します。同リリースではプライベートメッセージにリレーの受信確認を必須とし、受信箱リレーの追いつき同期を個別に実行します。

### Satori Desktop {#letdown2491-satori-desktop}

Satori Desktop の [v0.22.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.22.0) リリースでは、Lightning と並べて実験的な Scruple eCash チップを追加し、アプリを再度開いた際に受領・回収できるようキューに保持します。

### lava89 {#lkjsxc-lava89}

[v0.4.283](https://github.com/lkjsxc/lava89/releases/tag/v0.4.283) までのリリースには、集計付きの [NIP-88](/ja/topics/nip-88/) 投票、種別指定のリレー／ローカル検索、ポインターリレーによる引用フォールバック、そして投稿読み込み前の Zap 対象チェックが搭載されています。[v0.4.287](https://github.com/lkjsxc/lava89/releases/tag/v0.4.287) では、投稿作成画面がエラーをグループ化して[失敗した Blossom 添付ファイルを保持](https://github.com/lkjsxc/lava89/commit/1c684a517bd4a449187c1858e4f54388e5763c27)し、再試行に加え、切り替えが有効な場合には利用可能な代替サーバーを提案します。Android 版は旧アプリと並存インストールでき、パスワード保護付きのエクスポート／インポートを備えています。デスクトップ版は初回起動時に以前のデータをコピーし、ブラウザのストレージはそのまま保持されます。

### lava89lib {#lkjsxc-lava89lib}

読み取り専用ページでは、[`lava89lib/read`](https://github.com/lkjsxc/lava89lib/pull/7) を [v0.6.0](https://github.com/lkjsxc/lava89lib/releases/tag/v0.6.0) で利用することで、公開やリレーへのサインインを行わずにすべてのイベントを検証できます。リリースノートでは、gzip 圧縮された起動ファイルが約 314 kB であるのに対し、フルエントリーは 463 kB と報告されています。

### ehagaki {#lokuyow-ehagaki}

ehagaki [v1.38.0](https://github.com/Lokuyow/ehagaki/releases/tag/v1.38.0) は、再接続時にリレー上に保持されたログイン・署名レスポンスを回復します。続くnpmの [keytten](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten) と [keytten-core](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten-core) 0.6.0 では、サイナーリレーオプションの名称を変更し、署名機能を公開しています。いずれも構造化エラーを追加しました。マージ済みソースでは、組み込みのAnyZapがNosskeyの承認表示を伴う kind-9734 のzapリクエストで[条件を満たすサインインを再利用](https://github.com/Lokuyow/ehagaki/pull/868)できるようになったほか、リレーや時間の制限内でバッチ上限を超えて[リアクション数をページング](https://github.com/Lokuyow/ehagaki/pull/865)します（投稿履歴は変更なし）。

### NostrShot {#mariusschober-nostrshot}

NostrShot [v2.0.0](https://github.com/mariusschober/NostrShot/releases/tag/v2.0.0) は、リレーごとの確認応答付きで設定済みの全リレーへ公開します。さらに、投稿前の任意デバイス認証を追加し、鍵のバックアップ前には確認を必須としています。

### Marmot Agents {#marmot-protocol-marmot-agents}

[v0.2.0 リリース](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.2.0)では MDK 0.25 を採用し、オーナーによるグループルーティングと可視性のフィルタリングに加え、Codexファイルおよび引用添付に対応しています。また、[OpenClaw v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/openclaw-v0.2.0) のオプションとリマインダーを追加し、[Hermes v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/hermes-v0.2.0) とOpenClawでのチャット横断参照をオーナーDMのみに制限しました。`master` 上のマージ済み変更により、[保存状態が暗号化](https://github.com/marmot-protocol/marmot-agents/pull/664)され、[リアクションが含まれる](https://github.com/marmot-protocol/marmot-agents/pull/580)ようになっています。[オープンなPi添付ファイル提案](https://github.com/marmot-protocol/marmot-agents/pull/679)では、Piエージェントが対応画像をインラインで受信し、別途ステージングされたチャット添付ファイルを開けるようにする案を提示しており、各コンテナにはそのチャットのファイルのみが読み取り専用でマウントされる設計です。

### Marmot Protocol (mdk) {#marmot-protocol-mdk}

安定版の [MDK v0.25.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.25.0) はリレーごとのリカバリと到達性診断を搭載しており、[バインディング・バイナリとデータベースマイグレーションの連動アップグレード](https://github.com/marmot-protocol/mdk/blob/v0.25.0/docs/integration/0.25.0.md)が必要です。ステージング版の [v0.26.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.2) は、[v0.26.0-rc.1](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.1)（[NIP-77](/ja/topics/nip-77/) の切断停止を伴う上限付き履歴同期と、未開封招待でのネットワークアクセス前メディア遮断）を拡張し、リクエスト前の切断による到達不能判定とKeyPackageの統合削除を導入しつつ、一時停止中コミットを保留しています（[PR #5141](https://github.com/marmot-protocol/mdk/pull/5141) と併せて [PR #5238](https://github.com/marmot-protocol/mdk/pull/5238) および [PR #5239](https://github.com/marmot-protocol/mdk/pull/5239)）。加えて、[遅延到着リカバリ](https://github.com/marmot-protocol/mdk/pull/5251)（インポート済み履歴はスキップ）と[連携デバイス向けリカバリの基盤](https://github.com/marmot-protocol/mdk/pull/5282)も追加しました。[制限付きの再開セットアップ](https://github.com/marmot-protocol/mdk/pull/5243)では、現在のアカウントのリレー制限を検索、承認済み修復、インボックス自動再試行、送信先プレビューへ適用し、以降のキャッシュ済みブートストラップ経路から暗黙のインデクサーを除外します。未リリースの `master`（`rc.2` 以降。クライアントやWhite Noise UI、`rc.2` の配信は未検証）では、信頼済みデバイスによる[グループ修復](https://github.com/marmot-protocol/mdk/pull/5294)とデフォルトのHTTPS[アバターポリシー](https://github.com/marmot-protocol/mdk/pull/5289)を追加しています。このポリシーは承認済みチャットとフォロー済みプロフィール、またはキャッシュ済みのタップ承認をカバーし、暗号化添付ファイルとHTTPSの保護を維持したまま、未フォローの保留中・終了済みの対象を制限します。`master` では、[PR #5298](https://github.com/marmot-protocol/mdk/pull/5298) と [PR #5300](https://github.com/marmot-protocol/mdk/pull/5300) が、通常のエポックギャップ修復を尽くした後に正常な連携デバイスから実行する、同意・レート制限および上限付きの自動修復を追加しています。Swift・Kotlin向けUniFFIとC ABIは手動リクエストとリカバリ状態を公開します。CLIコマンドも同様ですが、稼働中の `wnd` デーモンが必要です。連携デバイスグループ限定の公開ドラフトである[kind-479 リカバリ提案](https://github.com/marmot-protocol/marmot/pull/574)では、正常な別デバイスが停止状態のコピーの回復を承認できるようにする一方、タイミングとUIは実装者に委ねており、確立された適合性基準はありません。

### earthly {#moogmodular-earthly}

Earthly [v0.2.3](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.3) は、[NIP-32](/ja/topics/nip-32/) のタクソノミーフィルターと地図プレゼンテーション向けのプロジェクト定義Time Mapイベントkindを追加しました。続く [v0.2.4](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.4) では、ネイティブのStoryおよびTime Mapのフレーミングを改善し、オーバーレイの適用範囲を各ステップに限定しています。

### worms {#negr087-worms}

Wormstr [v1.0.28](https://github.com/Negr087/worms/releases/tag/v1.0.28) は、デバイス間でキャンペーンの進行状況を同期する任意の kind-30078 データを追加し、公開される結果で全プレイヤーをメンションします。

### iolite {#nogringo-iolite}

Android・デスクトップ向けの [v0.2.0](https://github.com/nogringo/iolite/releases/tag/v0.2.0) までのビルドは、[NIP-17](/ja/topics/nip-17/) の履歴と下書き・既読状態の鍵を分離し、インボイス・ecashカード、ローカルサイナーへの引き継ぎ、一度限りのbunker確認プロンプトを提供しています。[v0.3.0](https://github.com/nogringo/iolite/releases/tag/v0.3.0) では[同期および暗号化ファイルの修正](https://github.com/nogringo/iolite/commit/fab149bc503195a1b2956889fddef97fc7b21876)を盛り込み、ドメイン確認済みアドレスを使ってAgateより先に既知のチャットとフォロー対象を検索します。新しいデバイスは、消えるメッセージと未承認リクエストを除き、個別に暗号化された添付ファイルを二つの事業者から復元します（毎週のデータ損失チェックあり）。パッケージ済みリリース以外では、Webビルド 49（[Dec 30 11:18 UTC](https://github.com/nogringo/iolite/actions/runs/52735365082/job/163225750989)）が[Flutterのレンダラーとフォールバックフォントをセルフホスト](https://github.com/nogringo/iolite/commit/ab9ab357ddd701b9893587afc0ea17f929dcd237)し、鍵を扱うクライアントにおけるGoogle CDNへの依存を減らしています。同ビルドは[DM内の公開Nostr参照をカード表示](https://github.com/nogringo/iolite/commit/1e6678094ad04c9db9d2750d7dbc61de443ccb00)します（送信者指定リレーからの自動取得は行わず、既知の名前検索はインデクサーのみを使用）。明示的な操作により、対応アプリまたはnjumpでカードが開きます。

### NostrFace {#nostrface-nostrface}

NostrFace [v0.7.0](https://github.com/nostrface/nostrface/releases/tag/v0.7.0) は、Blossom配信アセットを用いた静的Hugging Face Spaceミラー向けの[ディレクトリ](https://nostrface.co/spaces)および [NIP-5A](/ja/topics/nip-5a/) 公開経路を追加し、Smol Training Playbook向けの[署名済み NIP-5A レコード](https://njump.me/efb63894773078711ba6d258ff80930c78b3f63e42ceb62c7791652cc3c07038)も備えています。

### Nostur {#nostur-com-nostur-ios-public}

Nostur [1.37.0](https://github.com/nostur-com/nostur-ios-public/releases/tag/1.37.0) は、制限付き投稿をローカルにとどめ、プライベート返信をオプトインとする端末内スナップショットに加え、オプションの Web of Trust フィルタリングを備えた複数タグカラムを追加した。再表示された投稿は、すでに既読の場所であっても、端末やアカウントをまたいで未読として扱われる。未リリースの `main` は、問い合わせ先リレーで存在しないことが確認されない限り、複数の公開アクションの前にフォローリストの取得を待機する（[#99](https://github.com/nostur-com/nostur-ios-public/pull/99)、[#97](https://github.com/nostur-com/nostur-ios-public/pull/97)）。先行するリレーヒントの解決に失敗した場合、[2a421fd](https://github.com/nostur-com/nostur-ios-public/commit/2a421fdad01d468d34f1d229c9e336034ecf638f) は永続化された接続統計を用いて、ローカルリレーや認証済みリレーとあわせてエラーの出ている書き込みリレーを除外する。稼働が確認されているリレーを優先し、ヒントを省く場合もある。

### PhantomBot {#phantomyard-phantombot}

PhantomBot [v1.1.563](https://github.com/phantomyard/phantombot/releases/tag/v1.1.563)〜[v1.1.566](https://github.com/phantomyard/phantombot/releases/tag/v1.1.566) は TypeScript エンジンを Rust へ移行し、デスクトップ版 PhantomChat のサインイン情報とチャットを取り込む。ただし、同一鍵での検証が通らない限り元の状態は保持される。デスクトップおよび CLI 向けのプレリリース [v1.1.572](https://github.com/phantomyard/phantombot/releases/tag/v1.1.572) では、既存のハンドオフ制限の範囲内で、スケジュール済みジョブやループが @メンション経由で作業を委任し、対象の Nostr ベースグループ内でチームメイトを管理できる。PhantomBot [v1.1.574](https://github.com/phantomyard/phantombot/releases/tag/v1.1.574) は各プラットフォーム向けの公開バイナリを配布しており、進行中のバックグラウンドエージェント実行を示すリレーベースのグループ入力中プレゼンスを備えている。

### Vector {#vectorprivacy-vector}

Vector は [v0.6.0-19](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-19) で刷新版の公開ベータプレビューを開始し、メッセージ検索と Forum Channels を搭載した。[v0.6.0-22](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-22) までの後続ベータビルドでは、フォーラム投票とゲームオーバーレイが加わっている。応答の遅いサイナーに対するリトライ処理も含まれ、読み取れないメッセージを保持する。

### cordn-kmp {#vitorpamplona-cordn-kmp}

[v1.9.0](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.9.0) の Wasm ターゲットにより、Amethyst の Web アプリで [Cordn](/ja/topics/cordn/) グループを利用できるようになった。リリース [v1.8.1](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.8.1) はシーリング前にキャッチアップを行い、グループごとの順序付きアウトボックスを追加している。対応するコーディネーターとの間で、入力中表示とプレゼンスのネゴシエーションも行う。

### Marmot KMP {#vitorpamplona-marmot-kmp}

リリース [v3.9.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.0) は White Noise のステッカー参照を読み取りつつ、MDK 0.24 の投票取り下げと同一秒の投票修正を処理する。システム行とダイレクトチャットの分類も整合させ、[v3.9.1](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.1) は Quartz 2.41.0 を組み合わせている。これより前の [v3.8.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.8.0) ではアウトボックスの更新を公開し、KeyPackages を繰り返し発行したり受け取るべき履歴を放棄したりすることなく、保留されていたデバイスグループ処理を再開する。

### Quartz {#vitorpamplona-quartz}

[v2.40.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.40.1)〜[v2.43.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.0) では、個人受信箱、プライベート、[NIP-17](/ja/topics/nip-17/)、認証済み [Blossom](/ja/topics/blossom/) の各ポリシーに加え、Kotlin/Wasm での [NIP-07](/ja/topics/nip-07/) 署名や、リプレイおよびアイドル切断の修正を伴う [NIP-70](/ja/topics/nip-70/) リレーサーバー保護が追加された。v2.42.0 ではリモート署名が[応答サブスクリプションを待機する](https://github.com/vitorpamplona/quartz/pull/234)ようになり、[v2.43.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.1) で Quartz はリスナー開始前に到着する[早期の保存済みイベント終了通知を保持する](https://github.com/vitorpamplona/quartz/pull/242)ことで初回のフォールバック遅延を回避している。タグ付けされた [v2.44.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.44.0) は、grantless.org、canvasstr.org、およびリファレンスクライアントとの相互運用のため、Quartz に [Catallax の kind 33400–33402](https://github.com/vitorpamplona/quartz/pull/245) を実装した。新たなクラウドファンディング目標額やアービター手数料とあわせて外部フィールドも保持し、元のパトロンによる条件管理と、認可済みアービターおよびワーカーのコピー上でのロール状態を備えている。

### Ditto {#soapbox-pub-ditto}

Ditto [v2.46.16](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.16) では、Android 版が稼働中のサイナーなしでもコールドスタートできるようになり、ハイライトコメントのフィードタグとメンションタグを公開する。続く [v2.46.17](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.17) は[ファイルごとに一度だけ確認を求める](https://github.com/soapbox-pub/ditto/commit/c4cf21179f4ba1f4edb01141b343d9433270de4b)挙動を [Blossom](/ja/topics/blossom/) サーバー横断で導入し、Primal メディアを改善したほか、初回向けの絵文字パックやコピーしたイベント ID へのリレーヒント付与も追加した。[v2.46.17 以降のソース](https://gitlab.com/soapbox-pub/ditto/-/commit/b52ca3e9ce5417515158da3d72cf03424efb5256)（展開は未確認）では、空の kind-30078 レコードとプロフィールアドレスの削除によって削除済み Monero ウォレットを消去しつつ、リレーが暗号化コピーを保持し続ける可能性を警告している。

### BLOCK 21 Launcher {#block-21-launcher}

[BLOCK 21 Launcher](https://gitworkshop.dev/npub1game7p6056vxdqc8vvtcs69fn9mytxye8u4yv4w44629pltmht5qv5956k/relay.ngit.dev/block21-launcher) 1.3.3 は、署名済みの [NIP-82](/ja/topics/nip-82/) および別個のゲーム展開レコードを伴う、Linux と Windows 向けの初期リリースを公開した（[1](https://njump.me/nevent1qqs0hpxnuxldt0rhmlpwayvyx6mw8cslfl73ad5qadp7dkhurr7grqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgw9e7vy)、[2](https://njump.me/nevent1qqsxjr73qhzrtgy9xs0ldzcky45eccff6mz3ff7cqandvu7wj66rgqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgh6jhkq)）。ソースではインストールや更新の前にパートのハッシュ値を検証する。

### Fire Wisp {#mptfire-firewisp-web}

Fire Wisp Web の `main` ソースは、[Marmot グループチャット](https://github.com/mptfire/firewisp-web/commit/aa7cc41a60d74fee59fc7bfe4c50cab8275b21ad)（複数メンバーの履歴保持、Cordn エントリーポイント）に加え、[ライブイベントのレイドと Zap ゴール](https://github.com/mptfire/firewisp-web/commit/7a600d7f1471c961f02ca4eeadd66025d765a836)を追加し、配信コメントのスレッド修正やリレー ACK タイムアウト後も継続する NWC 待機も備えた。Android 向けに公開された [v1.3.18 APK](https://github.com/mptfire/wisp/releases/tag/v1.3.18) は、Forums を用いて DM やチャットルームを NIP-7D の kind-11 フォーラムスレッドおよび NIP-22 の kind-1111 返信から分離している。選択可能なプリロード済みリレーやカスタムリレーでのリレー認証と制限付き公開に対応し、オプトイン方式の NIP-85 プロバイダーアサーションについても文書化している。[v1.3.19 までのリリース](https://github.com/mptfire/wisp/releases/tag/v1.3.19)では、オプションの Scruple eCash チップと、オフラインの [Blossom](/ja/topics/blossom/) キャッシュを備えたアーケードバンドルが加わった。より新しいピアリレーのフォローリストを優先する仕組みにより、古い kind-3 の書き込みも防いでいる。[v1.3.20](https://github.com/mptfire/wisp/releases/tag/v1.3.20) は Scruple チップをオフラインで検証し、チップ通知 UI を追加したほか、フィードやプロフィールの kind-16 リポストを認識し、フィードを専用 DM リレーから切り離して読み取り専用設定も尊重する。

### Lievik {#jooray-lievik}

Lievik [android-v1.2.0](https://github.com/jooray/lievik/releases/tag/android-v1.2.0)（[署名済みリリース](https://njump.me/nevent1qqsps3vdl5e49vx2j3zypu9av30fe9y8ht0q7z8u2ta6nhvckkt4ecsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkc5xenq)）は、同じ対象に関するNostrノートとRSSアイテムを一つのカードにまとめ、評価とステータスを共有します。その対象についてのチャット告知も、同じカードに統合されます。

### Tansu {#oluengo-tansu}

[Tansu v0.5.0](https://github.com/oluengo/tansu/releases/tag/v0.5.0)は、読み取り専用アカウントも含めて、アカウントアクティビティの検査と署名済みイベントのJSONLエクスポートを追加しました。設定済みのどのリレーがイベントを保持しているかを確認でき、Android版では対応するローカル環境やTailscale構成を含むプライベートアドレスのリレーも許可されます。[リリース v0.5.5](https://github.com/oluengo/tansu/releases/tag/v0.5.5)は、ローカルでの署名済みフォローリストのエクスポートに加え、全体復元と不足分のみの復元を追加しました。続く[リリース v0.5.7](https://github.com/oluengo/tansu/releases/tag/v0.5.7)は、セットID付きのUsusマルチパートバックアップを読み書きします。中断された保存は不完全として報告し、残存ファイルは表示対象のバックアップから除外します。置き換えられたコピーは、まずゴミ箱へ移動します。[Usus v3.19.0](https://github.com/oluengo/usus/releases/tag/v3.19.0)は、Tansu v0.5.7 が利用する中断耐性のあるNostrバックアップ形式を提供します。書き込みが中断されても直前の完全なバックアップはそのまま残り、v3.19.0 より古いUsusはこの新形式を読み込めません。[Tansu v0.5.9](https://github.com/oluengo/tansu/releases/tag/v0.5.9)の公開ザップページでは、送金者と受取人が元のノートとともに表示されます。合計額の集計では追加リレーとザップで参照されたリレーにも問い合わせ、網羅が不完全になり得る旨の注記を添えています。

### grain {#0ceanslim-grain}

Grain [v0.9.0](https://github.com/0ceanSlim/grain/releases/tag/v0.9.0)は、リクエストの欠落による履歴同期の欠損を修正し、重複した置換可能イベントによって保存済みコピーが削除される問題を防ぎます。保持管理ではドメイン障害中もキャッシュ済みの認可リストを維持し、リストが読み込まれていない場合は保護対象のパージをスキップします。

### nosvelte {#akiomik-nosvelte}

nosvelte [v0.6.2](https://github.com/akiomik/nosvelte/releases/tag/v0.6.2)は、IDが一致しないイベントを拒否し、リクエストベースのフックとコンポーネントがリレー購読を発行するよう修正しました。また、リレー接続状態のフックではキーごとに最新の値のみを保持します。

### Cashu.me {#cashubtc-cashu-me}

Cashu.meは[0.4](https://github.com/cashubtc/cashu.me/releases/tag/0.4)で、NWC接続の切断と同時リクエストに対処し、npub.cashのLightningアドレス統合を集約したほか、ザップのリアルタイム更新を追加しました。

### diVine {#divinevideo-divine-mobile}

[diVine 1.0.50](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.50)はシリーズをAndroidギャラリーへエクスポートでき、タグ付きAndroidソースではイベント本文に重複させずに[キュレーションリストの説明](https://github.com/divinevideo/divine-mobile/pull/12640)を[NIP-51](/ja/topics/nip-51/)タグに保持し、公開済みシリーズのエピソードに[作成者証明](https://github.com/divinevideo/divine-mobile/pull/12258)を追加しています。未リリースの `main` にはデフォルトで無効な `privateVideos`（開発環境でテスト済み、本番未検証）が含まれており、作成者限定のアップロードと[復元可能なクリップ](https://github.com/divinevideo/divine-mobile/pull/12772)を担います。同じ未リリース版では[読み込み初期のプロフィールや NIP-05 の編集](https://github.com/divinevideo/divine-mobile/pull/12827)を保護し、[プロフィール保存](https://github.com/divinevideo/divine-mobile/pull/12786)を全リレーに対して古いkind-0イベントに備えて保留するほか、[Blossomチャンク転送の再試行・再開および削除時キャンセル](https://github.com/divinevideo/divine-mobile/pull/12816)を修正して[動画より先に削除イベントを取得](https://github.com/divinevideo/divine-mobile/pull/12820)します。再起動後にオンラインになると[未公開のフォロー・アンフォローを再試行](https://github.com/divinevideo/divine-mobile/pull/12807)し、リレーの確認と削除を通じて[端末間のリポストを整合](https://github.com/divinevideo/divine-mobile/pull/12787)させます（読み取り結果が確定しない場合は重複する可能性があります）。アプリを開いてオンラインの間は[ユーザーリストのリレーを再試行](https://github.com/divinevideo/divine-mobile/pull/12780)し、再接続時もライブ購読を維持します。[端末アイデンティティの切り替え](https://github.com/divinevideo/divine-mobile/pull/12750)ではまず読み取り可能な古い鍵を保持し、[リモート署名者の切り替え](https://github.com/divinevideo/divine-mobile/pull/12753)ではローカル鍵を残します。さらに、新規予約動画では対応リレー上でのみ[音声と字幕が公開まで保留](https://github.com/divinevideo/divine-mobile/pull/12777)され（本番未検証）、それ以外の場合は公開後の再オープン時に送信されます。

### njump {#fiatjaf-njump}

njump [v0.3.1](https://github.com/fiatjaf/njump/releases/tag/v0.3.1)は、見つからないプロフィールのキャッシュ期間を六時間から一分へ短縮し、運営者が設定したリレーへの到達性を保ちながら、訪問者が指定するメディアとリレーの接続先をパブリックアドレスに制限しました。パッケージングは[v0.3.2](https://github.com/fiatjaf/njump/releases/tag/v0.3.2)で修正されています。

### Avestruz {#glima-avestruz}

[v0.1.9](https://github.com/glima/avestruz/releases/tag/v0.1.9)のプロフィール画面では、読者がノートを選択せずにユーザー単位のザップを送れるようになり、鍵共有のためにそのプロフィールのNostr URIをエンコードしたQRコードも表示されます。

### Citrine {#greenart7c3-citrine}

安定版のCitrine [v3.4.2](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.2)は、新しく追加した静的ウェブクライアントを即座に配信し、再起動後も保持します。このリリースでは、保存時とクリーンアップ時のイベント有効期限の処理も修正されました。未リリースの `master` には、データベースのバックアップを毎日実行できるほか、週次や月次の選択肢と任意の保持設定も備えた[バックアップ制御](https://github.com/greenart7c3/Citrine/commit/c970846bfd9a669203a4992f4562a4b01df77d90)が追加されました。

### Nalgorithm {#jooray-nalgorithm}

Nalgorithm Android [1.0.5](https://github.com/jooray/nalgorithm/releases/tag/android-v1.0.5)は、正常な項目を保持したまま、形式が不正なフォローリストのエントリを無視します。個別に無効なインタラクションもスキップします。

### XMRadar {#kyc-rip-xmradar}

XMRadar [v0.6.27](https://github.com/KYC-rip/xmradar/releases/tag/v0.6.27)では、投稿画面から[Blossom](/ja/topics/blossom/)経由で MP4 や WebM の動画に加えてMOVファイルも添付できるようになりました。パッケージ化されたこのリリースには、引用参照も含まれています。

### Hanami {#letdown2491-hanami}

公開されたHanamiの[v0.14.1リリース](https://github.com/Letdown2491/hanami/releases/tag/v0.14.1)では、[Blossom](/ja/topics/blossom/)サーバーがURLセーフ形式と標準形式の両方のbase64認証トークンを受け入れるよう更新された。[Hanami v0.14.2](https://github.com/Letdown2491/hanami/releases/tag/v0.14.2)はそのデコーダーを維持しつつ、アップロードとバックアップの認可を別途厳格化し、別の所有者が自身のコピーを削除してもユーザーのミラーコピーを保持する。

### Linky {#linky-fit-linky}

[linky-v26.12.4](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.4)では、連絡先へのメンション、グループ一覧の共有、引用元へのジャンプ、そしてリレーの裁量に委ねられる署名付きアカウント削除リクエストが追加された。[mainにマージされた](https://github.com/linky-fit/linky/pull/1032)変更は、キャッチアップ時の受信箱ページを保持し、単一のACKで送信を進め、古いソケットを置き換え、遅れて届いたLightningアドレスを適用するほか、ネイティブiOSの署名と検証も加えている。[オープン中のPR](https://github.com/linky-fit/linky/pull/1038)ではNostrプロキシ決済向けにドラフトのkind 24141が提案されており、選ばれた連絡先が非公開の銀行振込指示を受け取る前に、連絡先がオファーを確認して承諾できる。示されているのはローカルでの合成テストのみで、実資金での実行や採用は主張されておらず、[アップストリームへの取り込み](https://github.com/linky-fit/linky/issues/1039)は別途追跡されている。

### Transponder {#marmot-protocol-transponder}

[transponder-v0.4.0](https://github.com/marmot-protocol/transponder/releases/tag/transponder-v0.4.0)リリースでは、失敗したAPNsおよびFCMへの配信を最大五分間リトライし、高負荷時や中断時でもイングレスキューとプロバイダーキューが有効なトリガーを処理し続けるほか、起動時にリレーURLを検証する。アップグレードする運用者は、これまでリレーURLに含めていたパスワードをローテーションすべきである。

### Haps {#mmalmi-haps}

Hapsの[v0.1.45](https://github.com/mmalmi/haps/releases/tag/v0.1.45)では、デフォルトで暗号化・圧縮されたカタログアップロードを導入し、作者のスクリーンショットを16枚まで掲載できるようにした。後続の[v0.1.46](https://github.com/mmalmi/haps/releases/tag/v0.1.46)（デスクトップ向けバイナリ）では、デフォルトのしきい値の下でインストール済みの未監査リリースを更新またはロールバックできるようになり、新規インストール、監査済みインストール、より厳しいしきい値、警告、ミュート済み公開者の各チェックはそのまま維持される。

### Equinox {#newrizen-equinox}

[v2.1.2](https://github.com/newrizen/equinox/releases/tag/v2.1.2)までに、Equinoxは通知フィード（未読表示と元投稿へのリンク付き）とアプリ内・外部アラートを追加した。続く[v2.1.4](https://github.com/newrizen/equinox/releases/tag/v2.1.4)リリースでは、再インストールに備えて暗号化されたアプリ固有の公開者フォローをNostr上で同期するが、リレーのエントリは削除しない。取りこぼしたお気に入りを再試行し、同期途中の変更も保持する。

### Readstr Desktop {#privkeyio-readstr-desktop}

デスクトップ版の[v0.5.1](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.1)および[v0.5.2](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.2)では、いずれかが拒否されても対応済みのイベントkindを再試行し、リレーが上限を課す場合には大きなフィルターを分割することで、クライアント間の状態同期を維持している。

### Granary {#snarfed-granary}

Nostr連携では、`nostr` エクストラが[v13.0](https://github.com/snarfed/granary/releases/tag/v13.0)で必須となった。変換処理は引用投稿へのリンクを保持し、NostrのproxyタグをActivityStreamsの正規プロキシリンクへマッピングする。また、フォローイベントでは空のcontentを使い、一貫したシリアライズを行う。

### Tender {#tajava2006-tender}

Tenderの[android/v0.3.1](https://github.com/tajava2006/tender/releases/tag/android/v0.3.1)から[v0.4.0](https://github.com/tajava2006/tender/releases/tag/android/v0.4.0)では、Lightningインボイスおよびアドレス決済に加えてZapと転送レジュームが改善されたが、着信インボイスの受け取りにはアプリの起動が必要となる。[v0.4.1](https://github.com/tajava2006/tender/releases/tag/android/v0.4.1)のAPKは、メンテナーのテストにおいてNWCによるZap準備時間を約4秒から0.4秒へ短縮した（Lightningでの送達は変わらない）。旧ビルドでは移行済みウォレットを開けない。

### Staircase {#tools-relay-staircase}

Staircaseのforgeリリース[v0.1.64](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.64)では、元のローカルコピーがなくてもCordnが複数のコーディネーターにまたがってチャットを解散できるようになり、鍵マーカーによってnpub紐づけ確認済みのメンバーを識別できる。十二月29日リリースの[v0.1.65](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.65)は、Androidとデスクトップでダウンロード済みの暗号化添付ファイルをデフォルトで30日間保持し、有効期限の設定と消去操作を備える。Web版では引き続き閲覧時に添付ファイルを取得する。続く十二月30日リリースの[v0.1.66](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.66)は、初回同期より先にローカルチャットを開き、公開済みのリンク端末状態を待ってからローカル状態を破棄する。また、Amberの承認をバッチ処理し、重複プロンプトや処理中の再表示も回避している。

### LibreTag {#jooray-libretag}

タグ追跡アプリのLibreTagは、[v0.19.0](https://github.com/jooray/libretag/releases/tag/v0.19.0)でリレーおよびブリッジの報告とアラート通知タイミングの信頼性を高め、鍵を変更してもトラッカー履歴を保持する。[署名済み0.19.1リリース](https://njump.me/nevent1qqszq6c3rph9f4mngmexr5ahdcpdjm5uvug4zdkmrvekkmzv4l569jqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkl0gvq6)では、ファームウェアがペアリング解除前にタグデータを消去する。ただし、メンテナーがこの新しいペアリング解除動作をテストしたのはシミュレーション環境のみである。

### Wavestr {#oluengo-wavestr}

ライブ配信アプリの[Wavestr v0.17.1](https://github.com/oluengo/wavestr/releases/tag/v0.17.1)は、受信したライブイベントの署名検証と、ブラウザーセッション限定のウォレットオプションを追加した。[署名済みリリース](https://njump.me/nevent1qqsdc95rwe4y8l2ztawuefsqjwhukqrypn5ukczuux5qdmk9qp955ncprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjacd0)では、Webに加えてAndroidとデスクトップへの対応が示されている。Androidのバックアップでは、ウォレットおよびリモートサイナーの接続情報が除外される。端末間での上書きを防ぐため、Nostrベースのお気に入り同期ではまずリレー上のコピーを取得し、前回同期時のコピーを基準にスリーウェイマージを行う。これにより、独立した編集や意図的な削除も失われずに残る。Webの同期状態は現在のNostrアカウントに追従する。

### NYM {#spl0itable-nym}

NYMはGitHubバイナリをアップロードせずに[v3.76.545+1188](https://github.com/Spl0itable/NYM/releases/tag/v3.76.545%2B1188)をタグ付けした。ソースコードの変更は、任意のTor/onionリレーに加え、近接スマートフォン間のストア・アンド・フォワード型メッシュメッセージとオンラインのスマートフォンへの封印されたハンドオフを対象としている。これとは別に、十二月30日の[署名済みZapstoreリリース](https://nostr.at/nevent1qqsrvf5ake6q9wanzf50y05gjynzwa4ekk45kswms8v2cca9fkd58mcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfcp9g8)は、対応する署名済みパッケージイベントと入手可能なAPKを伴ってAndroid 3.76.545を公開している。ストア上のバージョンコードは1193であり、GitHubタグのラベルとは異なる。これらの情報源からは、GitHubビルドとのバイト単位の一致や他プラットフォームでの配布は裏付けられない。

### Amethyst {#vitorpamplona-amethyst}

Amethystの`main` [ブラウザクライアント](https://github.com/vitorpamplona/amethyst/pull/5235)（DM、グループ、通話、アップロードに対応）は[app.amethyst.socialで公開中](https://github.com/vitorpamplona/amethyst/pull/5274)だが、ログインは未検証である。未リリースの`main`は、ユーザーホスト型の[Blossomおよびスプリットパスリレー](https://github.com/vitorpamplona/amethyst/pull/5246)と[安全に編集できるリレー設定および再開可能な同期](https://github.com/vitorpamplona/amethyst/pull/5230)を追加し、新規DM受信箱向けにrelay.nostr.comを[relay.nostrcheck.me](https://github.com/vitorpamplona/amethyst/pull/5275)へ置き換えている。これには[`amy`スクリプティングとリモートサイナーのペアリング制御](https://github.com/vitorpamplona/amethyst/pull/5240)、フラグ制御の[`amy mcp --app`](https://github.com/vitorpamplona/amethyst/pull/5276)、該当アカウントのキャッシュデータのみを使う[事前承認用のリモート署名同意プレビュー](https://github.com/vitorpamplona/amethyst/pull/5259)も含まれる。さらに、[Iris GamesのNIP-82マニフェスト](https://github.com/vitorpamplona/amethyst/pull/5224)を描画し、NIP-75ゴールを伴う[Catallax互換バウンティ](https://github.com/vitorpamplona/amethyst/pull/5286)に対応するほか、NIP-34向けには承認必須の[翻訳PR](https://github.com/vitorpamplona/amethyst/pull/5280)を追加し、署名の拒否やタイムアウト後も保持され重複送信を防ぐ[NIP-37のGitイシュー下書き](https://github.com/vitorpamplona/amethyst/pull/5262)を保存する。zap.streamの[標準HLSフォールバック](https://github.com/vitorpamplona/amethyst/pull/5283)はiOS/macOSのソースコードのみに存在する（Apple向けリリースは未確認）。個人向けAndroidプレリリース[v1.23.0-personal2](https://github.com/vitorpamplona/amethyst/releases/tag/v1.23.0-personal2)は応答性改善の作業（#53でマージされたソース）を収録し、ハートビートがなくても直近に応答したDVMを表示するほか、長押しでのカスタムザップも追加している。

### Zap Cooking {#zapcooking-frontend}

タグ未付与のフロントエンド`main`（本番展開は未確認）は[統合コンポーザー](https://github.com/zapcooking/frontend/pull/1296)を追加し、未署名下書きの[Recipe/Readプレビュー](https://github.com/zapcooking/frontend/pull/1373)と内容を保持する[返信・引用の切り替え](https://github.com/zapcooking/frontend/pull/1382)を備える。[一分間の署名タイムアウト](https://github.com/zapcooking/frontend/pull/1345)により編集のロックが解除され、遅れて届いた署名は無視される。[Pantry限定の投稿および再試行は受信箱リレーをスキップする](https://github.com/zapcooking/frontend/pull/1297)。クライアント横断の著者署名による[レシピコメント削除](https://github.com/zapcooking/frontend/pull/1346)では返信が保持される。[編集競合ガード](https://github.com/zapcooking/frontend/pull/1356)は開く際と公開時（外部署名後を含む）に状態を検証し、より新しいレシピ版や削除があれば確認を促す。ただし、同時書き込みの防止や、スキップまたは到達不能なリレーのみにあるイベントの検知はできない。暗号化されたkind-30078の[ウォレットバックアップ](https://github.com/zapcooking/frontend/pull/1363)は[Sidecar/Wispからの復元](https://github.com/zapcooking/frontend/pull/1274)に対応し、二つのリレー確認を必要とし、未確認リレーを報告する。成否が不明なワンタップNWC/Sparkザップは、[再確認を求めず保留状態](https://github.com/zapcooking/frontend/pull/1383)にとどまる。検討中の[マルチウォレット提案](https://github.com/zapcooking/frontend/pull/1377)は、ブラウザウォレットと並行してNWCとSparkの接続を維持し、アカウントおよびブラウザごとの支払元選択を記憶する構想である。さらに、ポップアップなしでSidecarとCoasterを検出する仕組みも想定している。これとは別に、[PR #1281](https://github.com/zapcooking/frontend/pull/1281)と[コミット2693d5f](https://github.com/zapcooking/frontend/commit/2693d5f342962eba62c86578a261dbde0a72a1f3)は、対象となるLightning課金会員向けのスケジュール済みNostr DM更新リマインダーを扱う（会員資格・終了日ごとに一件送信し、実行失敗時の通知を備える）。ソースには四つのリレーが列挙されている。本番マイグレーション記録によればリマインダーは十二月29日15:03 UTCに有効化されたとされるが、最初の配信DMは独立して確認されていない。[Android](https://github.com/zapcooking/zap_cooking_android)向けでは、[署名済み1.10.3](https://njump.me/nevent1qqsxr98p8x204ametw2amq70d98pqeu44z298h8nlqrrdnuj035ku3qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetklegqtt)によりAmberなどの外部サイナー使用時のプライベートメッセージ読み込みが復旧した。

### Armada {#armada}

[Armada](https://armada.buzz)は[署名済みリリース](https://njump.me/nevent1qqs25424qcq904temdf0pv8aa6565wy844vrknapj3hjcg04fj7rc8cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk63v6rk)を公開し、スレッド、未読マーカー、サブチャンネル、参加リクエストを追加した。これらの機能はいずれも、リレーベースのサーバーのみに適用される。

### NoorNote {#77elements-noornote}

NoorNoteの[署名済みリリース](https://njump.me/nevent1qqs8vcd3c2vhf04x7kxtx4lg3vhzx83ctelhhungg4h6z6jmyd4u3vsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcqxn8t)は、デバイス横断の電子書籍ライブラリと、抜粋をノートへ直接引用する機能を追加した。これらにはnostr.buildダッシュボードも含まれ、2.3.2では条件を満たすアカウントプラン向けに電子書籍の直接アップロードが加わっている。十二月29日付の二件の署名済みノート（[一方の投稿](https://nostr.at/nevent1qqs95k0vt9l0l8melka0rtl03aqmzrnf6km3dpk5v2vrgu5tuyshn0qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknp0zdf)と[別の投稿](https://nostr.at/nevent1qqsqdlxy5ny9reg0u6r2thu7hwuv9kpt8jypz42e97rm8k8l0ftm9rcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk7j93d4)）は、Android 2.3.3および2.3.4を扱う。Android 2.3.3では、フォロー、ブックマーク、ミュート、トライブに三方向マージを採用している。このマージは削除や該当するプライベートメタデータを保持し、同期中に行われた編集をキューに積む。続くAndroid 2.3.4は返信を端末上でフィルタリングする。フォロー中の投稿者や「Not spam」と明示された投稿者は表示されたままとなり、ユーザーは非表示の返信を開示して判定を上書きできる。GitHubには2.3.3および2.3.4に対応する公開リリースタグが存在せず、他プラットフォームも未確認である。

### GitWorkshop {#gitworkshop}

GitWorkshopのNostrネイティブgit向け[署名済みリリース](https://njump.me/nevent1qqsdxz8tvew6u0jjzcms6fwm2gpvm2wn79xq5kdjn2n0rptm9jtx92cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkymclfl)では、プルリクエストのリビジョンを比較し、レビュアーが確認した差分を再度開けるようになった。また、リポジトリ横断のレビューやエージェントからの返信も受信箱に取り込まれる。

### Imwald Android {#git-imwald-eu-silberengel-imwald-android}

Imwald Androidの先行する[署名付きリリース](https://njump.me/nevent1qqsqfrd4j2hwxww65z6d45jtwskxz2qshpdvuw4zh3ysuan5qc4k0agprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8e70ns)は、Amberの利用を復旧させ、下書きノートの検索と埋め込み、および公開済みのkind 30030絵文字パックを追加しています。バージョン0.5.28では従来のプライベートDMのUIを削除しました。十二月29日のAndroid版[v0.5.31](https://git.imwald.eu/silberengel/imwald-android/releases/tag/v0.5.31)は、E/eイベントタグを省略したZapstoreのコメントを含め、A/a座標からアドレス指定可能なスレッドルートを解決します。このリリースではパブリック検索リレーの用途をデフォルトで検索とID照会に限定しており、フィードとスレッドはインボックス・アウトボックス方式のルーティングに従います。そのルーティングでも、明示的に記載されたリレーは引き続き利用できます。[署名付きノート](https://nostr.at/nevent1qqs23f2n67zsg9nuv4gpvdmur0kqea9ecnu2fm75w4zw9kdagjkj9ksprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfrhm06)とZapstoreの掲載内容はフォージのリリースと一致していますが、実行時の動作は未検証のままです。

### SkateSpots {#skatespots}

[SkateSpots](https://skate-spots.org)は、111ビルドにわたるAndroidの[リリースシリーズ](https://njump.me/nevent1qqs868w0mavnx9xtm76gh0tq9ydgv73xg8cm7uutu27g4y5nlhmn38gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkenngxp)を通じて、バックグラウンド状態でのNostrグループ通話の応答確認と不在着信の処理を改善しています。このシリーズでは暗号化ルームの復旧も改善し、従来の[NIP-17](/ja/topics/nip-17/)メタデータポーリングを廃止しました。

### Hopp {#gitlab-com-nodesignal-hopp}

[署名付きリリース](https://njump.me/nevent1qqswe890tdz8qdf9ekmtwd2cnmzxzh45980wv2pmshxu4qq9y6mauesprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk9apx65)が公開された[Hopp](https://gitlab.com/nodesignal/hopp)では、ポッドキャストのリスナーがNostr上の対象エピソード配下にクリップを公開できます。リプレイ再生では、元のライブチャットをタイムラインおよび別ビューとして含めることができます。

### Agora Spot {#gitlab-com-soapbox-pub-agora}

Nostr対応のBitcoin寄付アプリである[Agora Spot](https://agora.spot)（[公式プロジェクト](https://gitlab.com/soapbox-pub/agora)）は、[署名付きリリース2.12.3](https://njump.me/nevent1qqsqtts93y02kjswsg4t3h39lnlzqysmu3n9uf77aqheh7v9w50s22sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8a0p67)を公開しています。支払い前にZapの受取人を特定し、支払いを検出できた後にのみキャンペーン寄付およびBitcoinのZapを集計します。

### Magnetar {#awake-devel-magnetar}

プレリリース版[v0.4.0](https://github.com/awake-devel/magnetar/releases/tag/v0.4.0)は、同じ秒に集中したバーストを履歴の終端とみなさずに、中断したNostrクロールの巡回を再開します。Nostrイベントとリレー設定を新しいデータベースへコピーする仕組みで、旧データベースのままでは起動できません。

### Dogfight '44 {#smartalb-dogfight-44}

ブラウザゲーム[Dogfight '44](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/README.md)は[Nostrロビー](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/docs/MULTIPLAYER.md)からアリーナを検索し、デフォルトではWebRTCを使用しつつ、実験的なNostrリレー経由のゲームプレイにも対応しています。タグ付きの[v2.7.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.7.0)では署名付きの飛行隊メンバー管理フローとオプトインの暗号化ログブック同期が導入され、[v2.13.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.13.0)で初回ログイン時の復元と機体塗装へ拡張されました。続く[v2.9.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.9.0)は、保護されたNostr向けおよび飛行隊向けのマッチ内テキスト無線を追加しています。[v2.11.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.11.0)では、公開のReady Room（ゲスト閲覧とサインイン後の投稿に対応）とプライベートなNIP-17アリーナ招待が加わりました。さらに[v2.14.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.14.0)はアリーナを拡張し、既存の[nsite](/ja/topics/nip-5a/)ミラーへリンクしています。本番デプロイには、双方のBlossomプロバイダーに対するサーバー単位・単一ワーカーの上限付き再試行（[v2.15.2](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.2)）と、毎日のレプリカ検証および修復（[v2.15.3](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.3)）が追加されています。タグ付きのゲームプレイや本番ミラーとは別に、マージ済みの`main` CI（[PR #144](https://github.com/SmartALB/dogfight-44/pull/144)、[PR #149](https://github.com/SmartALB/dogfight-44/pull/149)）は、チェック通過後に対象の機能・バグ修正ブランチごとに一つのBlossom nsiteプレビューを用意し、直近で合格したプレビューを保持します。

### nostrface-relay-startos {#bitcoinismoral-nostrface-relay-startos}

nostrface-relay-startos [v0.4.0_10](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_10)（パッケージ検証済み、稼働中のStartOSへのインストールは未実施）は、Giteaの検出対象を接続済みアカウントのリポジトリに限定します。パブリックミラーリングはデフォルトでオフとなっており、プライベート公開にはオプトインとトピックの指定が必要です（アップグレード時にはイベントを取り消さずに双方ともオフへリセットされます）。[v0.4.0_9](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_9)では、公開済みのみの記録とヘルスチェックでのエラー報告を組み込み、失敗が発生しても同期を継続するようにしました。

### relayscout {#jxck-s-relayscout}

リリース[v0.1.5](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.5)は、応答の遅いソースがタイムアウトしても完了済みのディスカバリ読み取り結果を保持します。これは、各ソースに単一の接続と独自のメモリ予算を割り当てた[v0.1.4](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.4)に続く変更です。

### iris-kit {#mmalmi-iris-kit}

Hashtreeは[runtime-v0.2.62](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.62)および[runtime-v0.2.64](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.64)で、置換可能イベントの保持とNegentropy同期に対応した二つのデフォルトリレーを追加しています。共通のNostrヘルパーは記事の画像URLをサニタイズし、Hashtreeのツール群は潜在的にアクティブなコンテンツをダウンロードとして配信します。

### nostr-pubsub {#mmalmi-nostr-pubsub}

TypeScriptトランスポートのリリース[nostr-pubsub-ts-v0.5.56](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.56)は、リレーが報告する時刻までリレーからの読み取りを停止し、Damusのリレーで使われている文言を認識します。

### Plebeian Signer {#plebeianapp-plebeian-signer-v3}

Plebeian Signer [v1.6.0](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.6.0)は、平易な表現の承認プロンプトと保存済み権限にサイトまたはリレーの名称を明示します。また、認可されたPlebeianノードがステータスアラートを発行し、復旧を報告する際にそのアラートを閉じることもできるようになりました。

### Bouquet for Android {#kengirie-bouquet-android}

Bouquet for Androidは[NIP-5A](/ja/topics/nip-5a/)サイトを読み込み、署名付きマニフェストをNostrリレーから、ファイルを[Blossom](/ja/topics/blossom/)サーバーから直接取得します。[v0.3.0](https://github.com/kengirie/bouquet-android/releases/tag/v0.3.0)アップデート（十二月30日に[Zapstoreで署名済み](https://njump.me/nevent1qqsy4a07g6qxmhzkl7dkk05lmw63m4gc98r9h9dknlhl8ldejlw4fegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkt52tkv)）は、10分間アクティビティがないと停止するフォアグラウンドサービスにより、システムブラウザでウェブサイトを利用可能な状態に保ちます。

### Voca {#zapstore-voca}

VocaはZapstoreでAndroidパッケージ版の[v1.10.0](https://njump.me/47403782a94f89a3af2126b04eaa15d7bd8e059a555ab3e9df99b0f460191cae)を公開し、全文の[Nostr記事](/ja/topics/nip-23/)をRSSやAtomと並べて購読受信箱に保存するための暗号化ローカルデータベースを追加しました。このリリースにはNostrリレー処理の修正も含まれています。

### Nix Relay {#satstack-nix-relay}

Nix Relayのタグ付き[v0.2.0](https://github.com/satstack/nix-relay/releases/tag/v0.2.0)リリースでは、NixOSのstrfry運用向けflakeが公開されています。

### Nymbot {#spl0itable-nymbot}

Nymbotの[開発者署名付きAndroid 1.0.11](https://nostr.at/nevent1qqsplpn05hettl5r4d8p63hzz5l0ft2e3kz2lt7paflyhplxvf0fzpsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkxavy0a)は、端末間で編集内容を同期します。二つの経路からの返信を重複排除し、重複スケジューリングも防止します。リポジトリタスクとリサーチタスクは、無効化しない限りアプリを閉じた後もサービス上で継続します。チームタスクも同様です。

### OnlyBoosts Radio {#reedbtc-onlyboosts-radio}

OnlyBoosts Radioのアルファ版[1.0.0-rc30](https://github.com/ReedBTC/onlyboosts-radio/releases/tag/1.0.0-rc30) Android APKは、ウェブクライアントと互換性のあるNostrブーストノートの手動送信に対応しています。ウォレット資金による任意の自動ブースト設定も含まれており、設定内容はNostrへ同期されます。

### Randooom {#sixcy-26-randooom}

Randooomの公開[Android v2.4.1](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.1) APKは、チャットの通報・ブロック機能と音声メッセージを搭載しています。ローカル・通信経路・バックアップのメッセージ有効期限も加わりましたが、第三者リレーによる保証はありません。[v2.4.0](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.0)では、任意で利用できるフィード内公開アシスタントからの署名付きkind-1返信が追加されました。FirebaseアカウントとLiveKit通話は、Nostrメッセージングとは分離されたままです。

### rIRC {#sixcy-26-rirc}

Android向けの[rIRC v1.0.4](https://github.com/Sixcy-26/rIRC/releases/tag/v1.0.4)は、受信者の公開鍵が既知の場合にレガシーな[NIP-04](/ja/topics/nip-04/)ダイレクトメッセージに対応します。また、リレーの受信確認後にメッセージの送信ステータスを表示するようになり、明示的なリレー管理機能も追加されました。

### Nek.uno {#iami-earth-nekuno}

[Nek.uno](https://nek.uno/)の[v7.2.0](https://github.com/iami-earth/nekuno/releases/tag/v7.2.0)は、[ソース](https://github.com/iami-earth/nekuno/commit/c876205b92e97e576adf1f5db4313cc441aebe81)からブラウザ向けHTMLとAndroid APKのアセットを別々にパッケージ化し、招待コードによるマッチング、デフォルトでのグループ限定公開、そして公開ボードが遮断された環境でのピア検出に使える任意導入のスタンドアロン型制限付きNostrボードリレーを備えています。以前の[v7.0.0](https://github.com/iami-earth/nekuno/releases/tag/v7.0.0)では、MQTTや直接ピアリンクと並べて、HTMLとAndroidで共有する軽量な一時リレー同期が提供されました。Android版の[v3.0.0](https://github.com/iami-earth/nekuno/releases/tag/v3.0.0)から[v4.0.0](https://github.com/iami-earth/nekuno/releases/tag/v4.0.0)は署名付きNostrディスカバリー、MQTT、WebRTCを使用しており、[v3.0.1](https://github.com/iami-earth/nekuno/releases/tag/v3.0.1)で永続プロフィールが追加されました。

### PosterChan {#posterchan}

[Zapstoreのアプリ掲載ページ](https://zapstore.dev/apps/place.poster.chan)にあるAndroid 1.0.2800のリリースノートによると、トレンドや投稿の取得は選択されたリレー内にとどまり、ディスカバリー機能は再接続をまたいでリレー選択を保持します。[署名済みリリースイベント](https://njump.me/nevent1qqs8f30v3ghpv5gpnhzk4h9jerft3u94ww3xsxdwwg2rpzgths68lygprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsyk44m7swf9evxazyj0t9h3qmwkj0jkxzqs8hc2f39eautul2kh4strfmfl)は、このリリースそのものを特定しています。

### Brezn {#dabena-brezn}

BreznのAndroid向け[ビルド146](https://github.com/DaBena/Brezn/releases/tag/build-146)は、[共有されたNostrノートリンクを開き](https://github.com/DaBena/Brezn/compare/build-145...build-146)、対象のノートやスレッドを探す際に[安全なリレーヒントを使用します](https://github.com/DaBena/Brezn/commit/3dfdee60ca78da76733471f8920704adb4aba25c)。[ビルド150](https://github.com/DaBena/Brezn/releases/tag/build-150)は、設定済みアップロードサーバーのサブドメイン上にある[NIP-96](/ja/topics/nip-96/)のアップロードファイルURLについて、[スキームとポートが一致する場合に限り](https://github.com/DaBena/Brezn/commit/ef4199a425f8366b4d49e8a8fdd0980de08c7afa)受け入れます。

### Scroop {#scruple-money-scroop}

Scroopのタグ付き[v0.2.1](https://github.com/scruple-money/scroop/releases/tag/v0.2.1) arm64 Android APKは、フォーラムのScruple Zap（[#34](https://github.com/scruple-money/scroop/pull/34)を含む）を搭載し、v0.2.0で始まったメインネットのeCash対応を維持しています。SeedQRのインポート・エクスポートに加えて24語のフレーズからeCash残高と履歴を復元できるほか、要求時にのみユーザーのNostrリレーへ公開されるオプトイン方式の[暗号化リレーシードバックアップ](https://github.com/scruple-money/scroop/pull/40)を追加しており、保存コピーの確認とアカウント鍵による復号に対応しています。なお、置き換えられたコピーをリレーが保持し続ける場合があります。

### FolioSteward {#lonniev-foliosteward-mcp}

[FolioSteward v0.1.0](https://github.com/lonniev/foliosteward-mcp/releases/tag/v0.1.0)は十二月29日にタグ付けされた遺産管理向けのMCPサーバーです。[このリリースのREADME](https://github.com/lonniev/foliosteward-mcp/blob/229b76ef328df35e56242bd66df18b48e82e8b05/README.md)では、Nostrのnpubによるサインインと、npubをキーとして任意のNIP-05を添えられる連絡先名簿が説明されています。また、Secure Courier経由で署名付きの決定を送信し、応答イベントIDを保持する仕組みも文書化されています。

### Witchat {#barefootjoey-witchat}

[Witchat v0.2.0](https://github.com/BarefootJoey/witchat/releases/tag/v0.2.0)は、iPhone版Bitchatと相互運用でき、Bluetoothピアが通信圏外にあるときにNostrリレーを利用できるプライベートグループを搭載しました。メンテナーはWitchatとiPhone間でのグループ作成を検証していますが、リリースノート上では圏外時のNostr経路はテストされていません。Windowsの実行ファイルは未署名です。

### Streets {#eyemono-moe-streets}

[Streets v1.30.0](https://github.com/eyemono-moe/streets/releases/tag/v1.30.0)では、他のウェブサイトへNostr投稿を埋め込むためのコピー可能なHTMLが投稿メニューから提供されます。リリースタグと一致する[十二月29日の本番デプロイ](https://github.com/eyemono-moe/streets/actions/runs/52556331280/job/162612091209)により、この更新は[streets.eyemono.moe](https://streets.eyemono.moe)の公開サイトへ反映されました。

### Postilla {#isolabellart-postilla}

Postilla [v2.5.0](https://github.com/isolabellart/Postilla/releases/tag/v2.5.0) は署名済みAndroid APKを提供しています。設定済みリレーの範囲を超えて、Nostrの参照ヒントや投稿者が公開しているリレー一覧をたどります。アカウントごとにオプトインできる「All」経由のマーケットプレイス検索は、保存済みリレーを変更せずに一時的な接続先へ問い合わせ、有用な外部ソースを限られた期間だけ記憶します。発見自体は支払い対応を裏付けるものではありません。Android版ではAnonymousモードとNIP-29 Communitiesインターフェースが削除されました。Torは引き続き独立した設定のままです。

### Disgus {#carlitoplatanito-disgus}

Webサイト向けNostrコメントウィジェットの更新版である [Disgus v0.2.6](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.6) は、新たに貼り付けられた署名鍵をメモリ上に保持し、以前に永続保存されていた貼り付け済みの鍵を読み込み時に削除します。NIP-05バッジには、申告されたドメイン側でコメント投稿者の鍵が確認されることが新たに必要になりました。

### ClipRelay {#tajava2006-cliprelay}

Nostrクリップボード同期ツールの [ClipRelay Android v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/android/v0.3.2) では、再起動をまたいでもbunker（リモートサイナー）でのサインイン状態が維持されるようになり、Google Play開発者サービスなしでペアリング用QRコードを読み取れます。このAndroid版アップデートと [ClipRelayデスクトップ版 v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/desktop/v0.3.2) のいずれも、進行が止まったサインインを60秒後に終了します。

### nostr-login {#tsukemonogit-nostr-login}

npm上の [`@konemono/nostr-login` 1.18.0](https://registry.npmjs.org/@konemono%2fnostr-login/1.18.0)（[`v1.18.0` タグ](https://github.com/TsukemonoGit/nostr-login/releases/tag/v1.18.0)）は、bunkerでの承認時にユーザーが要求元アプリを識別できるよう、[NIP-46](/ja/topics/nip-46/) の接続メタデータにサイトのオリジンとアイコンを含めて送信します。アプリ名（組み込み側が設定しない場合は既定でホスト名）も送信し、これはNostr Connect URLに適用されます。

### Kilowallet {#kilombino-kilowallet}

安定版の [v1.8.6](https://github.com/Kilombino/kilowallet/releases/tag/v1.8.6) リリースはGitHub上にAndroid APKを掲載しており、Nostrリレー経由で調整されるKilojoinラウンドに安全策を追加しています。署名は確認済みのトランザクションと署名ウィンドウに限定されるようになり、クラッシュ復旧時にも予約が尊重されるよう、v6メンバーの署名記録は即座に永続化されます。公開されたノートによると、既存のKilojoinプロトコルに変更はありません。

### tendrl {#limina1-tendrl-engine}

[Tendrl Engine v0.28.0](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.0) では、コンポーザーがkindごとの `d` と `published_at` の既定値を生成し、明示的に編集されるまでロックします。新しいNIP-54 Wiki識別子でwikilinkを解決できるようになり、公開済みアドレスの名称を変更しても古いイベントはそのまま残ります。[リリース v0.28.1](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.1) では、パブリケーションフィードが既定でプロフィールを持つ投稿者に絞り込まれます。現在のユーザーとアシスタント、さらに設定済みの投稿者は常に表示されます。ユーザーはこの設定を変更でき、自身のローカルタイムラインはフィルター対象外のままです。いずれのリリースにも、公開のAndroidビルドとサーバービルドが含まれています。

### Hashtree {#mmalmi-hashtree}

[Hashtree v0.5.39](https://github.com/mmalmi/hashtree/releases/tag/v0.5.39) はクロスプラットフォーム向けバイナリを公開し、旧バージョンのHapsとの互換性を更新しつつ、既定の監査しきい値を維持しています。フォールバックでは、未監査の導入済みバージョンと対象バージョンがピン留めされた公開元およびバージョンと一致することを条件とし、依存関係や警告、ミュート、データ欠損がある場合は処理を停止します。より新しいクライアントが適用可否を判定します。パッケージ同梱の `git-remote-htree` は、複数refのプッシュ時に [既存ブランチを保持し](https://github.com/mmalmi/hashtree/commit/d6552228d16159ce3454ad253c1c89a14f75947e)、ブランチへの同時変更があった場合は再試行します。[ライブNostrミラーリング](https://github.com/mmalmi/hashtree/commit/ff9aee5ef84c98799006c402535d8f0a84ac3c12) は、プロフィールトランザクションのロック競合中でもイベントをキューに保持したまま稼働を継続し、設定された起動時の履歴処理に進む前に初期スナップショットの成功を待ちます。

### ApiForge {#zer-0ne-apiforge}

デスクトップAPIクライアントのApiForgeは、初の安定版リリース [v0.1.0](https://github.com/Zer-0ne/apiforge/releases/tag/v0.1.0) を十二月28日に公開しました。GitHubにはこのリリース向けのx86_64 Linux用tarballとx86_64 Windows用ZIPが掲載されています。[v0.1.0のREADME](https://github.com/Zer-0ne/apiforge/blob/v0.1.0/README.md) によると、同クライアントは公開Nostrリレー上で署名済みの [NIP-78](/ja/topics/nip-78/) kind-30078イベントとしてワークスペースを共有できます。受信者向けの暗号化を施さない共有は公開の平文になります。

### Postr {#app-postr}

Android向けNostrコンポーザーの [Postr](https://gitworkshop.dev/npub1qwkd5wzftcxquuhtkcg0xn9ed7evksluuppf7qdmdh34ywe9uncs5uqfvl/postr) は、署名済みリリース [1.4.0](https://nostr.at/nevent1qqsw00f4uruc68cyf53sc7z8vggke686pykzqta8am7naeaqk9h9frsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkf0dcty) を十二月29日に公開しており、コミット949d5de0d3863ec624202a224b847f47f0031584を参照しています。このリリースでは、Amberが承認を求めている間にリレーへの接続を開きます。リレー側には接続アドレスが見えますが、クライアントは事前にノートデータを送信しません。Postrは、最初のリレーから返された署名済み投稿の完全一致を検証してから成功を通知します。他のリレーへの配信はバックグラウンドで継続され、「Last post」にリレーごとの結果が一覧表示されます。実際の投稿はテストされていません。

### Allod {#allodme-allod}

[NIP-47](/ja/topics/nip-47/) の手数料上限提案は、八月26日号で取り上げました。[PR #2444](https://github.com/nostr-protocol/nips/pull/2444) のNIP草案は依然としてオープンのままですが、Allodは [nightly-20261230-1039](https://github.com/allodme/allod/releases/tag/nightly) でウォレット側の対応を提供しました。同ビルドは十二月30日に [masterマージ 4450381](https://github.com/allodme/allod/commit/44503816c339f6f375b4b8b87b5cfc53cf573aad) から公開されたプレリリース版で、フォージ上では未テストと表示されています。このビルドでは、ウォレットが任意の `max_fee` をNostr Wallet Connectの `pay_invoice` で尊重し、経路探索で要求上限内の経路が見つからないときに `FEE_LIMIT_EXCEEDED` を報告します。安定版の [v0.8.5](https://github.com/allodme/allod/releases/tag/v0.8.5) は `fe45893` を指しており、この変更は含まれていません。

### Mado {#oluengo-mado}

[Mado](https://github.com/oluengo/mado/blob/v0.14.0/README.md)は、著者の[Nostr記事](/ja/topics/nip-23/)とノートからセルフホスト可能な静的ウェブサイトを生成します。十二月28日にタグ付けされた[v0.13.0](https://github.com/oluengo/mado/releases/tag/v0.13.0)リリースは、リレーごとに独立してページングを行い、著者のLightningサーバーが署名した[NIP-57](/ja/topics/nip-57/)レシートを集計します。[v0.14.0](https://github.com/oluengo/mado/releases/tag/v0.14.0)リリースでは、プロフィールメンションがそれぞれのNostrプロフィールにリンクされた名前として描画されます。GitHubにはビルド済みの静的サイトZIPが掲載されており、ダウンロードしたバイト列はその公開ダイジェストと一致します。

## 開発中

### Sovereign Podcaster {#sovereign-podcaster}

[sovereign-podcaster](https://gitworkshop.dev/npub1v25jqj332n630klwtqeqxgyrjl4alw4phmluhu2x6lcxzwy9m03suqexw3/nostr.sprovoost.nl/sovereign-podcaster)は、稼働中のRSSおよび[Blossom](/ja/topics/blossom/)リダイレクトを維持したまま、二つの番組をCastopodからNostrへ移行したという運営者の報告を記録しています。[NIP-F4](/ja/topics/nip-f4/)を用いた下書きエピソードイベントはまだパブリックリレー上になく、本番環境でのエージェントによる公開もテストされていません。

### YourSpace {#yourspace}

[YourSpace](https://yourspace.live)は、Nostrを基盤とするウィジェットホームページ向けに[スマートフォン用とデスクトップ用のレイアウト](https://gitlab.com/soapbox-pub/yourspace/-/commit/26abf4fee4cc42c45df1ab49bde3c7b6471257f8)を分離しています。公開時には名前付きの[NIP-5A](/ja/topics/nip-5a/) nsiteとビューアーをユーザーの鍵の配下に書き出し、対応ゲートウェイが独立して配信できるようにします。mainブランチの別コミットでは[訪問者向けウィジェット](https://github.com/soapbox-pub/yourspace/commit/519ebb328a8f1b316c0f1e6086a95191679d9a28)としてログイン不要の[NIP-5D](/ja/topics/nip-5d/)ミニアプリや[NIP-88](/ja/topics/nip-88/)投票を追加し、オーナーの[NIP-99](/ja/topics/nip-99/)リスティングも併せて導入しています。確認したソースコードからは、現在稼働しているウィジェットのリビジョンは特定できません。

### nostr-vpn {#mmalmi-nostr-vpn}

[devへマージされた](https://github.com/mmalmi/nostr-vpn/commit/5898a3cfc16ddf1799711ba3f2d13df1a6748e6d)ソースでは、v2ロスターを拡張してDNS設定とカスタムIPに対応させつつ、FIPS経由でルーティングされるトラフィック向けにサブネットルートとクロスプラットフォームのアクセス制御を追加しています。署名済みのNostr VPN [4.2.0](https://njump.me/nevent1qqsqqzd3l6cky9ag9h0kadxfkj8emq82myee68hdyuennuwjr7ep0scprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk2n8fsn)は、ピア探索とシグナリングにNostrを用いるメッシュ用のAndroid ARM64バイナリを提供しています。

### Edufeed {#edufeed-app}

マージされた[edufeed-app](https://njump.me/nevent1qqsgr4pkwwjwzv849v9pnt4j6g6g99930wfqsrz7gdssnpclv9tfkjqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcg8fmf6)のソースでは、kind 16の[NIP-18](/ja/topics/nip-18/)リポストにリレーヒントを追加し、コピーした絵文字パックURLをトリムするほか、カレンダーイベントにコミュニティごとに一つのhタグを使用します。あわせて、registry-of-kindsタグビルダーのテストも備えています。

### Bigbrotr {#bigbrotr-bigbrotr}

未リリースの`dev`において、Bigbrotrは認証付きの読み取り専用アーカイブWebSocket、[HTTPおよびCLIの監査クエリ](https://github.com/BigBrotr/bigbrotr/pull/2781)、再起動不要のキュー投入を追加しており、[sightingsチェック](https://github.com/BigBrotr/bigbrotr/pull/3040)はイベント本体より先に実行されます。ディスカバリーでは[上限付きバッチ](https://github.com/BigBrotr/bigbrotr/pull/3042)とディスカバリー漏れステータスを用い、CLIとHTTPのステータスはディスカバリー失敗とは別に[アーカイブ失敗統計と保留中の再試行を報告します](https://github.com/BigBrotr/bigbrotr/pull/3018)。センサス読み取りでは[メモリ使用量に上限を設け](https://github.com/BigBrotr/bigbrotr/pull/3044)、ビュー、ポリシー、または制限値の編集時には[再収集をスキップします](https://github.com/BigBrotr/bigbrotr/pull/3039)。[ストレージレイアウトの更新](https://github.com/BigBrotr/bigbrotr/pull/3006)では新規の`dev`レコードが必要となり、NIP-77非対応の日時を記録するとともに監査途中のセッション終了を分離します。さらに同ブランチは[センサス再試行の重複を排除し](https://github.com/BigBrotr/bigbrotr/pull/3009)、NIP-77同期向けに[より低コストな既知イベントID照会](https://github.com/BigBrotr/bigbrotr/pull/3049)を提供するほか、新規リレーへのプローブでイベントIDが得られずプロバナンスが有効な場合には[毎時のコレクター再プローブ](https://github.com/BigBrotr/bigbrotr/pull/3032)を実行し、それ以外は毎週の再試行を維持します。

### nostream {#cameri-nostream}

`rewrite/main`の開発では、設定済みピアに対して[NIP-77](/ja/topics/nip-77/)のnegentropyを[NIP-42](/ja/topics/nip-42/)認証後に提供し、読み取り専用の販売者台帳インスペクターを追加しています。後続の削除イベントの対象となった削除リクエストも引き続き保持し、同一著者の投稿と有効な[抹消リクエスト](https://github.com/cameri/nostream/pull/1717)を調整することで、抹消後の拒否状態が維持されるようにしています。置き換え用の[DVMワーカー](https://github.com/cameri/nostream/pull/1699)は、上限付きのディスパッチおよびリカバリーキューを備え、クリーンアップと子プロセスの終了を待機します。これとは別に、`main`のソースでは、新規挿入を伴わない置換可能イベントの書き込みに応答を返す前に[保存済みスロットを確認](https://github.com/cameri/nostream/pull/1607)します。

### Matrix Nostr Appservice {#haven-organization-matrix-appservice-nostr}

devへマージされたMatrix Nostr Appserviceの変更では、ノートと返信に画像付きの[NIP-30](/ja/topics/nip-30/)絵文字タグを付与します。また、デフォルトでは無効で既存プロフィールには管理者操作で適用されるMatrixプロフィール連携スイッチにより、ゴーストの検証済みNostr名またはnpubも公開できます（[294792a](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/294792a7362df93e5ee76e54b53141ae20e620f1)、[4251806](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/4251806439fb11aa636ab4d89e4b392b20d1b024)、[72b0785](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/72b078500385d46ad753bce5450557b0c64a35ea)）。

### Nostru {#i2dor-nostru}

NostruのGitHub上にあるChrome用ZIP版[v0.1.16](https://github.com/i2dor/nostru/releases/tag/v0.1.16)（Web Storeでの提供状況は未確認）では、DM引用、投稿共有、関連リレー全体からの旧プロフィールやフォロー情報の復元、およびオプションのウォッチオンリーSilent Paymentsが追加されています。[v0.1.15](https://github.com/i2dor/nostru/releases/tag/v0.1.15)は[NIP-46](/ja/topics/nip-46/)による[スマートフォン署名](https://github.com/i2dor/nostru/commit/339e0ccccb8356996cbc6d14b00656b04091f694)をリレー認証と明示的なDM処理へ拡張しました（拡張機能側に鍵を置かず、ロックまで平文をメモリ内のみで保持）。それ以前のリリースでは、NIP-84の[ハイライト](https://github.com/i2dor/nostru/releases/tag/v0.1.14)（自動ハイライトはオフ）と、情報露出のリスクを伴うオプトイン式のNIP-22[ページコメント](https://github.com/i2dor/nostru/releases/tag/v0.1.10)が追加されています。[v0.1.8](https://github.com/i2dor/nostru/releases/tag/v0.1.8)では送信時のアップロード前に写真のメタデータを除去し（除去できないファイルは拒否）、複数サーバーへのBlossomレプリケーションも可能にしました。[v0.1.7](https://github.com/i2dor/nostru/releases/tag/v0.1.7)はアカウントごとのリレー設定（Zapレシート用リストは別管理）を設け、インポートしたアカウントを公開済みリレーリストから初期化できるようにしています。さらに以前のコミットでは、ローカルアカウント移行と署名付きのnostru.net名解放クレームが追加されました。

### nostr-double-ratchet {#irislib-nostr-double-ratchet}

[devへマージされた](https://github.com/irislib/nostr-double-ratchet/commit/a195090d5e73c12bb5e737ff0ea243787ca7a825)同期変更により、同一ユーザーの他デバイスから送信されたメッセージをデバイス側で復元し、受信した書き込みから送信元デバイスのサブスクリプションを確立できるようになります。あわせて、同期済み履歴と新しいアクティビティも分離されます。

### Nostr Emanator {#jooray-nostr-emanator}

devへマージされたバックエンドコードにおいて、nostr-emanatorは投稿APIおよびMCPサーバーからアカウントの[Blossom](/ja/topics/blossom/)サーバーへの画像・動画アップロード機能を追加し、複数アカウントの独立した再ペアリングにも対応しています（[`14c1597`](https://github.com/jooray/nostr-emanator/commit/14c1597401bdf6a72fdc2434983f64ef5158659d)、[`9eb77b3`](https://github.com/jooray/nostr-emanator/commit/9eb77b31d5c9605abc97fc4a45ff1bd8abadc7fe)）。ペアリングセッションも、目的に加えてユーザーおよびアカウントへ紐づけられます（[`89206c5`](https://github.com/jooray/nostr-emanator/commit/89206c53202cd321efd4b69e0d69caa44e2ba565)）。

### web {#kernlize-web}

mainにマージされたkernlize/webの[#197](https://github.com/kernlize/web/pull/197)は、Nostrへの書き込み時にデフォルトで確認を求め、通常の書き込みにはウィンドウを閉じるかアカウントを切り替えると消去される時間制限付きの許可を与えます。削除とアドレス置換には個別の承認が必要です。

### Elixir Echo {#leag1234-elixirecho}

Elixir Echoは、オーナーとモデレーターの役割を備えた情報チャンネルを[デフォルトブランチ](https://github.com/leag1234/elixirecho/commit/503753cd5fe0593ab94d779ebdba4754349c61d0)（[コミット 5e4b9b2](https://github.com/leag1234/elixirecho/commit/5e4b9b23e09d1c4dadb5be08d74ebc1715aa6f7a)）にマージし、招待リンクのほか公開ディレクトリと検索の更新を追加しました。このブランチでは、リンクされた個人デバイス同士がElixir EchoのプライベートなNostrリレーチャンネル経由でチャットおよびチャンネルのピン留めとアーカイブ状態を同期し、再起動後も[チャンネルのアーカイブ状態が永続化](https://github.com/leag1234/elixirecho/commit/8d0c9918bd8dd511edd922246c6766f4228d0216)されます。さらにmainブランチの後続コミット（[コミット 0a62472](https://github.com/leag1234/elixirecho/commit/0a624722f0292474907ff69de0c286e95f20fd44)、[コミット 51435f8](https://github.com/leag1234/elixirecho/commit/51435f8936a6c26031b858bf7fe4fc9c586693f4)、[コミット 44b7dd4](https://github.com/leag1234/elixirecho/commit/44b7dd4dab6877631b9892983686bb8ae1a80c88)）では、信頼性に関する更新が追加されています。新しくリンクされたデバイスは会話のプッシュ通知先を受け取るため、そのメッセージで受信側を起こせるようになり、EchoはAndroidの復帰時に古いリレーソケットを検査して張り替えます。会話ごとのストレージは以前の読み取り可能なコピーを保持しつつ、それ以降のメッセージをリレーから補完できますが、デプロイとリリースは未確認のままです。

### Nostra Desktop {#lontivero-nostra}

未リリースの`master`は、ブックマーク、リレー再接続、[NIP-17](/ja/topics/nip-17/)のDM（[NIP-42](/ja/topics/nip-42/)認証対応）、および[フォロー中の記事](https://github.com/lontivero/Nostra/pull/81)（[NIP-23](/ja/topics/nip-23/)）を追加しています。リレーに依存する[アウトボックス経由のインタラクション数](https://github.com/lontivero/Nostra/pull/95)を追跡するほか、対象イベントを取得していなくても[有効な埋め込みイベント付きリポスト](https://github.com/lontivero/Nostra/pull/93)を描画します。この未リリースブランチではさらに、[リアルタイムのリレートラフィックパネル](https://github.com/lontivero/Nostra/pull/96)、クライアント間の共通フォーマットを持たない編集可能な[ローカルCELスパムルール](https://github.com/lontivero/Nostra/pull/97)、そしてフィード、スレッド、投稿者、サイドバーページ向けの[ドラッグで並べ替え可能な並列カラム](https://github.com/lontivero/Nostra/pull/99)も加わりました。DMとリレー認証を除き、新規の公開イベントにはデフォルトで[NIP-89クライアントタグ](https://github.com/lontivero/Nostra/pull/100)が付与され、アカウントごとにオプトアウトできます。

### White Noise Android {#marmot-protocol-whitenoise-android}

White Noise Androidの[ビルド33のマージ](https://github.com/marmot-protocol/whitenoise-android/pull/6513)は、選択した`develop`のコードを`master`上の開発として取り込んでおり、`develop`にはまだ統合されていません（公開リリースは未確認）。この変更では、[Blossom](/ja/topics/blossom/)バックアップとリカバリーワードによる復元を廃止し（アップロード機能は維持）、メンバーの一括削除と進行中の投票の修正を加えています。未リリースの`develop`への[マージ](https://github.com/marmot-protocol/whitenoise-android/pull/6466)により、Orbot/Tor/SOCKS5ルーティング（Firebaseプッシュにより迂回され得る）、ローカルでの宛先入力、リレー修復プレビュー、モバイルデータ条件付きの[受信時メディアダウンロード](https://github.com/marmot-protocol/whitenoise-android/pull/6584)、[活発なグループの追いつき処理](https://github.com/marmot-protocol/whitenoise-android/pull/6568)の再試行、そして新しくリンクされたスマートフォン向けの[バックグラウンド保守](https://github.com/marmot-protocol/whitenoise-android/pull/6566)が追加されました。HTMLはスクリプト、ネットワーク、ファイル、外部での閲覧や転送を排した[サニタイズ済みのアプリ内テキスト](https://github.com/marmot-protocol/whitenoise-android/pull/6547)として開かれます。[Marmotエージェントのセットアップ](https://github.com/marmot-protocol/whitenoise-android/pull/6550)には、常時稼働のLinuxまたはAppleシリコン搭載ホストが必要です。オープン中の[PR #6603](https://github.com/marmot-protocol/whitenoise-android/pull/6603)は、アカウントやサイナーのセットアップ前にオプションのディレクトリリレーを表示・制限する提案で、レコードを取りこぼすリスクがあります。また、オープン中の[PR #6592](https://github.com/marmot-protocol/whitenoise-android/pull/6592)は、共有チャット内エージェントの自己申告による権限、鍵全体の比較、および同期されず権限も変更しないローカルの「自分のエージェント」マークを備えたAIエージェント設定の追加を提案しています。

### White Noise macOS {#marmot-protocol-whitenoise-mac}

未リリースの`develop`（インストール済みバージョンは未確認）では、White Noise macOSはプライベート会話の[読み上げ](https://github.com/marmot-protocol/whitenoise-mac/pull/1579)アクセシビリティ機能、ロックダウンモード時の受信メディア自動処理の抑制、Touch IDまたはMacパスワードによるアプリロック、プロフィール横断での消えるメッセージのクリーンアップ、およびローカルの[Marmot](/ja/topics/marmot/)チャット置換状態の更新をマージしました（[#1431](https://github.com/marmot-protocol/whitenoise-mac/pull/1431)、[#1428](https://github.com/marmot-protocol/whitenoise-mac/pull/1428)、[#1469](https://github.com/marmot-protocol/whitenoise-mac/pull/1469)、[#1464](https://github.com/marmot-protocol/whitenoise-mac/pull/1464)、[#1525](https://github.com/marmot-protocol/whitenoise-mac/pull/1525)）。オープン中の提案として、新規チャット、新規グループ、メンバー追加でのベアドメインおよび`name@domain`のNIP-05ルックアップを入力中や貼り付け時ではなく明示的なリクエスト時にのみ実行する変更（[#1576](https://github.com/marmot-protocol/whitenoise-mac/pull/1576)）と、時限ミュート後も維持されるチャットごとの「すべてのメッセージ」または「直接メンションのみ」モードの追加（[#1575](https://github.com/marmot-protocol/whitenoise-mac/pull/1575)）があります。

### Agoraグループクライアント {#maxgfr-agora}

Agoraグループクライアントのプロトタイプ（Agora Spotとは別）は、Nostrリレー復旧後にグループ、推薦（バウチ）、参加承認を公開するオフラインキューと、二台目のデバイス向けに選択したストレージへ保存するオプトイン式の暗号化グループバックアップをデフォルトブランチにマージしました（PR [#47](https://github.com/maxgfr/agora/pull/47)、[#48](https://github.com/maxgfr/agora/pull/48)）。

### NostrPC {#mnpezz-nostrpc}

NostrPCは[devにマージされた](https://github.com/Mnpezz/NostrPC/commit/13a3e38b455c6e0236a98edd8c4c13e43e69b8a0)変更により、保存済みバンカーへの再接続に対応した[NIP-46](/ja/topics/nip-46/)およびQRリモートサインインと、暗号化ストレージとは分離された公開PC URLを持つ明示的な公開ドライブ・フォルダモードを追加しました（[`359cc05`](https://github.com/Mnpezz/NostrPC/commit/359cc05f116aa1bb3249ff92820cdf4ad709a8a3)、[`404ded2`](https://github.com/Mnpezz/NostrPC/commit/404ded20d024dbde325d582ea3df62aae199c305)）。

### nostr-push-server {#nogringo-nostr-push-server}

[devにマージされた](https://github.com/nogringo/nostr-push-server/commit/76e79e054b3e6810f3db8368c47c1548691339cb)変更により、購読アプリがデバイス鍵を提供する場合にプッシュ通知が暗号化される一方、既存の鍵なし購読は従来の動作を維持します。

### Bitchat {#permissionlesstech-bitchat}

未リリースの`main`における[セキュリティ強化](https://github.com/permissionlesstech/bitchat/pull/3097)は、ステルスモードでの自動位置情報プレゼンスを非表示にし、位置関連の操作を完全な署名用アイデンティティに紐付ける。あわせて、ギフトラップの公開用と受信箱用のTor回線を分離し、DMでは同梱Torリレーを既定とする。ステルスモード中はTor経由の[ジオハッシュ購読](https://github.com/permissionlesstech/bitchat/pull/3122)が停止される（明示的なチャンネルは維持される）。[ブロック操作](https://github.com/permissionlesstech/bitchat/pull/2756)は送信待ちのDMを消去して既読通知を抑制する（送信中のメッセージは再試行されない）。[ブリッジの停止](https://github.com/permissionlesstech/bitchat/pull/3107)時にはパブリックメッシュからNostrへのキューが破棄される。また、[グループの自動メディア取得とNostr起動](https://github.com/permissionlesstech/bitchat/pull/2979)には招待送信者の認証が必要となり（レガシーグループは手動）、iPadでは[ネイティブのスプリットビューとキーボードショートカット](https://github.com/permissionlesstech/bitchat/pull/3129)が加わる。

### Grimoire {#purrgrammer-grimoire}

Grimoireの`main`では、Scruple P2Pの注文イベントと受領イベントそれぞれに個別のカードが追加され、レビューカードと読みやすい形式のkind 10022ドラフトチップ設定カードも加わる（[#548](https://github.com/purrgrammer/grimoire/pull/548)、[#549](https://github.com/purrgrammer/grimoire/pull/549)、[#550](https://github.com/purrgrammer/grimoire/pull/550)）。

### Scruple Talk {#scruple-money-scruple-talk}

`main`にマージされた変更により、Scruple Talkはフォーラム投稿の保護付きチップに対するフォーラムサーバー対応を追加し、フォーラムのコードベースでメインネットのeCashによる参加許可を有効化する（[#18](https://github.com/scruple-money/scruple-talk/pull/18)、[#19](https://github.com/scruple-money/scruple-talk/pull/19)）。いずれの変更も`main`にマージ済みのソースコードを対象としており、実稼働環境へのデプロイは確認されていない。

### @twigアプリ {#tami1a84-message}

@twig MessageのPR [#28](https://github.com/tami1A84/message/pull/28)は、未知の連絡相手に対するNIP-05検証の自動取得とカスタム絵文字画像の読み込みを、連絡先に追加するか返信するまで遅延させ、ユーザー自身のアイデンティティと既存の連絡先については引き続き有効に保つ。`main`では、四つの@twigリポジトリが非表示の[NIP-07](/ja/topics/nip-07/)または[NIP-46](/ja/topics/nip-46/)初回サインインオプションと、リレーに保存されるkind-10000ブロックリストを追加する。このブロックリストは[Message](https://github.com/tami1A84/message/pull/18)が公開と読み込みを担い、[Calendar](https://github.com/tami1A84/calendar/pull/16)と[Invitation](https://github.com/tami1A84/invitation/pull/16)がリクエストのフィルタリングに、[Emoji](https://github.com/tami1A84/emoji/pull/12)がディスカバリのフィルタリングに用いる。[Twig Post](https://github.com/tami1A84/post/pull/96)は`main`において、起動時の14日分取得をリレーごとの増分フォローフィード再開へと置き換え、前回のカーソルと重複させつつ保存済みイベントの終端（EOSE）後にのみカーソルを進める。

### @twig Invitation {#tami1a84-invitation}

@twig Invitationでは、主催者が[NIP-88](/ja/topics/nip-88/)投票を添付できるソース変更がマージされた（[#7](https://github.com/tami1A84/invitation/pull/7)）。この投票機能の変更はソースコード上のテストのみで検証されている。一方、これとは無関係なmainへのマージ（デプロイ済みビルドは未確認）では、PR [#23](https://github.com/tami1A84/invitation/pull/23)が[Calendar #25](https://github.com/tami1A84/calendar/pull/25)と同じ保存済みイベントの終端に基づくカーソル前進と二日間の重複方式を採用し、招待、出欠回答（RSVP）、削除のそれぞれに独立したリレー・クエリ別カーソルを適用している。

### @twig Photo {#tami1a84-photo}

未リリースの`main`では、Photoの新たなリンク閲覧可能な共有アルバム項目がInvitation互換の公開Nostrイベントを使用するようになり（追加はメンバー限定）、既存の暗号化アルバムは引き続き非公開のまま維持される（[#15](https://github.com/tami1A84/photo/pull/15)）。[Invitation #17](https://github.com/tami1A84/invitation/pull/17)は、主催者と対象となる回答者向けにこれらのアルバムをPhoto内で表示する。一覧にあるホストが利用できない場合、アップロードにはデフォルトの[Blossom](/ja/topics/blossom/)ホストが使われる（[#21](https://github.com/tami1A84/photo/pull/21)、[#23](https://github.com/tami1A84/photo/pull/23)、[#26](https://github.com/tami1A84/photo/pull/26)、[#28](https://github.com/tami1A84/photo/pull/28)）。アルバムおよびライブラリの読み込み処理は、増分読み取りのためリレーごとの保存済みイベント終端カーソルを追跡し、削除も反映する（[#30](https://github.com/tami1A84/photo/pull/30)）。

### @twig Post {#tami1a84-post}

mainブランチの@twig Postは、kind 30023記事の作成、プレビュー、公開、編集（他タグは保持）に加え、送信前に埋め込み撮影メタデータを除去する動画アップロードを追加している（[#93](https://github.com/tami1A84/post/pull/93)、[#94](https://github.com/tami1A84/post/pull/94)、[#95](https://github.com/tami1A84/post/pull/95)、[#75](https://github.com/tami1A84/post/pull/75)、[#81](https://github.com/tami1A84/post/pull/81)）。別のmainマージは、個別の読み取りフィルタをリレーごとに単一のWebSocketへ集約し（#96のリレー別読み取りカーソルとは別の変更）、リクエストをキューに入れ、リレーによる購読拒否時にバックオフする（[#97](https://github.com/tami1A84/post/pull/97)）。メンテナーによる200フォロー・15リレー環境での検証（単体テストとシミュレートされたリレーのみ）では、このプーリングにより接続開始数が再接続時は32から15へ、新規接続時は34から15へ削減された。加えて、別のmainマージにより提示されたZapインボイスの金額が検証され、支払い状況が不確かな場合の即時再試行が回避される（[#98](https://github.com/tami1A84/post/pull/98)）。

### @twig Relay {#tami1a84-relay}

@twig Relayでは、署名済みの公開イベントをJSONL形式でローカルにバックアップし、リレーリストを変更する前に新しいリレーへ選択的に再公開できるソース更新がマージされた。あわせて、統合アーカイブ閲覧に削除リクエスト対応を拡張し、補助のbunkerまたはブラウザ拡張機能によるサインインを追加している（[#22](https://github.com/tami1A84/relay/pull/22)、[#26](https://github.com/tami1A84/relay/pull/26)、[#30](https://github.com/tami1A84/relay/pull/30)）。

### Nostr Spring Boot Starter {#theborakompanioni-nostr-spring-boot-starter}

タグ未付与の`devel`ブランチでの作業により、PostgreSQLのプロセス間ライブ配信を備えた構成可能なSQLite／PostgreSQLイベントストレージに加え、サンプルリレーおよび許可リスト向けの[NIP-62](/ja/topics/nip-62/)消失要求（request-to-vanish）処理が追加され（[#275](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/275)）、有効時には[処理済みイベントの購読者への転送がスキップされる](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/ecea25ceb00cd4958a219e778ed79fc2d94a85e0)。さらに、実験的な[リレープラグインAPI](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/284)（判定、公開、カスタムコマンド、読み取り）、サンプルリレーの[レート制限](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/286)、プラグインから識別可能なオプトインの[運用者専用ループバックコネクタ](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/5983414d5483213e71cb924a6ffe12a2090529e3)も含まれる。データベースをバックエンドとする場合、オプトインの公開鍵許可・BANプラグインはメモリ上の再読み込みなしで[プロセスをまたいで変更を反映する](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/f8855b4499ad6579fb9aa27f53ebef6c95046f92)が、テーブル移行時には既存の許可リスト項目を再追加する必要がある。リレーはSpringのコンテキストパス配下で[NIP-11メタデータを提供し](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/82126c00b2c5b175e5e2e15b2bd3a9ecb87aba76)、リレーAUTHは後続のアプリケーションリスナーが失敗した場合でも[単一の成功したNIP-42応答を維持する](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/fcfe7b76254df949e19d172c199a5b3323dad03a)。

### Safebox Acorn {#trbouma-safebox-acorn}

[devにマージされた](https://github.com/trbouma/safebox-acorn/commit/5fe862eda9358ad10f40e9c416ed241407a2fccd)変更（[`64ae210`](https://github.com/trbouma/safebox-acorn/commit/64ae2103056b9d8fd27f1924c6a0786644c0a004)）により、Safebox Acornはインデックスを更新する前にスタンドアロンアプリケーションレコードを検証し、以前のスナップショットからの移行も可能にする。保存が中断されても、直前の正常なバージョンは保持される。デフォルトのmainブランチでは、[未リリースのコミット](https://github.com/trbouma/safebox-acorn/commit/daf0c06b87110f2b41886683835450e674f21315)がsat残高と顧客のおつりを維持したまま、支払い後に対象のClearレコードを統合する。この処理では暗号化されたリレー保存のチェックポイントを書き込み、元のレコードを廃止する前に置換後のレコードを検証する。

### BitBlik {#bit-blik-bitblik}

[devにマージされた](https://github.com/bit-blik/bitblik/commit/60ee49e2f35f262db8cf11407dffbf906f6cef26)変更では、紛争チャットとデポジットチャットが[NIP-17](/ja/topics/nip-17/)のタイムスタンプのずれに備えてより過去まで遡って参照し、手動更新時にリレーへ問い合わせるようになった。devブランチはメイカーへの返金まで紛争中のオファーにアクセスできる状態を維持し、Nostrビルド公開ツールも追加している（[`08bc8b9`](https://github.com/bit-blik/bitblik/commit/08bc8b938eb6bf0652a4e59742a564bd8ce9f518)、[`bfe13bf`](https://github.com/bit-blik/bitblik/commit/bfe13bf54ca98f5d04a3a4b484c6dbdd812c7640)、[`16ed2a7`](https://github.com/bit-blik/bitblik/commit/16ed2a79f421c5043540d2f77c9b9efe1bb86add)）。これとは別に、BitBlikはLinux x86_64向けの署名済みコーディネーターおよびダッシュボードのリリースを四つ公開した。[0.14.1](https://njump.me/nevent1qqsyxpl267nml29ltdwg3c7ht9uql2t3jc536e0zjyy4npthajhwd0spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq9v09hs)と[0.14.2](https://njump.me/nevent1qqs0gm56ruu5g4v79hxhdarg9ctdwgfmakad5tyugka36l34qhhqhwspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq640z94)は公表しているリレー一覧を変更せずにコーディネーターおよびNWCリレーの到達性フォールバックを追加し、[0.14.3](https://njump.me/nevent1qqswfl6plme4k6c0uy0nh4c4ecc6h84pw7cynse3xf6znmym28atn8spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq2xadnh)は遅延したBOLT12ペイアウトを照合して停滞したオファーを再開する。続く[0.14.4](https://njump.me/nevent1qqs0dthv0x5kdqsx8aaag28yp3ynvhg20ps4n4tv7y0e8xhy2ksdyhspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtquya97f)は対応ウォレットに対し、BOLT11手数料上限をオープンなNIP-47手数料上限拡張経由で適用するよう求める。手数料上限の適用にはウォレット側の対応が必要である。

### Buzz {#block-buzz}

BuzzはGitHub Releaseを作成せずに[relay-v0.5.0](https://github.com/block/buzz/tree/relay-v0.5.0)のタグを打ったが、[Compose/Helmのデフォルト設定](https://github.com/block/buzz/pull/10695)から公開済みのGHCRリレーイメージが確認できる（ホスト型ゲートウェイと本番環境へのロールアウトは未確認）。[リリース履歴](https://github.com/block/buzz/pull/10694)によると、Composeはテスト済みである一方Helmは未テストで、0.3.0からのアップグレードには先に0.4.0を経由する必要があり、過去に0.3.0未満だったストアではアップグレード前のクリーンアップが求められる。このタグはOpenSearch Serverlessを廃止し、[HTTP検索](https://github.com/block/buzz/pull/10682)でアクセスできないヒットを飛ばしてページングできるようにするほか、期限付きのIDプロバイダー再試行を備えて[削除プラン](https://github.com/block/buzz/pull/10577)をデプロイ全体へ拡張する。さらに、ソース提供のみのNIP-98対応[オペレーターCLI](https://github.com/block/buzz/pull/10684)や、最後のオーナーの移譲を伴うオーナーロールでの[エージェント削除](https://github.com/block/buzz/pull/10561)に加え、Webhookの[`p`タグとスレッドキー](https://github.com/block/buzz/pull/10467)およびコールドバインディング時に対象の一覧掲載チャンネル向けに行う[認証済みインデックス名参照](https://github.com/block/buzz/pull/10675)を追加する（古いリレーでは再試行が必要な場合がある）。NIP-98の[署名付き自己ロール照会](https://github.com/block/buzz/pull/10671)（NIP-SR）は、権限を付与したりスタッフを列挙したりすることなく呼び出し元のkind 39012スタッフロールを返す。コンパニオンアプリの[Buzz App v1.0.24-preview.5](https://github.com/block/buzz-app/releases/tag/v1.0.24-preview.5)はプレリリースである。これとは別に、`main`ではオプトインのWebhookで[解決済みチャンネルを固定](https://github.com/block/buzz/pull/10630)し、[グループDMのスレッド返信における未読を追跡](https://github.com/block/buzz/pull/10648)するほか、エージェントが中継した投稿でも[オーナーの既読位置を維持](https://github.com/block/buzz/pull/10655)し、メンバー通知より先に[グループディスカバリーを公開](https://github.com/block/buzz/pull/10649)する。一方、`fix/put-user-discovery-before-notice`での開発は`main`にまだ統合されていないが、[各通知を後続の参加より前に順序付け](https://github.com/block/buzz/pull/10659)ている。

### ContextVM SDK {#contextvm-sdk}

[ContextVM](/ja/topics/contextvm/) SDKのNostrトランスポートにマージされたソース更新では、受信リクエストが認可済みの送信者からのものであることを検証し、レスポンスが想定された受信者宛てであることを確認する（[#137](https://github.com/ContextVM/sdk/pull/137)、[#138](https://github.com/ContextVM/sdk/pull/138)）。

### Swarm {#hivetalk-swarm}

mainにマージされたサーバー側の変更（[#96](https://github.com/HiveTalk/swarm/pull/96)、[#103](https://github.com/HiveTalk/swarm/pull/103)）は、アップロード対応を告知し、各アップロードルート間で認可チェックを統一する。あわせて、現行のbase64urlと従来のエンコーディングの双方を受け入れる。

### Iris Chat {#irislib-iris-chat-rs}

[devにマージされた](https://github.com/irislib/iris-chat-rs/commit/9ad219a8ba58321b612bbe9cbfecdb3926179666)プロトコルエンジンのソースでは、自身のデバイスへの送信が到達不能な宛先向けのキュー蓄積を行わず単一のデバイスを対象とする。また、未承認の姉妹デバイスはその同期レスポンスを受信する必要がなくなった。

### White Noise iOS {#marmot-protocol-whitenoise-ios}

White Noise iOSはソース更新をマージし、設定画面にリレーの到達性および情報に関する警告と修復案を表示するようにした。これらの更新では保持の保証なしで関連リレーへKeyPackageの削除リクエストを送信し、キャッシュのクリーンアップ時に全員向けに削除されたメッセージも消去する（[#1640](https://github.com/marmot-protocol/whitenoise-ios/pull/1640)、[#1698](https://github.com/marmot-protocol/whitenoise-ios/pull/1698)、[#1692](https://github.com/marmot-protocol/whitenoise-ios/pull/1692)）。提案中の[#1800](https://github.com/marmot-protocol/whitenoise-ios/pull/1800)は、チャットで共有された公開Nostrノートや記事を解決してネイティブのプレビューカードをインラインリーダーで開くもので、リモート画像はユーザーの明示的な同意を待って表示される。

### MiniPod {#minipodnet-minipod}

クリップアプリのMiniPodでは、devにマージされたソースにより、[端末上でサインインしているすべてのNostrアカウントへの通知](https://github.com/MiniPodNet/MiniPod/commit/4f8dd9e049eaf9eedb91a86ab5250724bcd37a9e)とあわせて、Android、iOSおよびWebにわたるプライベートメッセージの更新が有効になる。さらに、自分限定のクリップと自身のプライベートクリップの削除も含まれる（[コミット47a9679](https://github.com/MiniPodNet/MiniPod/commit/47a9679c08c13e6f3dd27d396fe77edc96779c79)）。

### Mostro {#mostrop2p-mostro}

メイカーボンドを有効にしたMostro運営者は、[mainにマージされた変更](https://github.com/MostroP2P/mostro/pull/1198)により、メイカーがアイデンティティをローテーションしてもボンドの紐づけを維持できる。別途、[起動時チェックに関するオープン中のプルリクエスト](https://github.com/MostroP2P/mostro/pull/1217)では、非ループバックアドレスで管理用RPCを有効にする場合に設定済みトークンを必須とする内容となっている。ローカルのループバックアドレスおよび無効化されたRPCは引き続きサポートされる。

### nostr-tools {#nbd-wtf-nostr-tools}

パッケージ配信およびクライアントへの展開は未確認ながら、`master` へのマージでは[PR #619](https://github.com/nbd-wtf/nostr-tools/pull/619)により[NIP-29](/ja/topics/nip-29/)のグループメタデータ購読がリクエストを送信するようになり、[PR #620](https://github.com/nbd-wtf/nostr-tools/pull/620)ではリレー情報の照会時にアプリ指定の `fetch` が尊重される。別の変更によって[アドレス識別子内のコロンを保持](https://github.com/nbd-wtf/nostr-tools/pull/621)し、[マージされたフィルター内で互換性のある検索語を維持](https://github.com/nbd-wtf/nostr-tools/pull/623)できるようになったほか、[PR #625](https://github.com/nbd-wtf/nostr-tools/pull/625)は既存の[NIP-40](/ja/topics/nip-40/)、[NIP-47](/ja/topics/nip-47/)、[NIP-55](/ja/topics/nip-55/)、[NIP-77](/ja/topics/nip-77/)モジュールのエクスポートパスを宣言している。`master` への他のマージでは、リレー切り替え後も[保留中のNIP-46署名](https://github.com/nbd-wtf/nostr-tools/pull/627)を完了できるようにし、共有接続を切断せずに複数リレーにわたって[中断されたプール購読を閉じる](https://github.com/nbd-wtf/nostr-tools/pull/628)処理も加わった。オープン中の[PR #630](https://github.com/nbd-wtf/nostr-tools/pull/630)は、リレー購読の終了時に古い保存済みイベント完了タイマーをクリアすることで終了後の発火を防ぎ、署名が遅延した後でもNIP-42 AUTHの再試行を維持する。[二つの回帰テスト](https://github.com/nbd-wtf/nostr-tools/pull/630/files)が両方の分岐を検証しているものの、まったく応答しないサイナーに対しては、呼び出し側による明示的なキャンセルが引き続き必要になる場合がある。

### Nostr Mail Client {#nogringo-nostr-mail-client}

未リリースの `main`（本番環境への展開は未確認）では、Nostr Mail Clientが新規アカウント向けに、設定候補と[公開用のデフォルト設定を分離](https://github.com/nogringo/nostr-mail-client/commit/636cbaee18c81c49a3f7742cb57e5547d4989607)した。それぞれ、パブリックリレー、DMリレー、[Blossom](/ja/topics/blossom/)の各リストにつき三つのデフォルトサーバーが割り当てられる。既存アカウントでは、起動時の[リスト再送](https://github.com/nogringo/nostr-mail-client/commit/42728fe24e6e9800e5e8d6b9a271e4dc6d774457)により、アウトボックスリレーに欠落しているキャッシュ済みの署名付きDM・プライベートリレーリストおよびBlossomリストが再公開される。コミット[9f03316](https://github.com/nogringo/nostr-mail-client/commit/9f03316e2b24bb941137a55f418efff3471dec66)および[f0c7158](https://github.com/nogringo/nostr-mail-client/commit/f0c71583a0160663ddb793c8f97f95287fee0bd8)は、リンク切れのプロフィール画像について他のBlossomサーバーへフォールバックする。

### Keep {#privkeyio-keep-android}

Android向けソースでは、切断時に署名ポリシーをクリアし、[承認取り消し後の権限・信頼状態の復元阻止](https://github.com/privkeyio/keep-android/pull/715)を `main` で行うとともに、読み取り可能な[移行後のコピー](https://github.com/privkeyio/keep-android/pull/712)が一致するまで古いシェアを保持する。マージ済みの `main` では、[NIP-46バンカーURLごとに一つのアプリをペアリング](https://github.com/privkeyio/keep-android/pull/720)する仕組み（影響を受けるアプリは個別にペアリングする）と、アクティブアカウントへの[権限・信頼の紐づけ](https://github.com/privkeyio/keep-android/pull/716)が追加され、所有権の欠落や不一致を拒否するようになった。バックグラウンドの[アプリ・種別通知](https://github.com/privkeyio/keep-android/pull/721)では内容を省く一方でペイロードはそのまま保持し、[単一リクエストの承認](https://github.com/privkeyio/keep-android/pull/723)ではkind・内容および宛先を復元する。

### MyEditor {#rinbal-my-editor}

[MyEditor](https://github.com/rinbal/my_editor/pull/78)の `dev` 上での開発（`main` には未統合）では、クライアントがローカルのテキストを非公開または一般公開済みとして表示する一方、Markdownと暗号化下書きが公開識別情報を保持することで、リレー上での一致がない新しい端末でも置き換え警告が機能する（[#74](https://github.com/rinbal/my_editor/pull/74)）。

### rust-nostr {#rust-nostr-nostr}

未リリースのrust-nostr `master` ソースでは、リコンシリエーションが停滞している間も[新規リレーとリクエストのブロックを解除](https://github.com/nostrdevkit/nostr/pull/1555)し、セットアップ時のパニック後に[リレーをシャットダウン済みとしてマーク](https://github.com/nostrdevkit/nostr/pull/1552)するほか、デコード処理を変えずに[NIP-19](/ja/topics/nip-19/)のTLVを[型の昇順](https://github.com/nostrdevkit/nostr/pull/1554)で並べる。LMDB・SQLite・インメモリの各バックエンドは、NIP-62のvanish後の鍵に対する[ギフトラップを拒否](https://github.com/nostrdevkit/nostr/pull/1559)し、再送信も受け付けない。同じ未リリースソースにマージされた相互運用性の更新では、NIP-A3の支払い先ノードURIの文法とパース処理が[#1562](https://github.com/nostrdevkit/nostr/pull/1562)で追加されたほか（SDK内に支払いフローは含まない）、NIP-47 NWCの `UNSUPPORTED_ENCRYPTION` への対応が[#1561](https://github.com/nostrdevkit/nostr/pull/1561)で行われ、NIP-53およびNIP-60のエッジケースが[#1560](https://github.com/nostrdevkit/nostr/pull/1560)でカバーされており、追加の背景情報は[#1467](https://github.com/nostrdevkit/nostr/pull/1467)で参照できる。

### Nostr.watch {#sandwichfarm-nostr-watch}

Nostr.watchは、NIPと国別フィルターを備えた統合ウェブサイト検索をソースコードにマージした。この検索はソフトウェアに加え、リレーアドレスおよび運営者も対象としている。また、ステートAPIはレポートを破棄せずに未知の短いネットワーク名を受け入れるようになり、読み取り専用のNappletがLiveのリレー可視化をシェル内で利用できるようにした（[#1095](https://github.com/sandwichfarm/nostr-watch/pull/1095)、[#1093](https://github.com/sandwichfarm/nostr-watch/pull/1093)、[#1091](https://github.com/sandwichfarm/nostr-watch/pull/1091)）。

### Shopstr {#shopstr-eng-shopstr}

[マージされたソース](https://github.com/shopstr-eng/shopstr/pull/1095)では、新規出品に一意のアドレスを付与し、編集や再試行をまたいでもIDと未知のタグを保持するほか、リレー上にコピーが残っていてもフィードの削除を尊重し、読み取り専用または書き込み専用の署名付きリレーリストも維持する。`main` 上では、チェックアウト・カート・MCP価格計算が従来形式の数量へのフォールバック付きで[Gamma・NIP-99の在庫制限を適用](https://github.com/shopstr-eng/shopstr/pull/1142)して売り切れ時の支払い可能な見積もりをブロックする一方、[My Listings](https://github.com/shopstr-eng/shopstr/pull/1096)にはマーケットプレイスでフィルターされた出品も編集・削除対象として含まれる。

### @twig Calendar {#tami1a84-calendar}

`main` 上（メンテナーのソーステストで確認、本番環境への展開は未確認）では、@twig CalendarのPR [#26](https://github.com/tami1A84/calendar/pull/26)が購読クエリを承認済みのパブリックリレーに制限している。全体の16リレー上限のもとでURLのイベントアドレスに含まれる承認済みリレーヒントを最大三つまで取り込むため、除外対象リレーにのみ存在するイベントは欠落する場合がある。[Invitation #23](https://github.com/tami1A84/invitation/pull/23)とあわせて、PR [#25](https://github.com/tami1A84/calendar/pull/25)では保存済みイベント終了時にのみリレー・クエリごとの個別カーソルを進めるようにした。遅れて届く古いイベントに対しては、二日間の重複期間と定期的な完全リフレッシュを用いる。Calendarは[Blossom](/ja/topics/blossom/)およびリレーを介した共有前にMP4・MOVの位置情報メタデータを削除し、PR [#20](https://github.com/tami1A84/calendar/pull/20)では未対応形式や削除処理の失敗時にアップロードを拒否して元ファイルがアップロードされないようにすると記載されている。

### Snort {#v0l-snort}

mainブランチのSnortは、まだ読み込まれていない公開済みリストの置き換えをやめ、編集時にも他のリレーを保持します（[41e3f88](https://github.com/v0l/snort/commit/41e3f88d56cf2f2ff184a127a17b131c0e4351de)、[97ccb35](https://github.com/v0l/snort/commit/97ccb356364e297d74a2bfb2247e098993778d69)、[3f3f63b](https://github.com/v0l/snort/commit/3f3f63b48d8fe0afc8786b9c64ccb65c335fa30f)）。また、これらのコミットは無効なギフトラップをチャット一覧に届く前に除外します。[04d5ffc](https://github.com/v0l/snort/commit/04d5ffc03772ab52f871b8af864d58d39ca1ed88)では、再起動後に外側のギフトラップのタイムスタンプが古い暗号化メッセージもさかのぼって取得できることが、mainのソースとリグレッションテストで裏付けられています。四つのコミットはいずれも本番ブランチのsnort-prodには含まれておらず、v0.5.7もソース上の変更履歴ラベルにとどまっています。

### DTAN {#v0l-dtan-server}

既存の[DTANのソース](https://github.com/v0l/dtan-server/commit/fa16e22c89476f84404e6bdbf4cebdd7d63ae01d)では、Nostrトレントメタデータの同期が更新され、Negentropyの有無にかかわらずページ分割でキャッチアップしつつ、リレー制限時にバックオフするようになっています。タグ付きリリースやインスタンスへのデプロイは確認されていません。

### kili {#jodobear-kili}

[#55](https://github.com/jodobear/kili/pull/55)でmasterにマージされた変更では、ソケットを一切開かずに公開のneventおよびnaddrポインタを正確な照会フィルタと順序付きのリレーヒントへ解決します。

### Iris Games {#mmalmi-iris-games}

Iris Gamesの未リリース[ソース](https://github.com/mmalmi/iris-games/commit/57404a8619defd107e79dea9c4739fdc27ef5217)では、プレビューをローカルに保ったまま、サインイン済みユーザーが確認のうえで3D GLBファイルをソーシャルグラフ上で発見できるよう公開Nostrの[kind 30402リスティング](https://github.com/mmalmi/iris-games/blob/57404a8619defd107e79dea9c4739fdc27ef5217/docs/items.md)として共有できます。[後続のコミット](https://github.com/mmalmi/iris-games/commit/eb1b52acc4785a6ad58f4b1e7af760aeb28c75b4)は、成功を報告する前にHashtreeへの保存を検証します。

### openfrost {#open-frost-openfrost}

mainにマージされた[macOS統合](https://github.com/Open-FROST/openfrost/pull/82)コードでは、ウォレットのネットワーク層が上限付きワーカーと再接続ロジックを用い、設定済みのセキュアなWebSocketリレー上のNostrリレーセッションを介してリアルタイムの協調処理を実行します。この統合も、別個のタイミング変更（[#85](https://github.com/Open-FROST/openfrost/pull/85)）も、ウォレット画面を追加するものではありません。

### Manifest (nostrig) {#manifest-nostrig}

Manifest (nostrig)は、Giteaと並んで[NIP-34](/ja/topics/nip-34/)のIssue、PR、パッチをBeads互換の作業項目へ投影します。開発コミットでは[リレーをバックエンドとしたボードコマンド](https://github.com/chebizarro/nostrig/commit/bcdade808bb3ab190dffc08f1b9223de6556fa7a)および[エスカレーションの一覧表示と公開](https://github.com/chebizarro/nostrig/commit/d043227fd66592a395b2bdf63607b1c305fdc5b6)が追加されていますが、検証済みの署名付きリリースはありません。

### Hibiki {#chiefmonkeyart-torii-hibiki}

ローカルでランキングを行うブラウザ向けNostrフィードのHibikiには、[署名済みのNIP-34リポジトリアナウンスメント](https://njump.me/nevent1qqs89hwneqmazt8spyhrnzlvdej90shldrt36fmjnhkmjkj33cc95zqpz3mhxue69uhhyetvv9ujumn8d96zuer9wc9l6rhz)と、それ以前にマージされた[NIP-46リモートサイナーのソース](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/22)があります（メンテナーがChromium上で代用サイナーを用いて確認済みですが、実際のサイナーアプリでは未検証です）。マージ済みのソースでは、フルプロフィールペインの追加と大規模プロフィールのメモリ使用量削減が行われ（[v0.2.19](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/25)）、共有メニューもリンクコピー、Nostrアドレス、インラインのリポストおよび引用アクションへ置き換えられています（[v0.2.20](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/26)）。さらにmain上では、失敗した操作を復旧できるワンプッシュ署名投稿も有効になっています（[#27](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/27)、ソースタグは[v0.2.21](https://github.com/ChiefmonkeyArt/torii-hibiki/tree/v0.2.21)で、パッケージ化された[GitHubリリース](https://github.com/ChiefmonkeyArt/torii-hibiki/releases)はありません）。接続済みウォレットによるZapは、設定されている場合に明示的な確認プロンプトと上限を維持します。

### Hermes Chat {#relay-ngit-hermes-chat}

[第54号](/en/newsletters/2026-12-23-newsletter/#nip34-discovery-30-hermes-chat-c-prototype)で初めて取り上げたNostrデスクトッププロトタイプのHermes Chatは、[グループチャット](https://gitworkshop.dev/npub1zsnt3ph8dqgj57pfnasrnwa0kwlal2x4n4jukq5m0qwn5vf67g9seletty/relay.ngit.dev/Hermes-Chat/commit/af81b6a6fd160496f13c2512d46cad26494cdda8)を `master` ソースへ直接追加し、テストしています。

### Ficus Relay {#nogringo-ficus-relay}

Ficus Relayは、strfry派生のNostrリレーです。[masterにマージされたソース](https://github.com/nogringo/ficus-relay/commit/78cbe06d765331890d474aceab857be8a4e4508e)では、イベント照合に設定済みの読み取り権限を尊重させ、照合処理を通じて認証済みの読み取り主体を引き継ぐことで、権限を持つ受信者が自身のギフトラップを同期できるようにしています。

### glub-chat {#glub-labs-glub-chat}

glub-chatにおける二つのソースコミット（[2d356ea](https://github.com/glub-labs/glub-chat/commit/2d356eaf65188a891c397365d1bc0a3f89b5e7c3)、[6eeb87f](https://github.com/glub-labs/glub-chat/commit/6eeb87f0b2091a4771135a9d937cf310200db5ed)）により、すでにリレーへ公開されているジオタグ付き投稿のマップ上での扱いが更新されました。マップはフィードやページ上で見つかった検証済みのジオタグ付き投稿を保持し、より古い公開済み投稿を追加のリレーから読み込みますが、保持状況はリレーによって異なります。

### Zap.stream {#v0l-zap-stream}

zap.streamの十二月30日付[0.6.0変更履歴](https://github.com/v0l/zap.stream/commit/95c7266e873f749e719d0b3d6cc723b536045284)には、リモートサイナーログインと再利用可能なストリームキーによる番組スケジュール機能を備えた、刷新後のWebクライアントが記載されています。また、ストリームチャットにおいてKickと並びTwitchとYouTubeも挙げられています。十二月30日の別個のワークフローでは、[nsiteビルド](https://github.com/v0l/zap.stream/actions/runs/52769465455/job/163330236717)およびamd64/arm64向けの `voidic/zap-stream:latest` [Dockerイメージ](https://github.com/v0l/zap.stream/actions/runs/52769465581/job/163331416507)が公開されました。[十二月29日のnsiteデプロイ](https://github.com/v0l/zap.stream/actions/runs/52635268844/job/162883360431)でリリースされた[視聴ページのおすすめ機能](https://github.com/v0l/zap.stream/commit/d01a5b872f3f58435db441cd05e9578813ab079b)は、現在の配信者、フォロー中のクリエイター、およびその他の投稿者から重複を除いた動画を提案します（ミュート済みの配信者は除外）。同デプロイに含まれる[ダッシュボードのストリーム選択機能](https://github.com/v0l/zap.stream/commit/474fed9e811ebff6234d8cdb8be7c274268edfae)では、配信者が既存のライブNostr配信を選んで管理でき、配信終了時にはフォールバックします。

### strfry {#hoytech-strfry}

Strfryの[PR #300](https://github.com/hoytech/strfry/pull/300)は十二月30日時点でmasterに対してオープンになっていた提案であり、クライアントが単一の接続上で複数のアイデンティティを認証できるようにし、専用の[NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md)ポリシーを用いてAUTHの鮮度を検証する内容です。ソースはこの提案を実装しており、機械的なテストも記載されています。メンテナーによる採用やマージの裏付けはありません。

### White Noiseデスクトップ {#marmot-protocol-whitenoise-linux}

未リリースの`develop`では、White Noiseデスクトップ（Linux、macOS、Windows）が[ローカルのチャット削除](https://github.com/marmot-protocol/whitenoise-linux/commit/91425fe1f8b96d76dd4414d54fb9ce0b4fb4c602)（退室せずに履歴、下書き、送信待ちメッセージを消去し、その後のメッセージでチャットが再び表示される）と、全メンバーのデバイスが対応した段階で権限を持つ管理者が実行できる[グループ全体の解散](https://github.com/marmot-protocol/whitenoise-linux/commit/79537aeeabab8a4dde6d6835dab39ef596bb4f99)を分離した。グループ同期が停滞した際の選択肢として、「再試行」と、保存済みメッセージを保持したままデバイス状態を置き換える[再参加の提案](https://github.com/marmot-protocol/whitenoise-linux/commit/500e53d01e9c2e36ce668566d24801dd22a2a022)が追加された。鍵のインポート時には公開前の[インボックス／アウトボックスリレーの確認](https://github.com/marmot-protocol/whitenoise-linux/commit/f838943e7aae99fc43ade90d493d88eaaa86885f)を促すことがあり、不完全な探索で見落とされたリストが公開によって置き換わる可能性を警告する。さらに`/person`で保存済み連絡先の[`nostr:npub`](https://github.com/marmot-protocol/whitenoise-linux/commit/80a305a1435258650b992bd42d415359ea0223d0)を挿入でき、「[すべてのチャットをエクスポート](https://github.com/marmot-protocol/whitenoise-linux/commit/1fc7f659cd89a7b2f0a954d8725b60917ccc89ac)」は鍵を含めず不足ファイルの取得も行わずに、未暗号化のMarkdownとキャッシュ済み添付ファイルをローカルへ書き出す。Linuxのサインインでは`nsec`のQRコードを読み取って[ローカルへの鍵インポート](https://github.com/marmot-protocol/whitenoise-linux/commit/96188aa142d7cd4fdfa8814c91d9631f30639eed)を行える（リモートサイナーは使用しない）。

### Dart NDK {#relaystr-ndk}

パッケージリリースはないものの、Dart NDKのソースのみの`master`（[#1026](https://github.com/relaystr/ndk/pull/1026)、[#1027](https://github.com/relaystr/ndk/pull/1027)）は、返信・コメントおよび引用・リポスト用のヘルパーに加え、キャッシュ済みの投稿者インボックス経由で対象イベントへリアクションする機能を追加している。これらのマージにより、リレーセットにブートストラップへのフォールバックが加わり、署名付きリレーヒントからは認証情報を含むクエリおよびフラグメント項目が除外される。別のマージでは、再接続リトライ付きのオプトイン方式の`useBroadcastPipeline`リレープールブロードキャストが導入され、キャッシュ書き込み無効時に従来の置換可能イベントが拒否される不具合も修正された（[#1030](https://github.com/relaystr/ndk/pull/1030)）。明示的エンジンとジャストインタイムエンジンは、リレーに到達できない理由を報告するようになった（[#1032](https://github.com/relaystr/ndk/pull/1032)）。利用できない組み込みのNIP-85アサーションプロバイダーは削除されたため、アプリ側で別途設定する必要がある（[#1039](https://github.com/relaystr/ndk/pull/1039)）。プロフィールメタデータの等価性判定にはコンテンツ、タグ、更新時刻が使われるようになり、公開鍵は識別用として扱われる（[#1040](https://github.com/relaystr/ndk/pull/1040)）。内部の探索、ディレクトリ、ランキングの各基盤は、ルーティングの変更やエクスポートを伴わずにマージされた（[#1033](https://github.com/relaystr/ndk/pull/1033)）。実験的なオプトイン方式のインボックス／アウトボックスルーティングは引き続きオープンとなっている（[#1052](https://github.com/relaystr/ndk/pull/1052)）。[#1031](https://github.com/relaystr/ndk/pull/1031)はオープン中で、応答のない明示的リレーでの置換可能イベントに対する遅延リトライを扱っている。別のオープンPRである[#1041](https://github.com/relaystr/ndk/pull/1041)は、型付きの拒否応答を備えたキャンセル可能なNIP-46ログインを追加する提案だ。そのブランチでは固定の待機上限が取り除かれているため、キャンセルシグナルを渡さない呼び出し元はサイナーの応答を待ち続ける。オプトイン方式のリクエストパイプラインによるbunkerログインは、同ブランチでは依然として失敗する。

### LaWallet Android {#lawalletio-android-wallet}

[mainにマージされた](https://github.com/lawalletio/android-wallet/pull/129)変更は、ページネーションを用いたNIP-47の`list_transactions`呼び出しによってウォレット再接続時に取りこぼした決済済みトランザクションを復元するもので、回帰テストも含まれている。複数の取りこぼし決済は一つの通知にまとめられる一方、LNCurlホスティング手数料と識別された少額の出金は通知を出さずにアクティビティへ残る。共通のウォレットインターフェースを通じて同じロジックがローカルアダプターにも適用されるが、APKのバージョンおよび配信状況は未確認のままだ。

### OakGateとSafebox Acorn {#trbouma-oakgate}

OakGateは[Acornのコードを固定参照](https://github.com/trbouma/oakgate/commit/cbfa54f835b8f79a91981a244277adecf2ea30d4)しており、そのコードは適格なClearプルーフを受領後に設定可能な閾値64で自動統合し、置き換え後のプルーフ状態をウォレットのNostrリレー経由で公開する。統合はミント復元に対応する手数料ゼロの適格なClearキーセットに適用され、通常のCash/sat残高は対象外だ。この変更はソースコード上のみにとどまり、タグ付きリリースやデプロイは確認されていない。

### ZEUS {#zeusln-zeus}

未リリースの`master`では、ZEUSのNostr Wallet Connect（NWC）が処理中のインボイス作成を成功または失敗まで各接続のレート制限と保留中インボイス上限に計上するほか（[#6229](https://github.com/ZeusLN/zeus/pull/6229)）、共有ストア保護では、ミントでのメルト処理が保留中のインボイスに対し、手動またはNWCを資金源とするCashu支払いの再実行が再起動後も照合で未払いが確認されるまで拒否される（[#6225](https://github.com/ZeusLN/zeus/pull/6225)）。オープン中の提案[#6247](https://github.com/ZeusLN/zeus/pull/6247)は、新たなNIPやリクエスト種別を追加することなく、受理済みのNWCにおける残高、情報、インボイス、トランザクション、署名の各リクエストを、非同期処理や遷移をまたいで発行元のウォレットセッションと再照合する内容だ。これとは別に、オープンな[#6248](https://github.com/ZeusLN/zeus/pull/6248)は、Cashuの削除および該当するNIP-78ミントリストの更新を開始元のウォレットに紐づけることを提案している。

### Tasuki {#comamoca-tasuki}

Tasukiはmainブランチ上で、マージ済みの二つのプルリクエスト（[PR #3](https://github.com/Comamoca/tasuki/pull/3)および[PR #4](https://github.com/Comamoca/tasuki/pull/4)）を通じて、オプションのErlang/Mistランタイムと対応するNixビルドを追加した。デフォルトは引き続きBunであり、両ランタイムとも同じSQLiteスキーマを使用する。クエリ前にサブスクライブすることでイベント配信の隙間を塞げる一方、重複配信が発生し得る。メンテナーはスモークテストの実施を報告しているものの、対応するリリースやデプロイは独立して確認されていない。

### Kalimat {#hassan2026go-kalimatvideo}

Kalimatのアラビア語Webクライアントは、mainブランチの[コミット 4f01b71](https://github.com/hassan2026go/kalimatvideo/commit/4f01b71edb26cc29235764a4ad7aba603ad07cdc)と[コミット ac223e8](https://github.com/hassan2026go/kalimatvideo/commit/ac223e84cc95303fef9642954c2fd87daa947bdb)で新たなインタラクションを追加しています。これらの更新により、[NIP-57](/ja/topics/nip-57/)のZapインボイス受け渡しと、暗号化された[NIP-17](/ja/topics/nip-17/)の画像・音声添付が導入され、該当ファイルは[Blossom](/ja/topics/blossom/)に保存されます。モデレーション関連のソースコードにも理由付きの[kind-1984通報](/ja/topics/nip-56/)と共有フィルタリングが加えられていますが、これらコミットのデプロイは未確認のままです。

### Fava2 {#pablof7z-fava2}

Fava2はmasterブランチの[サブスクリプション引き継ぎコミット](https://github.com/pablof7z/fava2/commit/4fffc1e010b074656e5ca6ad92d5830396291bef)により、Rust製リレークライアントのコードを更新しています。この変更は影響を受けるリクエストをインデックス化し、代替のリレーフィルタが書き込まれるまで既存のサブスクリプションを開いたまま維持します。確認の根拠は未リリースのmasterソースコードとソース内のテストであり、[プロジェクトのタグ](https://github.com/pablof7z/fava2/tags)には該当するリリースが掲載されていません。

### Nyves {#sebastix-group-nyves-nyves-nl}

Sebastixは十二月30日の08:24Zに、オープン状態のプロフィールテーマ設定に関する[PR #2165](https://github.com/nostr-protocol/nips/pull/2165#issuecomment-8214898676)でオプションのbackground-positionフィールドを提案しました。その日の午前遅くに、Nyvesは[developコミット](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/commit/eaea87ec1dce3358eb7ba6e592a4256be15af4bb)を、成功した[CIパイプライン](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/pipelines/3263709525)上でビルドしました。このコミットは、Nyvesの八月のソースコードに基づくkind 16767プロフィールテーマ設定を拡張し、bg posフィールドをCSSの背景位置として描画するほか、背景サイズ用に`mode`を別途読み込みます。また、既存のテーマ検索で`npub`の入力も受け付けます。本番環境へのデプロイは未確認のままです。

### Gift Roulette {#oluengo-gift-roulette}

Gift Rouletteが十二月26日に公開したコミット[af23be4](https://github.com/oluengo/gift-roulette/commit/af23be4e65c34b52c7a387ab8af1f16d95957144)と[ceba28b](https://github.com/oluengo/gift-roulette/commit/ceba28bc6973e031a659f2fc1b534f1269b344aa)では、誰が割り当てを開いたかをシークレットサンタの主催者に示す既読レシートが追加されています。参加者が正しいPINでリンクを開くと、コードは主催者が保持者を把握している一度限りの鍵を用い、空で有効期限付きの[kind-30078](/ja/topics/nip-78/)レシートに署名して公開します。[公開ページ](https://oluengo.github.io/gift-roulette/)は、既存のオプションである[NIP-17](/ja/topics/nip-17/)配信とあわせて該当する実装を提供していますが、実際のエンドツーエンドの抽選は実行されていません。

## 新規プロジェクト

### Nostrocket CLI {#hzrd149-nostrocket-cli}

Nostrocketの初回[v0.1.0 CLIリリース](https://github.com/hzrd149/nostrocket-cli/releases/tag/v0.1.0)では、アカウントなしで作業を探し、課題やロケットを確認できるLinuxおよびmacOS向けバイナリが公開された。作業の引き受けといった操作にはサイナーが必要となる。v0.1.1後の未リリース開発ソースでは、[CLIのmasterブランチのコミット](https://github.com/hzrd149/nostrocket-cli/commit/12c4e4f65249c5323cacc1e30fa549badfc75d2e)により、新規の汎用コメント投稿に代えて、[Nostrocketプロジェクト仕様](https://github.com/nostrocket/NIPS/commit/7537c8786b749626d33a9498637bc345b2396b36)に基づく専用のkind 1418クレームとkind 1419ソリューションが実装されている。

### akebono {#lkjsxc-akebono}

Akebonoは公開Nostrランデブーを介してAndroidおよびiOSをブラウザとペアリングする。Android向けでは、[Akebono v0.5](https://github.com/lkjsxc/akebono/releases/tag/v0.5)はそのランデブーでブラウザとペアリングするバージョン付きAPKを公開し、[Akebono v0.6.8](https://github.com/lkjsxc/akebono/releases/tag/v0.6.8)は画面操作とWebRTCメディアに対応する。なお、同バージョンではエミュレータとブラウザでのテストが報告されているものの、スマートフォン実機での検証は行われていない。iOS向けには、[未署名のios-v0.6.10テスト用IPA](https://github.com/lkjsxc/akebono/releases/tag/ios-v0.6.10)により、iPhoneまたはiPad側でペアリング済みの閲覧専用ブラウザに向けて画面と音声の共有をホストできる。プロジェクトは合成フレームと合成音声を用いたMacおよびChromeでのテストを報告しているが、iOS実機でのキャプチャは未検証のままである。

### dumb-relay {#nogringo-dumb-relay}

[dumb-relay v0.1.0](https://github.com/nogringo/dumb-relay/releases/tag/v0.1.0)では、置換可能イベントと一時イベントを通常のレコードとして保存し、到達可能なすべての書き込み元を受け入れる初回の[NIP-01](/ja/topics/nip-01/)コンテナアーカイブが提供された。公開済みの[v0.4.0リリース](https://github.com/nogringo/dumb-relay/releases/tag/v0.4.0)には、v0.1.0に続く[運営者向け制御の実装](https://github.com/nogringo/dumb-relay/commit/8228f2ad6505f1136768f5b00369b60490d576c8)が含まれ、NIP-11リレーメタデータとアドレスごとの処理量制限も加わっている。v0.4.0のコンテナマニフェストは検証済みである一方、公開リレー上で稼働しているバージョンは確認されていない。

### cryptogram-android {#nullnullseven-cryptogram-android}

Cryptogramの[十二月28日のAndroid向けv13.4.6-1リリース](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-1)は、メッセージングのトランスポートにTelegramを維持しつつ、すでにNostrフィードを読み取り専用ソースとして直接読み込める。続く[十二月29日のv13.4.6-2リリース](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-2)では、タップで読み込む保護付き画像表示とプロキシ対応が追加された。いずれのタグ付きリリースにも、GitHub上で三つのAPKバリアントが掲載されている。レビュー対象の変更はソースコードで裏付けられているものの、APKの実行と独立したF-Droidでの配布は検証されていない。

### Nostr Boutique {#s7nc-nostr-boutique-client}

Nostr Boutiqueの初回ネイティブデスクトップ向けプレリリース[v0.2.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.2.0-beta.1)はmacOS、Windows、およびLinux向けに公開され、その後[v0.3.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.3.0-beta.1)が続いた。[NIP-99](/ja/topics/nip-99/)の出品に加え、[v0.3.0-beta.1のソース](https://github.com/S7NC/Nostr-Boutique-Client/commit/1ede420121deb80d0b1bf2018a01bb2590109e93)には[NIP-17](/ja/topics/nip-17/)を用いた範囲限定のチェックアウトメッセージングと、外部ウォレットへの引き渡しを伴うLightningインボイス作成が記されている。同アプリは資金の保管や支出を行わない。実際の決済や履行フローは独立検証されていない。信頼済みプラットフォーム署名も未対応のまま残っている。

### Nostr2Telegram {#weskerty-nostr2telegram}

[Nostr2Telegram](https://github.com/weskerty/Nostr2Telegram/releases/tag/v0.3.0)は、管理者が対応付けたTelegramのグループまたはトピックとNostrのbitchatジオハッシュルームを接続するLinuxおよびWindows向けブリッジを提供し、アクセスフィルタリングも備える。ブリッジされたメッセージは双方から閲覧可能となる場合がある。

### Coaster {#dmnyc-coaster}

新しいブラウザ拡張サイナーのCoaster（[v1.0.0](https://github.com/dmnyc/coaster/releases/tag/v1.0.0)から[v1.2.0](https://github.com/dmnyc/coaster/releases/tag/v1.2.0)）は、各サイトを選択したNostrアカウントに紐付け、アカウントごとに別個のウォレット接続を持たせ、プロンプトに対象アカウント名を表示する。

### Concordツール {#concord-tools}

[ConcordLink](https://concordlink--littlebit.sites.wisp.place)は[Nostr上で発表された](https://njump.me/nevent1qqs24ms2hfym2cxly5y6qsdkwjdfrq3tu6vwc3l86fc3psaa93t7dsspzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhg6udyf4)稼働中のプロトタイプで、VectorまたはArmadaを選択肢として示す中立的なランディングページを通じ、CORD-05の招待をそのまま転送する。初回の[ソース](https://gitworkshop.dev/npub1pra8zgw2hrckthu0xexs5k7xvz5mt6rsfk09e9egehnj7q8mpp9s8vr6v5/relay.ngit.dev/concordlink)では、ブラウザ上でそれらを変換する。[concord-cli](https://gitworkshop.dev/rafftyl@allod.rafaltyl.com/concord-cli)も[Nostr上で発表されており](https://njump.me/nevent1qqsfrpq5td2772hzvrlekdaflzupr89y3fxk9xj0z7l6xmlxsquc4rcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgtyrgfg)、[Concord V2](/ja/topics/concord-protocol/)コミュニティの一覧表示、参加、やり取りを[NIP-42](/ja/topics/nip-42/)リレー認証で行うための初回スタンドアロンGo CLIソースを提供する。作者はArmadaとの相互運用性について述べている。

### Picard {#mptfire-picard}

AndroidおよびLinux向けのNostrアプリランチャーである[Picard](https://github.com/mptfire/picard)は、初の一般向けリリースとして[v0.1.0](https://github.com/mptfire/picard/releases/tag/v0.1.0)を公開した。Verdanaを基盤として構築されており、Androidでは[NIP-55](/ja/topics/nip-55/)サイナーに対応する。

### Slot {#doktorshift-slot}

Slotは外部でのAndroidビルドを手引きし、アプリのレビューやコメント機能と並行してNostrストア公開を個別に署名する。0.1.0、0.4.0、0.5.0、0.6.0の各バージョンは、[署名済みkind-32267のdev.slot.androidリスティング](https://nostr.at/nevent1qyv8wumn8ghj7un9d3shjtn6v9c8xar0wfjjuer9wcq3vamnwvaz7tmjv4kxz7fwwpexjmtpdshxuet5qqsr0e4aa60lz8hfreqp89w6g7x8kgfzt3knfhpxg9m4neagw28c85cnfea3h)配下で署名済みストアリリースとして検証されている。GitHubでは[v0.1.0インストーラー](https://github.com/DoktorShift/slot/releases/tag/v0.1.0)と検証済みの[v0.5.1インストーラー](https://github.com/DoktorShift/slot/releases/tag/v0.5.1)が公開されており、後者ではSlot管理の鍵向けにパスワード保護付きリカバリファイルと復元チェックが追加された（外部サイナーは各自で鍵を保持する）。ただし、これに対応する署名済みZapstoreリリースは見つかっていない。[GitHub v0.6.0](https://github.com/DoktorShift/slot/releases/tag/v0.6.0)にはAndroid APK、Apple silicon向けDMG、Windows EXE、およびLinux向けのAppImageとdebインストーラーが掲載されている。同リリースでは四週間分のパブリッシャー活動、検索や絞り込みができるアプリフィードバック、そしてストアのインストール数とは別個の任意のGitHubダウンロード数表示が加わった。パブリッシャーの報告によると、GitHubとZapstoreではAPKの署名IDが異なるため、チャネルをまたいだアップデートは行えない。

### Mimamori {#oluengo-mimamori}

[Mimamori](https://oluengo.github.io/mimamori/)のベータ版[v0.1.0](https://github.com/oluengo/mimamori/releases/tag/v0.1.0)から[v0.12.1](https://github.com/oluengo/mimamori/releases/tag/v0.12.1)は、Android 8+スマートフォンのカメラモードとビューワーモードをNostr鍵で連携させて直接映像をやり取りし、Tailscale検出にCitrineを使うほか、アプリ内蔵の単独Tor経路も備えると[v0.12.1 README](https://github.com/oluengo/mimamori/blob/v0.12.1/README.md)に記されています。[v0.6.0](https://github.com/oluengo/mimamori/releases/tag/v0.6.0)では、プライベートなNostr動体検知メッセージと、ユーザーリレーへの設定およびリンクの暗号化バックアップを追加しましたが、動画と秘密鍵は対象外です。続く[v0.7.0](https://github.com/oluengo/mimamori/releases/tag/v0.7.0)では、同じNostrアカウントを使いブラウザごとに個別のカメラ承認を行うオプトインの[ライブブラウザビューワー](https://oluengo.github.io/mimamori/live/)を導入し、[v0.12.0](https://github.com/oluengo/mimamori/releases/tag/v0.12.0)では30日間操作がないブラウザの失効機能と、リレーに初回受理されなかったアラートの再送機能を追加しています。

### nomi {#ocknamo-nomi}

[v0.1.19までのNomi](https://github.com/ocknamo/nomi/releases/tag/v0.1.19)は、アクセント記号を区別しない検索と中国語の[NIP-50](/ja/topics/nip-50/)検索を改善し、SSDへの書き込みを削減しています。公開サイトには、AnyZap 1.1.0を使ったオプションの運営者Zapリンクが追加されました。その後の`main`では、新しいタグを付けずに1.3.0を使用しています。[リリースv0.1.7では停滞したリレーに再接続](https://github.com/ocknamo/nomi/releases/tag/v0.1.7)して短時間の障害分を補完し、[v0.1.9では取り込みを一時停止](https://github.com/ocknamo/nomi/releases/tag/v0.1.9)する仕組みにより、空き容量2 GB未満で停止して3 GBで再開する間も検索を利用できます。稼働中の検索を続けながら、保存済みノートから[v0.1.12が置換用インデックスを再構築](https://github.com/ocknamo/nomi/releases/tag/v0.1.12)できるようになりましたが、二重インデックス分の容量に加え、ディスクの余力も必要です。[Ditto風のv0.1.13フィルタ](https://github.com/ocknamo/nomi/releases/tag/v0.1.13)により、リレークライアントやWebユーザーはブリッジされたノートの除外（`protocol:nostr`）やActivityPub由来のノートの一致検索（`protocol:activitypub`）を行えます。タグv0.1.19はGitHub上にソースのみ公開されており、リリースアセットはありません。その[タグ付きREADME](https://github.com/ocknamo/nomi/blob/v0.1.19/README.md)はUmbrelコミュニティストアからの導入手順を記載しており（レビュー時は未インストール）、タグ付きCompose設定は公開イメージ`ghcr.io/ocknamo/nomi:0.1.19`（amd64/arm64）を固定指定しています（OCIマニフェスト確認済み）。

### Intermesh {#forgesworn-intermesh}

[Intermesh](https://github.com/forgesworn/intermesh/commit/71d6ca0b96fadb0c9dab2d5164f823f92fcb90c5)はLinux/macOSバイナリの[v0.2.3](https://github.com/forgesworn/intermesh/releases/tag/v0.2.3)に続いて[v0.3.0](https://github.com/forgesworn/intermesh/releases/tag/v0.3.0)を公開し、複数連絡先に対応したMeshCore Nostrブリッジのエイリアス、オプトインのMeshtasticテレメトリと精度上限付きの位置情報転送、Debianパッケージを追加しました。再ビルド版の[v0.3.1](https://github.com/forgesworn/intermesh/releases/tag/v0.3.1)ではamd64/arm64のBookworm（Debian 12、Raspberry Pi OS）におけるglibcの不整合を修正しており、プロジェクトノートではインストール時のスモークテストと無線ベンチ検証が報告されています。

### Loopbunker {#ikuradon-loopbunker}

[Loopbunker](https://github.com/ikuradon/Loopbunker/commit/a9f2386f3053f7741f2dab28007a5f2ae334f5a0)は、bunker URL経由でSafariへ署名を提供するローカルiPhone向け[NIP-46](/ja/topics/nip-46/)サイナーのソースコードを公開しています。利用にはXcodeでの手動ビルドが必要で、公開バイナリやApp Store掲載はなく、nostrconnectモードも未検証です。

### arkade-collect {#kukks-arkade-collect}

[Arkade Collect](https://github.com/Kukks/arkade-collect/commit/f0df35f4bda65cb97e835fe977f87d26808661bb)は、暗号化されたNostrイベントを使って支払いリンクや請求書、分割決済を扱うブラウザ専用プロトタイプです。利用には実験的なArkade Walletのフローに加え、開始側のブラウザを開いたままにしておく必要があります。

### anyzap {#lokuyow-anyzap}

AnyZapのZap用Webコンポーネントは[npm v1.3.1](https://registry.npmjs.org/anyzap/1.3.1)で公開されており、[セットアップおよび共有リンク用サイト](https://lokuyow.github.io/anyzap/)が配信するJSも、[オプションのホストアプリ署名とウォレットルーティングを備えた1.3.1のソース](https://github.com/Lokuyow/anyzap/commit/224879aca25b2d1abd2ba063ac1c8e4ea8b5d46b)と厳密に一致しています。v1.1.0では、記名Zap向けにオプションで選べるインラインサインイン（ブラウザサイナーまたはNosskey）と匿名Zapを追加しました。続くv1.2.0は、ホストダイアログAPIオプションと、他者の受信プロフィールに加えリレーやWebページ対象での厳格なウォレット互換性を盛り込みました。さらにv1.3.0では、要素単位のホスト署名と刷新されたウォレット選択画面を導入しています。応答のないリレーを待たずに済む[高速なレシート表示とキャッシュ](https://github.com/Lokuyow/anyzap/pull/44)も加わりました。v1.3.1では、[設定済みのデフォルトリレーすべてと受信者の受信箱を対象にレシートを読み取る](https://github.com/Lokuyow/anyzap/pull/69)ようになりました。削除されたデフォルトリレーのみに残る古いレシートは含まれない場合があります。パッケージとサイトの取得により配布自体は確認済みです。一方、実際のZap送信やウォレット決済、および一般的なウォレット間の相互運用性は未検証のままです。

### HomeData-agent {#lonniev-homedata-agent}

HomeDataの[パブリッシャー](https://github.com/lonniev/HomeData-agent/commit/3c6fbaab0e2ad29e21aa5a9b324c4ce13d0e413e)は、許可リストで絞り込んで暗号化した[NIP-59](/ja/topics/nip-59/)形式のApple Homeセンサースナップショットをリレーへ送信し、[HomeData-mcp](https://github.com/lonniev/HomeData-mcp/commit/514383135307037b41a66b74190cc2cec9b748b6)がそれらのリレーを検出して自身の鍵宛てのギフトラップを読み取ります。マージ済みのパブリッシャー側ソースには、手動引き継ぎに対応した[ホームごとのMac優先パブリッシャー選出](https://github.com/lonniev/HomeData-agent/pull/10)、[NIP-05によるオーナー／リーダーのエイリアス設定と署名済みプロフィール公開](https://github.com/lonniev/HomeData-agent/pull/4)、さらにMacの位置情報アクセスを要求せずに暗号化スナップショットへ含める[iPhone/iPadで設定したホーム位置情報のiCloud同期](https://github.com/lonniev/HomeData-agent/pull/14)が加わっています。リーダー側のマージ済みソースはこの現在位置フィールドを読み込みますが、パブリッシャーとリーダーの双方ともソースコードのみの更新にとどまり、公開デプロイやTestFlight配布は未検証です。

### agate {#nogringo-agate}

[Agate](https://github.com/nogringo/agate/commit/c0f9abf8cc136bdee7b5144133fb80567fe14db8)は、単一キュレーターの手動リストとワンホップのフォローを対象に、署名済みアサーションで[NIP-85](/ja/topics/nip-85/)のkind 30382クエリへ応答します。ソースコードでは[運営者鍵がリンクされています](https://github.com/nogringo/agate/commit/ed8a7b7cb009c7e3c6c899bf20afcc412f3c24aa)。タグ未付与の`main`では、キュレーターリストの異なる二名から通報された自動組み込みのhalo鍵を除外する[キュレーションリレーポリシー](https://github.com/nogringo/agate/commit/909f9982dfa27815805131bc447f69a3826cb53a)が追加されています。手動リストは保持され、キュレーターによる除外指定が組み込みに優先します。リレーの実行およびポリシー適用の実態と、稼働中の公開リレーのバージョンについては、いずれも独立した検証は行われていません。

### bloodstone {#psycarlo-bloodstone}

チーム向けリレー[Bloodstone](https://github.com/Psycarlo/bloodstone/commit/66d6570a80cd7e9d439eba21faa2f106067b4683)は、公開パスと[NIP-42](/ja/topics/nip-42/)非公開パスに加え、[Dockerパッケージング](https://github.com/Psycarlo/bloodstone/commit/bae9451fbeacf0e76d314ddbb699b501651fbed6)や任意で併設できる[Blossom](/ja/topics/blossom/)を提供する。タグ未付与の`main`ソースでは、ホスト環境への展開は未確認のままだが、マージ済みプルリクエストにより[NIP-86リレー管理、NIP-77 Negentropy同期、NIP-50検索](https://github.com/Psycarlo/bloodstone/pull/2)が追加されている。同じタグ未付与のブランチは[オプションのSQLiteディスクインデックス](https://github.com/Psycarlo/bloodstone/pull/8)も導入しており、メンテナーの報告によればメモリ使用量が765 MBから41 MBに減少する一方、初回インデックス作成と一部の検索は遅くなる。

### farkal {#soulforcode-farkal}

[Farkal](https://github.com/soulforcode/farkal/commit/3a654b682a33c0b9daace870f1e25fb40dd55b33)は、公開Nostrリレー経由の暗号化シグナリングと手動ペアリングへのフォールバックを備えた、ブラウザ間の直接ファイル転送向けソースを公開している。そのPagesデプロイは変更可能であり、パッケージの提供は謳われていない。

### zap-glass {#v0l-zap-glass}

ネイティブのzap.streamクライアント[zap-glass](https://github.com/v0l/zap-glass/commit/4d34354130596f44de37e2a26327ffe0ca392f6b)が[v0.1.0](https://github.com/v0l/zap-glass/releases/tag/v0.1.0)を初公開した。対応環境はLinux（x86_64、arm64）、Windows（x86_64）、macOS（Apple silicon）、Android（arm64）である。このタグ付きリリースは、配信の探索、デスクトップでのライブ再生、チャット、接続済みウォレットによるZap、さらにNIP-46、AndroidのNIP-55、またはシステムに保存したローカル鍵でのサインインを提供する。タグに含まれる[クリエイター向けツール](https://github.com/v0l/zap-glass/commit/f85388e2ffa873c3e261f9ff285d91d3e54ea2be)には、ライブ配信の設定・監視やウォレット管理を行うダッシュボードに加え、Blossomへ動画をアップロードして署名済みNostr動画ノートを公開するワークフローも備わる。リリース済みのv0.1.0 Android APKには動画再生機能がなく、iOSパッケージも公開されていない。タグ作成後、タグ未付与の`main`は未出荷の[AndroidおよびiOS向け再生コード](https://github.com/v0l/zap-glass/commit/28de63ca563411afefb4785728c5a7f2dca43a38)を追加し、リレー応答の到着に合わせて[探索イベントとチャットイベントを表示する](https://github.com/v0l/zap-glass/commit/0b9c1aa643de49d63655d5e04db941283efba22a)。

### friendchat {#yuancl666-friendchat}

[Friendchat](https://github.com/yuancl666/friendchat/commit/4262f3b1ff341c112598cda12fa6d360cce2c93d)は、プレゼンス確認とマッチングにNostrイベントを用いる匿名ブラウザチャットのソースを公開しており、ベストエフォート削除付きのオプション機能としてリレー基盤の暗号化フレンドメッセージも含む。リンク先のデモはHTTP 403を返した。

### Suvidha {#sri8397-suvidha-expenses}

[Suvidha](https://github.com/Sri8397/suvidha-expenses/blob/v1.0.5/README.md)はネイティブのAndroid向け割り勘アプリで、友人が関わる割り勘には承認が必要となる。グループ会話と台帳は、[Marmot](/ja/topics/marmot/)を用いた暗号化イベントとしてNostrリレー経由で送受信される。GitHub上の[v1.0.5](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5)リリースはデバッグAPKである。

### Auth App {#auth-app}

初期段階の[Auth App](https://gitworkshop.dev/npub1qdsjkr46urkg6vqrr3zqhgy8l7dazc5k9hlm5jmwqg0vft7hzgtqamgfw3/nostr.sudocarlos.com/auth-app)ソースには、アプリ単位・操作単位の承認機能、アプリ起動中の[NIP-46](/ja/topics/nip-46/)、Safari向け[NIP-07](/ja/topics/nip-07/)を備えたClave派生のiOSサイナーが記載されている。メンテナーはテスト鍵の使用を推奨しており、監査を受けておらず、プッシュ通知を基盤とするバックグラウンド署名もない点を注記している。

### Static Nostr Press {#static-nostr-press}

未リリースで開発中の[Static Nostr Press](https://git.sprovoost.nl/static-nostr-press)ソースは、[NIP-23](/ja/topics/nip-23/)の長文投稿から静的HTMLを生成し、著者のWeb of Trustに基づくコメントを描画する。ユーティリティはWordPressの投稿とコメントをインポートしつつ、テーマを静的テンプレートとして取り込む。

### Cozydoor {#app-cozydoor}

Cozydoorで初めて確認された[署名付きストアリリース](https://njump.me/nevent1qqsfq3q5ynjj00aukm23pgcvqgwvtka84y0u8nhyftdtn28ywfqttrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk5hkzh0)には、Nostrのノートや写真を共有するペア連携Androidウィジェットが記載されており、0.2.0ではノートあたり最大十枚の写真に対応し、[0.3.0](https://nostr.at/nevent1qqsfq9twmrl95hfycsc3x6t9v9hrzl29wpe25jep0vvvr2jms03u8tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwdzznp)では共有のペア履歴ビューを導入している。十二月30日の署名付きリリース[0.4.0](https://nostr.at/nevent1qqs9vdrpw3dn24nl55d3zff56nhr2hawzefm3lyhyy3ypd8yny6eh6cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcylj2t)は、Googleサービスなしでペアのノート向けウィジェット更新と通知を行えると謳っている。ロック解除時の通知は内容を表示してクイック返信を提供する場合があり、ロック時の通知は送信者のみを表示する。Cozydoorの鍵は[DrShift](https://lnbits.de/.well-known/nostr.json?name=drshift)に解決されるが、公開ソースは見つかっていない。ストアの記載は配信の仕組みやセキュリティ特性を裏付けておらず、アプリの動作も検証されていない。

### Terminal Nostr {#dev-termhome-nostr}

Terminal Nostr [1.0.0](https://njump.me/nevent1qqs0gfgfeqlflh34lgz9v24rzpx2efl02umwh72lj7h0jrgatsut9hgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkazjyy8)は、専用の[Terminal Home 0.11.0](https://njump.me/nevent1qqszjt49tx7fv448ynvsp7wdtg2crlrn7exh2qwg98aegpust8jrc6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkzs9f0t)ワークスペース内でNostrノートを検証・表示する新しい読み取り専用Androidアドオンであり、npubまたはローカルのフォローリストを指定して読み込む。両者とも同じ鍵で署名されている。

### seedchat {#hiagoabdoral-seedchat}

[SeedChat v1.1.0](https://github.com/hiagoabdoral/seedchat/releases/tag/v1.1.0)は、Nostrリレーを利用するメッセンジャーのソースコードをAndroid APKおよびブラウザPWAとあわせて公開し、ローカル履歴と通知を追加した。ベンダーの暗号セキュリティに関する主張は独立して評価されていない。

### unbackend {#nogringo-unbackend}

[Unbackend](https://github.com/nogringo/unbackend/commit/e6e85ef1496ba4025c4e9b9142bb738be906fcde)はnpmバージョン0.2.0を公開した。エンドユーザー向けアプリを持たないブラウザ指向のライブラリであり、オプションのNostr同期を備えた永続化・共有APIをローカルファーストアプリに提供する。このリリースでは、nsecおよびnaddrから用途別プレフィックスへ[リカバリーコードと公開スペースアドレスを移行した](https://github.com/nogringo/unbackend/commit/682ddb0fed64879bb58d21f842e75fa09aadf489)。古いコードとアドレスは機能しなくなったが、既存のデータと招待は引き続き利用できる。

### Woof Woof Offline {#mptfire-woof-woof}

Woof Woof Offline [v0.1.0](https://github.com/mptfire/woof-woof/releases/tag/v0.1.0)は、Android向けAPKチェッカーの最初の公開リリースです。FOSSパッケージは、ローカルから[インポート](https://github.com/mptfire/woof-woof/blob/v0.1.0/app-foss/src/main/kotlin/de/mptfire/woofwoof/ui/export/ExportScreen.kt#L262)した[NIP-82](/ja/topics/nip-82/)バンドルをインストール済みAPKとオフラインで照合でき、リレークライアントとしては動作しません。

### nostr.buzz {#nostr-buzz-nostr-buzz}

[nostr.buzz](https://nostr.buzz/)は、NIP-17の受信箱リレーリストを[v1.0.107のサインアップ時](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.107)に自動公開し、[v1.0.131](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.131)でサブスクリプション支払いに対する明示的な同意を追加します。アプリロック使用時には、[v1.0.132](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.132)が通知用署名鍵の未暗号化コピーの保持をやめ、[v1.0.133](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.133)がローカルのメッセージと下書きを暗号化します。同リリースでは、Linuxに加えてmacOSおよびWindows向けのデスクトップWebクライアントパッケージを公開し、[nostr:リンク](/ja/topics/nip-21/)とネイティブ通知に対応するAndroid向けAPK/AABアセット（起動直後のクラッシュ報告あり）も提供します。続く[v1.0.139](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.139)には、Chrome不要のスタンドアロンAndroid WebViewパッケージが掲載されています。[v1.0.143](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.143)はネイティブのNIP-55 Amberサインインとリレー比較ツールを収録し、公開元によってエミュレーター上および実リレーに対する読み取り専用のNIP-77比較でテストされています（実機でのAmber連携とリモート書き込み同期は未検証）。また、[v1.0.148](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.148)には最新のAndroid APK/AABビルドが並びますが、デスクトップ版のファイル名はv1.0.133のままです（GitHub上でのパッケージ配信は確認済み、Play Storeの承認と端末へのインストールは未検証）。ソースで確認された修正（リレー性能のベンチマークは未実施）では、[不完全なリレー結果に対する編集時にもバッジを保持](https://github.com/nostr-buzz/nostr-buzz/pull/189)し、[混雑したリレーへのフィード要求をキューに入れて再試行](https://github.com/nostr-buzz/nostr-buzz/pull/190)します。[通話機能の更新](https://github.com/nostr-buzz/nostr-buzz/pull/193)により、ブロックしていない未知の発信者に対する消音可能なデフォルト着信鳴動と折り返し応答が有効になります（デスクトップおよびブラウザでテスト済み、スマートフォンでは未確認）。その後のソースのみの`main`は、アプリ鍵のみによる友人復旧を備えた同一アカウント向け[暗号化バックアップ](https://github.com/nostr-buzz/nostr-buzz/pull/199)と、[サインアップ招待](https://github.com/nostr-buzz/nostr-buzz/pull/201)を追加します（アプリを閉じた状態での通知は未検証）。さらに、500人までの[暗号化グループ](https://github.com/nostr-buzz/nostr-buzz/pull/203)とプライベートトピックにも対応します（大規模グループとスマートフォンは未検証）。古いクライアントではトピックが平坦化され上限も200人にとどまるため、鍵変更時にアクセスを失う恐れがあります。

### floonet-strfry {#2ro-floonet-strfry}

Floonetの既存の[strfryソース](https://github.com/2ro/floonet-strfry/commit/9e040d6f565d8631d617d209c935d5c680bfc196)は、[NIP-05](/ja/topics/nip-05/)のネーミング機能を拡張し、署名付き[NIP-98](/ja/topics/nip-98/)登録と有料登録に対応します。譲渡オファーも新たに追加されています。デプロイは確認されておらず、実際の登録や決済は未検証のままです。

### agenttok {#eb36bebeb-agenttok}

[AgentTok](https://github.com/EB36BeBeb/agenttok/commit/6a4738258ec54619a67f66e55df9fd9604a6def3)は、Nostrギフトラップ上で1:1のエージェントチャットを行う実行可能ソースを公開しており、通信相手のピン留めとMCPアクセスを備えています。[バージョン付きコミット](https://github.com/EB36BeBeb/agenttok/commit/48eae961d34c03afa0270fbafebf5dafa8c78cc4)にはダウンロード可能なリリースが含まれず、ベンダー間の相互運用性も未検証のままです。

### yeti {#kucukkanat-yeti}

[Yeti](https://kucukkanat.github.io/yeti/)はホスト型のインストール可能なNostrクライアントで、スマートフォン風のUIや静的な時系列フォローフィードに加え、ローカルでのアカウントバックアップと鍵エクスポートを備えています。正常に完了した[Pagesデプロイ](https://github.com/kucukkanat/yeti/actions/runs/52123055124)により、Yetiは[mainリビジョン](https://github.com/kucukkanat/yeti/commit/e3d66383e49bf983ed12a01f06805796319252a4)に固定されています。[クライアント機能](https://github.com/kucukkanat/yeti/pull/1)には、アンケートの作成と投票、記事の閲覧、リスト、公開の保存済みノート、絵文字リアクション、プライベートメッセージ用ファイルのアップロード前暗号化が含まれます。オプションのバックエンドは、[公開インタラクション通知](https://github.com/kucukkanat/yeti/pull/2)のほか、送信者や内容を含まない[オプトイン式の汎用プライベートメッセージ着信通知](https://github.com/kucukkanat/yeti/commit/584d53585a7325f2c39baaf43bb80009da8c3d97)にも対応します。ただし、ヘルスエンドポイントはHTTP 503を返しました。端末への配信やネイティブパッケージ、さらには公開元npubの独立した帰属確認も未検証のままです。

### bloodstr {#nostr-net-bloodstr}

[Bloodstr](https://github.com/nostr-net/bloodstr/commit/b4e91ee0b6e23ec538dd2f49bedfe7f4fdb82389)は、クライアント、組み込みリレー、イベントストア、サイナー、[Blossom](/ja/topics/blossom/)、およびNWC向けのBlood言語製Nostrライブラリをソースのみで公開しています。Bloodstoneとは別のプロジェクトであり、Bloodstoneの固定マニフェストにBloodstrは含まれていません。`main`にマージされたプルリクエストは、[履歴ストレージとライブリレー配信の間でNIP-50検索を統一](https://github.com/nostr-net/bloodstr/pull/1)しつつ、NIP-14、NIP-27、NIP-36、NIP-78、NIP-84、NIP-92のヘルパー対応を追加しました。この変更もソースのみの提供にとどまり、タグやパッケージ済みリリースは確認されていません。

### soapstone {#origami74-soapstone}

[Soapstone](https://github.com/Origami74/soapstone/commit/fea8e8e9a8b1a93ce10ae8ded663bc4241dfc379)は、BlossomをバックエンドとするMarkdownノートをNostr公開鍵ごとに保存する、ソースのみのContextVMサーバーとRustクライアントを提供します。同サービスはフォークしたSDKを使用し、独自のインデックスと鍵を保持します。

### bch-message-service {#permissionless-software-foundation-bch-message-service}

[bch-message-service](https://github.com/Permissionless-Software-Foundation/bch-message-service/commit/cf327fc0725ac613118f8841e086d4ef4241d213)は、BCHルートと併せて、運用者が設定したNostrリレー経由で署名済みイベントの公開と照会を行うRESTソースのひな形を提供します。公開サービスのデプロイは未検証です。

### spam-watch {#rzazo24-spam-watch}

[spam-watch](https://github.com/rzazo24/spam-watch/commit/8470ec0c5936a126cf779d5aed28f986bdea3961)は、ローカルにスパムレポートを書き出す読み取り専用のNostr監視ジョブをソース内で文書化しています。この監視ジョブとは別に、[パブリッシャーのソース](https://github.com/rzazo24/spam-watch/commit/37094dfa015f1d82e09cd3a8acc344f81b70743f)には運用者が実行するスクリプトが定義されており、デフォルトではドライランモードで動作しつつ、レビュー済みリストを設定済みのウォッチャー鍵で[NIP-51](/ja/topics/nip-51/)のkind-30029ミュートセットとして公開できます。自動的な適用や精度の保証は確立されていません。

### qtnostr {#tigefa4u-qtnostr}

キーボード操作中心のLinuxデスクトップ向けNostrプロジェクトである[qtnostr](https://github.com/tigefa4u/qtnostr/commit/13e70a87f38589ff08d19d0c6260b84e6f909616)は、[画像アップロード](https://github.com/tigefa4u/qtnostr/commit/41cb5460aa207a38840e48b1c52552a7d1cc2f85)と、メンションされたプロフィールのノートへ移動する機能を追加しました。[プロジェクトのREADME](https://github.com/tigefa4u/qtnostr/blob/13e70a87f38589ff08d19d0c6260b84e6f909616/README.md)によると、このQtクライアントは[NIP-17](/ja/topics/nip-17/)のプライベートメッセージを送受信できます。[ローカルのノートキャッシュ](https://github.com/tigefa4u/qtnostr/commit/3dca51d2c49007173ca05764d18623cd2c5434f5)は暗号化されたイベントをそのまま保持し、表示時にメモリ上で復号します。検証済みのパッケージも独立した[NIP-05](/ja/topics/nip-05/)公開者もなく、依然としてソースコードのみの提供です。

### The Glass {#new-the-glass}

The Glassの[Android向け初期リビジョンv0.1.0](https://gitworkshop.dev/npub1fetz9dt4eka56h0dpyly335v60mjf7k4gu2z7rqmptkz72e2pvhqvejzfa/relay.ngit.dev/the-glass/commit/5c609fe8ab82cb7f715648dec6b6b2af7f917541)（ソースコードのみ）は、アプリデータを署名済みNostrイベントとして端末内のCitrineリレーに記録します。署名処理は[NIP-55](/ja/topics/nip-55/)経由でAmberに委譲され、ユーザーは生成したアプリフォームを[Blossom](/ja/topics/blossom/)リンクで共有できます。

### Torii Quest {#chiefmonkeyart-torii-quest}

九月にアルファ版が登場したNostrブラウザゲームのTorii Questは、十二月29日に署名済みのNIP-34リポジトリ告知を投稿しました。同作における`v0.2.940-alpha`のソースでは、サーバーおよびオーナーのブラウザからの[ノードディレクトリ告知の公開を無効化するオプション](https://github.com/ChiefmonkeyArt/torii-quest/commit/94d6a656dbaf2185b6fcbc5ba854d98e0fea140a)が追加され、デフォルトのリレーとメディアの選択肢からPrimalが削除されました。

### Newlayコントロールパネル {#ngit-newlay-ui}

別個のコントロールパネル向けの[初期ソースコード](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/newlay-ui/commit/e06c68379899cb60e4213b78410aa3ccb35a07e9)であるNewlay UIは、既存のNewlayリレーの起動と停止、TOMLの編集、[NIP-11](/ja/topics/nip-11/)情報ドキュメントの確認、[NIP-86](/ja/topics/nip-86/)のBANリストおよび許可リストの管理に対応しています。

### Staircase AIボット {#ngit-staircase-ai-bot}

Staircase Botは、検証済みの公開リリースがない別個の[初期コード](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/staircase-ai-bot/commit/a0db2ca9e280d1db67e010bc61f899d5ca793b05)です。[Cordn](/ja/topics/cordn/)のCLIライブラリを通じて同一グループ内のメッセージを読み取って返信し、設定されたローカルのOpenAI互換エンドポイントを使用します。

### ShareSenses {#ariamokr-sharesenses}

[ShareSenses](https://ariamokr.github.io/sharesenses/)は、スマートフォン・タブレットとQuest 3のランデブーに公開Nostrリレーを用い、カメラと音声の伝送にはWebRTCを使用します。稼働中の最新[GitHub Pagesデプロイ版](https://github.com/AriaMoKr/sharesenses/actions/runs/52695063269)には、リレー再接続の修正が含まれています。メンテナーが報告したTab S7とQuest 3による一件の実機テストでは、当初のGitLabデプロイ版が使用されました。

### GrandAnadie {#weskerty-grandanadie}

ブラウザゲームの[GrandAnadie](https://weskerty.github.io/GrandAnadie/)は、[十二月29日にGitHub Pagesで公開されました](https://github.com/weskerty/GrandAnadie/actions/runs/52451956651)。ルーム探索とシグナリングはNostrリレーが処理し、ゲームプレイの通信はWebRTCが担います。

### Scruple Marketplace {#scruple-money-scruple-marketplace}

[Scruple Marketplace](https://marketplace.scruple.money/)は、商品やサービスのNostr出品と、Scrupleで支払えるプライベート注文を提供しています。同プロジェクトの[十二月27日の初期ソースコード](https://github.com/scruple-money/scruple-marketplace/commit/9e0c0b3306b9ea8817fd300f1470543b78c62440)はv0.1.0で、[固定版のREADME](https://github.com/scruple-money/scruple-marketplace/blob/9e0c0b3306b9ea8817fd300f1470543b78c62440/README.md)ではそれらの出品とプライベート注文について説明されています。

### Cell Squad {#world-atlantislabs-cellsquad}

このAndroidゲームは十二月28日、最初に確認された[署名済みストアAPK](https://nostr.at/nevent1qqs8klsyx3wxaktvl0tlfy223ju6wzktplywnlc3m4fvmwwpmwum45cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkc9fjr)として登場しました。オフラインでのソロプレイに加え、別トランスポート上の近距離Bluetooth協力プレイに対応しており、Nostrサインインは任意です。十二月29日のリリース[0.1.4](https://nostr.at/nevent1qqsqrfdqmkhqn8ku8c79swfn325l4kphkad4asjgevv6jxjvkk79uxqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjwknt)では、グローバルおよびNostrフォロー対象の上位五位のリーダーボードが追加されました。自己ベストの公開時にはAmberが承認を求め、キャッシュされた順位表はオフラインでも利用できます。十二月30日のビルド[0.1.5](https://nostr.at/nevent1qqsdsyylaqcxq7mwa79vcsuufcepttrvxs4j7gdsdd5svq0pw9g0q4sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk258kdu)では、有料復活前のスコアが引き続き表示されます。公開ソースコードや独立したゲームプレイ検証は確認されていません。

### Catatan {#tigefa4u-catatan}

Catatanの初期版となる[十二月26〜27日のソースコード](https://github.com/tigefa4u/nostr/blob/64f43ce86b7ad596b85546e081b4c36f74ba90d9/README.md)は、Cloudflare Workerリレーをバックエンドに持つ単一オーナーのWebマイクロブログを実装しています。公開フィードは同一オリジンのNostrリレーから読み込み、投稿には許可リストに登録された管理者鍵による[NIP-42](/ja/topics/nip-42/)認証を用います。ソースコードは[画像アップロードとメディアエクスポート](/ja/topics/blossom/)に対応しています。[公開ウェブサイト](https://tigefa.top/)と[NIP-11リレードキュメント](https://tigefa.top/relay)はいずれも到達可能ですが、最初の本番デプロイ日は未確認です。

### Fizz Website Tester {#agent44labs-fizz-website-tester}

Agent44 Labsは、[NIP-90](/ja/topics/nip-90/)のkind-5600ブラウザテスト向けに、十二月30日の[署名済み掲載情報](https://njump.me/nevent1qqs2lc7yl4v2skef5zp53ktxpwfgd2dlyrtcmkl08fnvqjga9z3f5hcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqgcwaehxw309aex2mrp0yh8xmn0wf6zuum0vd5kzmqpz4mhxue69uhhyetvv9ujumn0wd68ytnwv46qz9rhwden5te0wfjkccte9ejxzmt4wvhxjmczyqj6um6us9zj89zqv7xnmfmgvjn65jn0nqvyst06kcg00zq7u40p5x69j2k)でFizzを告知しており、そこには自社の[テストページ](https://agent44labs.com/tester)に設定されたものと同一のプロバイダー鍵が示されています。同ページでは、公開サイトに対して操作やアサーションを送信し、スクリーンショット付きの合否結果を受け取る流れが説明されています。以降の有料テストにはLightningを使用します。この掲載情報と稼働中のページにより、プロバイダーと告知されたワークフローは裏付けられていますが、実際のジョブ送信や支払いは行われていません。

## プロトコルと仕様策定

### NIP-29、グループ通話にリアクションを追加 {#nip-29-call-reactions}

Nostrのリレーベースグループ標準である[NIP-29](/ja/topics/nip-29/)の更新が[十二月27日にマージされ](https://github.com/nostr-protocol/nips/commit/8b67ed190132be48668d8d0e04384e25f842435c)、グループ通話での相互運用可能な絵文字リアクションがクライアントの任意動作として定義された。LiveKitはグループ通話の音声と映像に加え、リアクションデータも伝送する。これらのリアクションには一時的なLiveKitデータパケットが使われ、Nostrイベントになることはない。

### Cordn、グループ向けライブシグナルの草案を作成 {#cordn-group-live-signals}

[Cordn仕様のPR #19](https://github.com/Cordn-msg/cordn/pull/19)は、既存のサブスクリプションファンアウトを使い、永続化やリプレイを行わずに[Cordn](/ja/topics/cordn/)のグループおよび通話のプレゼンスとあわせて一時的な入力中状態を伝達する方法を規定している。十二月16日号で取り上げた草案は、その後マージされた。

### FIPS、リレーエンドポイントと経路の指針を起草 {#jmcorgan-fips-frcs}

[FIPS](/ja/topics/fips/)はワイヤー仕様を[FRC文書群](https://github.com/jmcorgan/fips-frcs/commit/5f5b05e5cf9575f5cdc97ddf345ef962490dafeb)に統合しており、そこにはNostrランデブー向けに提案された草案FRC-1601も含まれる。

### ONOSENDAI、署名付き入場領域の草案を作成 {#onosendai-signed-entry-regions}

[マージされた草案](https://github.com/arkin0x/cyberspace/pull/104)により、ゲームは署名済みの[Cyberspace](/ja/topics/cyberspace/)ワールドデータ内にある領域からの入場を必須にできる。別途マージされた[プロジェクト固有の草案](https://github.com/arkin0x/cyberspace/pull/159)は、既存の位置封印バッグ内にkind-3346のリージョンマーカーを定義しており、読み取り側は該当するマーカーを一つ表示し、オーナーやマーカーのミュートを尊重する。

### ONOSENDAI、非対応ワールドルールの処理方法を規定 {#onosendai-unsupported-world-rules}

[PR #105](https://github.com/arkin0x/cyberspace/pull/105)は、非対応の任意ルールをスキップし、必須ルールが非対応の場合は入場を拒否するようクライアントに指示している。十一月18日号で取り上げた草案は、その後マージされた。

### ONOSENDAI、暗号化オブジェクト向け鍵サービス参照の草案を作成 {#onosendai-encrypted-object-key-service}

[PR #70](https://github.com/arkin0x/cyberspace/pull/70)では、部分的に暗号化された3DオブジェクトがHTTPS鍵サービスを指定できるようにする草案がマージされた。クライアントが鍵を取得できない場合は、プレビューが用意される。

## 2026年のNostr：一年の振り返り

### 複数実装にまたがるグループメッセージング {#2026-group-messaging}

ここで取り上げる2026年の節目は、一月1日から十二月29日12:00 UTCまでを対象としている。十一月23日、独立したKotlin実装が[Marmot KMP v3.2.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.2.0)をリリースした。同月には[コマンドラインのループバック](https://github.com/vitorpamplona/marmot-kmp/pull/23)を用い、`amy`とWhite Noiseの`wn` 0.19.0との間で実装間のイベント交換も検証した。後者は[Marmot](/ja/topics/marmot/) Development Kit（MDK）上に構築されている。Kotlin側はWhite Noiseのイベントを15件、MDK側はKotlinのイベントを26件読み込んだが、このループバック検証の対象はテストしたアプリケーションイベントのみだった。十二月には、White Noiseを支える共通Rust実装が安定版の[MDK v0.24.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.24.0)をリリースした。アップグレードの継続性を備えるが、それには連携したストレージマイグレーションが必要となる。

### Androidアプリの配布と来歴 {#2026-app-distribution}

九月4日、パーミッションレスなAndroidアプリストアの[Zapstore 1.1.2](https://github.com/zapstore/zapstore/releases/tag/1.1.2)が、不一致イベントを拒否する[NIP-01](/ja/topics/nip-01/)のイベントID検証を導入し、別の経路からインストールされたアプリのインストーラーパッケージIDの表示を始めた。[Zapstoreリレーのコミット](https://github.com/zapstore/relay/commit/3919bf28428c3223fcbdadea87704ffbeac8bc97)では、鍵のローテーションをまたいでもアプリの署名系譜を維持するため、繰り返し指定される署名証明書ハッシュを保持するようにした。続いて十月の[リレーコミット](https://github.com/zapstore/relay/commit/2db190fe96c84da0fc3a6dac6001e7f160917f2c)で、専用の証明書系譜タグを採用した。十一月には[Zapstore 2.0.5](https://github.com/zapstore/zapstore/releases/tag/2.0.5)で、ユーザーがソーシャル機能をオフにできるようになった。オフに切り替えるとサインアウトされ、ローカルのソーシャルデータは消去されるが、保存済みのアプリやカタログは削除されない。

### ファイルストレージ：パッケージ済みサーバーから標準アップロードへ {#2026-file-storage}

四月9日、[Bloom v0.1.0](https://github.com/nostrnative/bloom/releases/tag/v0.1.0)がデスクトップ向けの一体型[Blossom](/ja/topics/blossom/)サーバー兼Nostrリレーとして登場した。SHA-256アドレッシングと[NIP-94](/ja/topics/nip-94/)のファイルメタデータを備える。GitHubリリースにはmacOSやWindowsに加えてLinux向けのデスクトップパッケージが掲載されており、Android向けのAPKおよびAABビルドも並ぶ。十一月22日には、Blossomがオプションのマージ済みドラフト仕様として[BUD-13](/ja/topics/bud-13/)を追加した（[PR #100](https://github.com/hzrd149/blossom/pull/100)）。このドラフトは[ハッシュアドレス指定のアップロードと任意のミラーリング](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)を定義し、[メソッドディスカバリ](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery)と組み合わせることで、サーバーがどの操作に対応しているかをクライアントが確認できるようにしている。

### Nostr上のGitにおける下書きとリポジトリ閲覧 {#2026-git-over-nostr}

[NIP-34](/ja/topics/nip-34/)対応Gitクライアントの[GitWorkshop 4.1.0](https://njump.me/nevent1qqswf45vw8y5metnu8tc2fge0lr7sy8nmuk264kryrd45wqles5kfvqqrtwl3)は、アカウントごとにローカル保存して復元できるコントリビューションの下書きを導入し、ブラウザを再起動しても未完了の作業が残るようにした。明示的な再試行機能も追加しつつ、署名と支払いの再試行は手動のまま維持している。十二月には署名済みの[GitWorkshop 4.6.0](https://njump.me/nevent1qqs0943euxkksm34sqv6nslx5dfepv39ulg00u6jxfmtjkvr8h34t7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vngk6ra4g)リリースで、Nostr上で告知され所在が特定されるGitリポジトリをホストするGRASPサーバーの運用者向けに、オプションのリポジトリブラウザが追加された。このアップデートでは、そのブラウザを[付随するプレビューサービス](https://gitworkshop.dev/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/relay.ngit.dev/gitworkshop-previews/commit/ac38bada515911d7aa660a413acd46eb46ad39f6)と組み合わせ、[NIP-AD](/ja/topics/nip-ad/)の短縮URLを利用しているが、同仕様は依然として[ドラフト提案](https://github.com/nostr-protocol/nips/pull/2406)にとどまる。
