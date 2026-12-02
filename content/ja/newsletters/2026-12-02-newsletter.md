---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**今週のトピック：** [Satori Desktop](#letdown2491-satori-desktop) は下書きを1件ずつ個別の暗号化 event として同期するようになりました。[GRAIN](#0ceanslim-grain) は、複数フィルターを含む relay リクエストで、フィルターごとに個別の上限を適用します。[White Noise](#marmot-protocol-mdk) は CLI とデーモンにリモート署名を追加しました。

## トップストーリー

### Satori Desktop 0.15.0、下書きを暗号化された NIP-37 event として同期 {#letdown2491-satori-desktop}

11月29日にリリースされた Satori Desktop 0.15.0 は、下書きを1件ずつ個別の暗号化された [NIP-37](/ja/topics/nip-37/) event として同期します。同時に編集された場合は両方のバージョンを残し、安全に編集できない下書きは読み取り専用モードで開きます。アカウントに `kind 10013` のプライベート relay リストがある場合、Satori は下書きをそれらの relay にだけ送信します。また今回のリリースでは、空のコンポーザーから保存する処理を置き換えました。従来の処理では、下書きが読み込まれる前に消えてしまうおそれがありました。[Satori Desktop リリース](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4、REQ のフィルターごとに個別の上限を適用 {#0ceanslim-grain}

GRAIN が11月30日にリリースした 0.8.4 は、複数フィルターを含む `REQ` について、フィルターごとに個別の [NIP-01](/ja/topics/nip-01/) `limit` を `max_limit` まで適用します。0.8.3 では検索上限がフィルター間で共有されていたため、後ろのフィルターに結果が回らないことがありましたが、この変更で修正されました。replaceable または addressable な event がより新しいものに置き換えられている場合、relay は `duplicate:` を理由に付けて `OK` `false` を返すようになりました。削除された event は引き続きブロックされます。さらに GRAIN は、接続への書き込みをまとめて処理し、ライブサブスクリプションに作成者・kind・tag 別のインデックスを付けるようになりました（[GRAIN 0.8.4 リリース](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)）。

### Bitchat、NIP-17 DM に対応し、メッシュのハンドオフを修正 {#permissionlesstech-bitchat}

11月30日にリリースされた Apple プラットフォーム向けの [Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) は、標準の [NIP-17](/ja/topics/nip-17/) ダイレクトメッセージを送信し、リンク済みのデバイス向けに送信者自身のコピーを残します。12月1日に続いた[バージョン 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) では、Bluetooth Low Energy から Nostr への DM の引き継ぎと、relay へのファンアウトに関する不具合が修正されました。12月2日の[ソース修正](https://github.com/permissionlesstech/bitchat/pull/2149)では、Primal のサーバーに拒否された暗号化アップロードを受け付けるデフォルトの [Blossom](/ja/topics/blossom/) サーバーへ、フォールバックするようになりました。なお、カスタムサーバーを設定している場合は、引き続きそのサーバーだけが使われます。

### Rust Nostr Dev Kit、4件のセキュリティ修正をリリース {#nostrdevkit-nostr}

Rust Nostr Dev Kit は11月28日に修正版のクレートを公開しました。アプリケーションを更新すると、4件のセキュリティ修正が適用されます。`nostr` 0.45.8 は NIP-05 の名前とドメインの検証を厳しくしました（[NIP-05 検証アドバイザリ](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)）。`nostr-sdk` 0.45.7 は、組み込み relay 上のギフトラップされた DM について、NIP-42 のアクセス制御を必ず適用するようになりました（[組み込み relay アクセスアドバイザリ](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)）。`nostr-connect` 0.45.4 は、NIP-46 のレスポンスをペアリング済みの署名者に紐付けます（[NIP-46 レスポンス紐付けアドバイザリ](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)）。Compass #50 で取り上げた 0.45.2 リリースに続き、`nostr-browser-signer-proxy` 0.45.3 ではトークンの扱いが修正され、ホストとオリジンの検証も追加されました（[ブラウザ署名者プロキシアドバイザリ](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)）。

### White Noise の CLI とデーモンが NIP-46 リモート署名に対応 {#marmot-protocol-mdk}

12月1日の[安定版 MDK 0.20.0 ソースリリース](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0)で、`wn` コマンドラインクライアントと `wnd` デーモンに [NIP-46](/ja/topics/nip-46/) リモートアカウントが追加されました（[マージされた実装](https://github.com/marmot-protocol/mdk/pull/3816)）。`wn` は、ユーザーの秘密鍵をインポートしなくても、承認済みのリモート署名者を使えます。`wnd` は、保存済みの各リモートアカウントを再起動後にそれぞれ個別に再開します。Apple 向けの XCFramework には、静的ライブラリのスライスが含まれるようになりました。[MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) を更新する Apple アプリでは、SDK のプライバシー宣言をビルドに残すために、対応する Swift ラッパーとプライバシーファイルも必要です。

## タグ付きリリース

### Nostream 3.17、オプトイン方式の NIP-43 メンバーシップリストを公開 {#cameri-nostream}

11月28日にリリースされた Nostream 3.17.0 は、オプトイン方式の [NIP-43](/ja/topics/nip-43/) メンバーシップリストを追加しました。署名済みの `kind 13534` event は、参加・退出・承認された消去（vanish）リクエストがあるたびに更新され、最大 10,000 件のエントリーを保持します。[NIP-70](/ja/topics/nip-70/) の保護 tag によって投稿は制限されますが、読み手はリストに載っている鍵を見ることができます。バージョン 3.17.1 では、更新用のインボイスが作成されても、加入状態と消去状態が保持されるようになりました。[メンバーシップリストの実装](https://github.com/cameri/nostream/pull/1199)、[3.17.1 リリース](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### Amber 7.0.0-pre6 プレリリース、デスクトップの承認リクエストをアプリごとにまとめて表示 {#greenart7c3-amber}

Android とデスクトップ向けの署名アプリ Amber は、11月27日にプレリリース 7.0.0-pre6 を公開しました。[relay ごとの共有サブスクリプションの修正](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber)を含む初めての公開ビルドです。デスクトップでは、承認リクエストがアプリとメソッドごとにまとめて届くようになりました。ユーザーは、リクエストを1件ずつ判断することも、セクション全体をまとめて判断することもできます。`amber switch-relays` コマンドは、署名アプリから返された relay を、ペアリング済みの CLI プロファイルに保存します。このプレリリースでは、Android とデスクトップで再接続が多すぎる問題や、Tor クライアントが残り続ける問題も修正されています。[Amber プレリリースノート](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7、再接続後に NIP-46 リクエストを再試行 {#mptfire-wisp}

Wisp の Android 向けフォークである Fire Wisp は、12月1日に 1.3.7 をリリースしました。再接続すると処理中だった [NIP-46](/ja/topics/nip-46/) リクエストを再試行し、サブスクリプションの競合状態も修正されています。さらに、タイムアウトを Tor に合わせて調整し、署名者のエラーをアプリの操作画面の中で表示するようになりました。フィードと DM のリンクプレビューはデフォルトでオフになり、Tor モードでオンにした場合は Tor に対応した方法で取得します。公開 [Blossom](/ja/topics/blossom/) サーバーへの自動フォールバックは廃止されたため、アップロード時には設定したサーバーのエラーがそのまま表示されます（[Fire Wisp 1.3.7 リリースノート](https://github.com/mptfire/wisp/releases/tag/v1.3.7)による）。

### Sidecar 1.19.4、ブラウザのタブで開いているノートに返信可能に {#dmnyc-sidecar}

Sidecar のブラウザ拡張機能は、11月30日の[バージョン 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3) で、Profile タブに公開ミュートと非公開ミュートの一覧を追加しました。12月2日にリリースされた[バージョン 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4) では、Web クライアントのタブで開いているノートに返信でき、その際 [NIP-10](/ja/topics/nip-10/) の root tag と reply tag が自動で入力されます。コンポーザーでは、書きかけのテキストを消さずにアカウントを切り替えられます。また **Check my note** を使うと、公開したノートがどの書き込み relay にあるかを確認できます。送信する event の参照には、relay ヒントと参照先の作者の pubkey を含められるようになりました。

### Flotilla 1.16.0、ソーシャルフィードを拡張 {#coracle-social-flotilla}

Flotilla は Nostr のスペースとチャット向けのクライアントで、11月26日にバージョン 1.16.0 がリリースされました。ソーシャルフィードには、フォロー中のアカウントがいいね、リポスト、zap した投稿も表示できるようになりました。プロフィールページにはユーザーがスペースに投稿した内容も表示され、ノートのリンクからスレッド全体を開けます。また、短いページでもルームの履歴が消えなくなりました（[Flotilla 1.16.0 リリースノート](https://github.com/coracle-social/flotilla/releases/tag/1.16.0)による）。

### Citrine 3.3.5、Android でのバックグラウンド動作を削減 {#greenart7c3-citrine}

Android 向けのパーソナル relay である Citrine は、11月27日に 3.3.5 をリリースしました。WebSocket の keepalive 間隔を 5 秒から 60 秒に延ばしています。同梱の Tor クライアントは、アイドル状態の回路を事前に構築しなくなり、パディングを減らし、relay と一緒に終了するようになりました。このリリースでは、ログのバッチ処理や、メンテナンス処理の実行頻度の削減も行われています。[Citrine 3.3.5 リリースノート](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0、再起動後も統計とディレクトリのスナップショットを保持 {#hzrd149-nsite-gateway}

11月27日にリリースされた nsite Gateway 3.8.0 は、サイトと作成者の統計を SQLite に保存します。保存先は、使い捨ての relay キャッシュとは別です。また、最後のディレクトリスナップショットも保存するので、再起動後に relay を同期している間もディレクトリページを読み込めます。`/health` エンドポイントは件数を返すようになり、`STATS_PATH` で永続データの保存先を設定できます。[nsite Gateway 3.8.0 リリースノート](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0)によると、マイグレーション後にダウングレードすると、カウンター履歴はゼロからやり直しになります。

### Hashtree の TypeScript アダプター、relay と並行して署名済み event アーカイブを読み取り {#mmalmi-hashtree}

11月30日にリリースされた [Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3) では、Git リモートヘルパーが Blossom の読み取りと ref の公開をまとめて処理するようになりました。標準的な Blossom サーバーでは、個別のリクエストにフォールバックします。12月2日の TypeScript ランタイムの [0.5.57 リリース](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57)では、公開クエリとサブスクリプションが、通常の Nostr フィルターを使って、relay と並行して署名済みのデフォルト Hashtree event アーカイブを読み取れるようになりました。[0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) では、最も遅い relay を待たずに、アーカイブの署名済みインデックスルートの探索を完了できます。

### White Noise デスクトップ、デフォルトの消えるメッセージタイマーとメッセージ再送を追加 {#marmot-protocol-whitenoise-linux}

11月27日の White Noise Linux デスクトップリリースでは、新しいチャットに使うデフォルトの消えるメッセージタイマーを設定できるようになり、送信に失敗したメッセージも再送できるようになりました。返信で投票やステッカーを引用することもできます。11月26日の安定版ビルドでは、ローカルで把握している連絡先のメモと写真、そして会話ごとの relay の詳細が追加されました。[v2026.11.27-build.2 リリース](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2)と[v2026.11.26-build.1 リリース](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1)に記載されているとおり、これらのビルドが対象とするのは Linux デスクトップアプリです。このアプリはモバイルクライアントとは別に配布されています。

### Nostr Navigator 0.48.7、White Noise Companion パネルのプロトタイプを提供 {#imattau-ncc-browser}

11月29日にリリースされた Nostr Navigator 0.48.7 では、White Noise Companion 拡張機能を通じて、インストールできる Marmot チャットのプロトタイプが追加されました。バージョン 0.44.4 では、会話は別アプリである White Noise に引き渡されていました。メンテナーは、隔離されたエミュレーター上で、White Noise Android とのグループ招待と1回の引用のやり取りを記録しています。インストールは、設定の「拡張機能」から行えます。マルチデバイスのペアリング、ロスターと履歴の同期は、引き続きプロトタイプの対象外です。[デスクトップリリース](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7)、[エミュレーターテスト](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb)、[残る制限事項](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0、WebAssembly ランタイムをブラウザワーカーへ移動 {#qntx-marmot}

qntx の Marmot ライブラリのバージョン 0.6.0 が11月30日にリリースされました。WebAssembly ランタイムを UI スレッドからブラウザワーカーへ移し、型付きのグループモデレーションを追加しています。その前の 0.5.0 リリースで、添付ファイルをバイナリデータとしてランタイムに渡す処理はすでに始まっていました。[ライブラリのリリース](https://github.com/qntx/marmot/releases/tag/v0.6.0)、[ブラウザワーカーの実装](https://github.com/qntx/marmot/pull/72)

### Quartz、ステージング済みの signer ペイロードを承認処理へ引き継ぎ {#vitorpamplona-quartz}

Kotlin ライブラリの Quartz 2.32.0 が11月28日にリリースされ、NIP-34 Git クライアントがマルチプラットフォームの各ターゲットに対応しました（[Quartz v2.32.0 リリース](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)）。11月30日にリリースされた 2.33.0 では、Android の NIP-55 リクエストの大きなペイロードがすでにステージングされている場合、その参照をバックグラウンドリクエストから、対応する signer での対話的な承認へ引き継げるようになりました。これにより、signer は同じデータを再び転送せずに済みます（[Quartz v2.33.0 リリース](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0)、[signer ペイロード引き継ぎのプルリクエスト](https://github.com/vitorpamplona/quartz/pull/172)）。

### Applesauce、relay 認証のスコープを同期ごとに設定 {#hzrd149-applesauce}

TypeScript ツールキットの Applesauce は、11月30日に npm で新しいリリースを公開しました。`applesauce-relay` 7.2.0 は、受け入れられた relay 認証のアイデンティティを操作をまたいで保持し、同期ごとに個別の認証バジェットを割り当てます。また、保護された relay 向けに別の `receiveFilter` を追加しています。`applesauce-extra` 7.4.1 は、gift-wrap と従来型 DM の履歴を取得するとき、呼び出し側が指定したセレクターを保持します。これらの変更の目的は、不要なアイデンティティのチャレンジを避け、取得した履歴に無関係な event が入り込まないようにすることです（[relay 認証スコープのコミット](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb)、[npm の applesauce-relay 7.2.0](https://registry.npmjs.org/applesauce-relay/7.2.0)）。

### Pollerama、署名付きの対局結果を持つチェスを追加 {#formstr-hq-nostr-polls}

11月29日にリリースされた Pollerama 2.5.0 では、チェスが追加されました。ローカルでも Nostr 経由でも対局でき、結果には署名が付きます。Elo レーティングはクライアントが計算します。検証者は、署名済みの結果1つから盤面を再現して、チェックメイトやルールに基づく引き分けを確認できます。投了と合意による引き分けには、両プレイヤーの署名が必要です。非公開の招待リンクには、指し手を暗号化する鍵を含めることができます。レーティング対象の結果を投稿するとその鍵が公開されるため、他の人も対局を再現できます（[Pollerama v2.5.0 リリース](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)）。

### Satori Android 1.4.0、支払いを確認し、メディアの自動読み込みを制限 {#letdown2491-satori-android}

12月2日にリリースされた [Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0) では、Follows がデフォルトになり、For You が削除されました。ローカルネットワークのアドレスや平文の HTTP から読み込まれる画像とプレビューはブロックされ、DM 内の画像はタップするまで読み込まれません。インボイスは支払う前に確認され、リポストと zap レシートは表示する前に確認されます。匿名モードでは、キューに入ったリクエストも含めて、アカウントの公開鍵が relay に渡りません。

### KithMoot デスクトップ、表示されない保存済みルームを診断 {#forgesworn-kithmoot}

12月2日の KithMoot デスクトップリリースでは、保存済みルームが表示されない問題に対処する機能が追加されました。[0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) では **Run diagnostics** が追加されました。[0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) では、空の Chats 画面からも、この機能でサインイン中のアカウントと保存済みルームのブックマークを確認できるようになりました。アカウントや signer へのアクセスが回復したら、**Retry room sync** で復旧したルームを元に戻せます。[0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) では、relay が空のブックマークレコードを返しても保存済みルームが読み込まれるようになりました。以前はこの状況で、誤解を招く signer の復号エラーが発生していました。

### Self-Sown 1.1.0、AndroidでのNostrサインインの選択肢を整理 {#shopstr-eng-self-sown}

[Self-SownのAndroid 1.1.0リリース](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0)では、販売者がメール、Google、Apple、Nostrをそれぞれ個別に選べるようになりました。Nostrを選ぶと、鍵のインポート、リモートサイナーへの接続、または新しい販売者鍵の作成から選択できます。[リリースのソース](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b)では、モバイル向けのOAuthハンドオフも追加されています。12月2日のリリースでは、署名済みのAPKとアプリバンドルがGitHubで提供されています。

### My Signet 0.33.0、リモートサイナーの復旧を改善 {#forgesworn-signet-app}

12月2日にリリースされた[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0)は、他のアプリからの[Nostr Connect](/ja/topics/nip-46/)リンクやQRコードを開けるようになりました。[署名済みのZapstoreリリースノート](https://zapstore.dev/apps/app.mysignet)によると、このアプリは、スマートフォンを認識しなくなったHeartwoodサイナーと、同じアイデンティティとローカルデータを保持したまま再ペアリングできます。また、ペアリングコードが拒否された理由も表示されるようになりました。

### ZephCore-BitChat、MeshCoreと近くのBitchatスマートフォンをブリッジ {#jooray-zephcore-bitchat}

11月26日にリリースされた[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat)は、Zephyrベースのブリッジ向けとしては初めての公開ファームウェアです。このブリッジを使うと、近くにあるBitchatスマートフォンがMeshCoreと#meshパブリックチャンネルのメッセージをやり取りできます。MeshCoreコンパニオンはUSBまたはUARTで、スマートフォンはBluetooth Low Energyで接続します。オプションのリージョンスコープ機能を使えば、ブリッジがこれらのメッセージを中継する範囲を制限できます。メンテナーによると、1台のHeltecデバイスでCLIとAndroidアプリを使ったエンドツーエンドの検証を済ませています。その他のターゲットについては、ビルドとホストテストによる確認を済ませています。

### nostr-status-lastfm、再生中の曲の取得元としてListenBrainzに対応 {#mattn-nostr-status-lastfm}

11月27日にリリースされた[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23)は、Last.fmに加え、[ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26)からも再生中の曲を取得できるようになりました。この小さなセルフホスト型ツールは、プレイヤーで再生中の曲をNostrの[kind 30315 ステータス event](/ja/topics/nip-38/)として公開します。この情報はダッシュボードやプロフィールのステータス表示に使えます。リリースでは、Linux、macOS、Windows向けのビルドが提供されています。

## 開発中

### few.chat、欠けているMLSグループ変更をピアが再送できるように {#941design-few-chat}

few.chatはブラウザで動くMarmotクライアントです。11月30日のソース変更により、通常のrelay履歴に元の署名済みMLSグループ変更が残っていない場合、ピアが双方で設定済みの共通relayを通じてその変更を送れるようになりました。この変更はまだリリースに含まれていません。送信側のピアは最大5件の遷移を保持し、要求側の開始時点の状態を必要とします。[復旧コミット](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2)と[プロジェクトのchangelog](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md)の記載によると、新しいグループプロファイルには互換性のあるクライアントが必要です。また、新しいプロファイルでグループに参加すると、ダウングレードは安全ではなくなります。既存のグループは以前のプロファイルを維持します。

### BitPolito Hub、Marmotによるオフィス在室状況とドアベルリクエストを追加 {#giancpl-bitpolito-app}

11月26日、BitPolito Hubのソースで、ネイティブAndroid向けのチーム連携アプリにMarmotKitが追加されました。これにより、オフィスの在室状況を共有したり、ドアベルリクエストを送ったりできます。オフィスにいるメンバーがリクエストに応答し、その後、到着したメンバーが入室を確認します。ブラウザプレビューでは、この流れをシミュレートできます。[MarmotKitのコミット](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700)と[プロジェクトのREADME](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md)によると、実際のAndroid端末でのバックグラウンド動作とrelayの挙動はまだパイロット実施待ちです。この作業にはまだtagが付いていません。

### NostrAuction、ブロック高オークションに残り1ブロックのリマインダーを追加 {#thebutterzone-nostrauction}

NostrAuctionは11月25日に、NIP-34に基づく署名済みリポジトリアナウンスを初めて公開しました。11月28日のソース更新では、オプションのサウンドが追加されました。ページがフォアグラウンドにあり、ブロック高オークションの残りが1ブロックになると鳴ります。Webビューアーはノートへのkind 1およびkind 1111の返信を追跡し、Mempool WebSocketからブロック高を読み取ります。[リマインダーのコミット](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba)と[署名済みリポジトリアナウンス](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr)によると、tag付きのリリースはまだありません。また、クライアント側で独自に署名を検証することもありません。

### Amethyst、Git受信箱と共有のワードミュートを追加 {#vitorpamplona-amethyst}

AmethystのGitダッシュボードは、[Needs you受信箱](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c)を最初に表示します。この受信箱では、閲覧者が関わっていて、ドラフトではないオープンなアイテムのうち、閲覧者が最後にアクションを起こした後に他の誰かがアクションを起こしたものが強調表示されます。アイテムに対してアクションを起こすと、既読になります。

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942)を使うと、ユーザーはワードリストを公開したり購読したりできます。購読したワードに一致する投稿は非表示になります。Amethystは、各ユーザーの購読内容をNIP-44で暗号化します。どちらの変更もAmethystのソースに含まれていますが、アプリのリリースはまだです。

### Alby Hub、期限切れのウォレットリクエストを拒否 {#getalby-hub}

12月1日にAlby Hubへ2つの変更がマージされました。現時点ではソースでのみ利用できます。Hubは、タイムスタンプが期限切れのNIP-47リクエストを、保存や実行の前に拒否するようになりました。これにより、relay が有効期限を過ぎて配信した支払いリクエストも拒否されます（[リクエスト有効期限のプルリクエスト](https://github.com/getAlby/hub/pull/2755)）。また、ホールドインボイスの作成、決済、キャンセルが、それぞれ通常のインボイス作成とは別のウォレット接続権限になりました（[ホールドインボイス権限のプルリクエスト](https://github.com/getAlby/hub/pull/2760)）。

### diVine、再接続後にリモートサイナーのサブスクリプションを復元 {#divinevideo-divine-mobile}

12月1日、diVineは[モバイルでの再接続処理を修正](https://github.com/divinevideo/divine-mobile/pull/11711)しました。これにより、アプリは[NIP-46](/ja/topics/nip-46/)サイナーのサブスクリプションを復元し、同期が追いついた後に取りこぼしたリクエストを再送するようになりました。別途行われた[エラー処理の改善](https://github.com/divinevideo/divine-mobile/pull/11709)により、リクエストがタイムアウトする前に、暗号化の拒否が報告されるようになりました。

[12月2日のマージ](https://github.com/divinevideo/divine-mobile/pull/11732)により、シリーズ画面でのエピソード数の表示、動画の一覧表示、連続再生が、そのシリーズ自身のエピソードだけに限定されるようになりました。

### Shopstr、どのrelayにも受け付けられなかったeventをキューに保存 {#shopstr-eng-shopstr}

Shopstrのブラウザ向けマーケットプレイスに[12月1日にマージされた修正](https://github.com/shopstr-eng/shopstr/pull/753)では、送信するeventを受け付けたrelayの数を数えるようになりました。以前は、到達できないrelayも配信済みとして数えられることがありました。通常の公開、再試行、ギフトラップされたメッセージのいずれでも、eventを受け付けたrelayが1つもない場合は、そのeventを保持するかキューに入れます。再試行が成功すると、キューから削除されます。配信数がゼロでキューに入れる際、拡張機能またはbunkerのサイナーから、もう一度署名を求められる場合があります。

## 新規プロジェクト

### Pinosu、RSSフィードの購読とブックマークをNostrで同期 {#pinosu}

ブックマーク機能を備えたAndroid向けのRSS・AtomリーダーであるPinosuは、11月29日に安定版の1.0をリリースし、続いて11月30日にバージョン1.2をリリースしました。フィードの購読はNIP-78のkind 30078 eventとして、ブックマークはkind 39701 eventとして同期されます。フィード自体はRSSとAtomのままです。PinosuはNIP-55のAndroidサイナーを使います。[Pinosu 1.0リリース](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0)、[開発者による署名済みリリース](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure、Android にベータ版の Marmot グループを導入 {#hagakure}

11月28日、Hagakure は MIT ライセンスによる初の公開ソーススナップショットと、Zapstore での初の Android リリースとなるバージョン 0.2.4 を公開しました。セキュアグループはベータ版です。ソースは Kotlin 版 Marmot 実装のフォークを使用しており、White Noise の account-devices コンポーネントを解釈し、アカウントの identity proof を検証します。開発者は White Noise の招待の処理が復旧したと報告していますが、より広範な互換性については独立した確認が得られていません。出典は [Zapstore の掲載ページ](https://zapstore.dev/apps/dev.hagakure.app)、[開発者署名付きリリース](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8)、[ソーススナップショット](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286)です。

### nostter deck、マルチカラムフィードを Web とデスクトップに {#snowcait-nostter-deck}

11月30日にリリースされた nostter deck 1.0.0 は、カスタマイズ可能なマルチカラムフィードを中心に構築された、nostter クライアントの新たな姉妹アプリです。デスクトップ版パッケージにはアップデーターが含まれています。対応環境は Windows x64、Apple Silicon Mac、Intel Mac、Debian 系 Linux x64 です。[nostter deck 1.0.0 リリース](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris、macOS からリンクを保存しハイライトを公開 {#flyingisawol-boris}

Boris は、Web リンクの保存と、ハイライトやブックマークの公開を行う Apple Silicon 向け macOS アプリです。最初のリリースである 0.1.0 は11月27日に登場し、12月1日の 0.1.1 でリモート署名が追加されました。ペアリング情報は macOS キーチェーンに保持されます。秘密鍵は signer 側が保持し、非公開ブックマークの復号も signer が行います。オプションのブラウザ拡張機能を使ってリンクを保存することもできます。詳細は [v0.1.1 リリース](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1)と [v0.1.0 リリース](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0)に記載されています。

### Noscat、Marmot グループでプライベートなデバイスメッシュを管理 {#letdown2491-noscat}

Noscat 0.8.0 と 0.8.1 が11月29日にリリースされました。Marmot の MLS グループがプライベートなデバイスメッシュのメンバーシップを調整し、トラフィック自体は別系統の FIPS および QUIC 経路を通ります。バージョン 0.8.0 では、大きく遅れをとったデバイスや、グループのフォークで敗れた側になったデバイスを再参加させることができます。対応している relay では、NIP-77 を使って遅れを取り戻します。バージョン 0.8.1 は初回の中継接続を修正するもので、双方のアップデートが必要です。出典は [v0.8.0 リリース](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0)と [v0.8.1 リリース](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1)です。

### Pregonero、Mostro の注文を Telegram チャンネルにミラー {#mostrop2p-pregonero}

11月30日にリリースされた Pregonero 0.1.0 は、Mostro の公開 P2P 注文を Telegram チャンネルにミラーします。relay から注文の event を読み取り、各投稿を Mostro の Web クライアントにリンクします。成立、キャンセル、または期限切れとなった注文の投稿は、Pregonero が削除します。5分ごとに relay の状態を確認し、どの relay にも到達できない場合は既存の投稿を残します。詳細は [v0.1.0 リリース](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0)に記載されています。

### Nmail Scheduler DVM、スケジューリングサービスを告知 {#nogringo-scheduler-dvm}

Nmail の Scheduler DVM は、11月28日にソースを公開し、11月30日には署名付きの NIP-89 サービス告知を公開しました。タグ付きリリースはありません。クライアントが署名済みの event を、将来のタイムスタンプと配信先の relay を指定した暗号化済みの kind 5905 ジョブに入れて送信すると、サービスがその公開をキューに入れるため、クライアントはオンラインのままでいる必要がありません。固定版の README には、kind 7000 によるステータス更新と kind 5 によるキャンセルが記載されています。予約配信はまだテストされていません（[固定版の Scheduler DVM README](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md)、[署名付きハンドラー告知](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)）。

### Plebeian Signer、書き直されたブラウザ拡張機能をリリース {#plebeianapp-plebeian-signer-v3}

[書き直された Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) は、12月2日に GitHub で Chrome 版と Firefox 版のビルドを公開しました。[ソースのドキュメント](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md)には、複数の Nostr アイデンティティを保管するパスフレーズでロックされた保管庫、サイトごとの署名承認、Plebeian の注文やオークションに関する通知が記載されています。元の拡張機能にある鍵と Cashu の資金は、元の拡張機能に残ったままとなります。メンテナーによると、secp256k1 実装については独立した監査を受けていません。

### Payrelay、relay の利用量を計測し、メンバーのフォロー先を支援 {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) は Khatru ベースの新しい relay で、ソースは11月27日に公開されました。有料メンバーは残高をチャージし、各チャージの一部は別のプールに積み立てられ、そのメンバーがフォローしているアカウントによる relay 利用の一部をまかないます。これらのグループに属さない読者も、relay の容量に余裕がある間は読み取りができます。また、短いリプライによって、有料メンバーに限定的に連絡を取ることもできます。[12月2日のソース更新](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4)では、メンバーが投稿を続けることによる保存 event の増加を踏まえて、チャージした残高がどのくらい持つかを見積もります。

### Nostr Business Card、公開プロフィールをホーム画面のショートカットに {#dmcarrington-nostr-business-card}

Nostr Business Card は12月2日にソースを公開しており、[公開 Web アプリ](https://nostr-business-card.vercel.app/)も提供されています。貼り付けた npub または signer からカードに使う公開鍵を取得し、ページが公開 relay からプロフィールの各フィールドを取得します。各カードには専用のリンクとホーム画面アイコンがあります。カードの QR コードを読み取ると、Primal でプロフィールが開きます。[ソース](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md)には、ブラウザ、Amber、リモート signer への対応が記載されています。

### nostr-agent-bridge、NIP-17 DM をローカルアシスタントに接続 {#smartalb-nostr-agent-bridge}

nostr-agent-bridge は12月2日に3つのアルファ版を公開し、最新版は [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha) です。このブリッジは自ら relay へ接続しにいく方式で、オーナーが [NIP-17](/ja/topics/nip-17/) クライアントから、ローカルで動作するコマンドラインアシスタントと対話できるようにします。処理済みのメッセージを記録しており、複数の relay から同じ DM が届いても二重に処理しないようになっています。[プロジェクトの README](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) によると、自動テストはまだ実際の relay を介した通信をカバーしていません。

### Nostr for Home Assistant、公開プロフィールのアクティビティを追跡 {#mroxso-ha-nostr}

Nostr for Home Assistant は、公開されている Nostr プロフィールのアクティビティを Home Assistant のダッシュボードやオートメーションに取り込みます。初版の v0.1.0 に続いて11月28日にリリースされた[バージョン 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1) は、HACS のカスタムリポジトリとしてインストールします。追加した公開プロフィールはそれぞれ1つのデバイスとなり、投稿、リプライ、いいね、リポスト、zap のセンサーを持ちます。v0.1.1 の README によると、[zap レシート](/ja/topics/nip-57/)は受取人の LNURL サービスと照合せずにカウントされるため、合計値には偽のレシートが含まれる可能性があります。

### gittr-git-bridge が Nostr リポジトリに Git リモートを提供 {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge は、Nostr 上で告知されたリポジトリに SSH または HTTPS 経由で接続できる Git リモートを提供します。これにより、開発者は使い慣れた Git ツールを利用できます。ブリッジはベアリポジトリをディスク上に保存します。Nostr クライアントは、[NIP-34](/ja/topics/nip-34/) のリポジトリ告知 event と状態 event を使って各リポジトリを見つけ、その更新を追跡できます。[ブリッジのソースとドキュメント](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0)は11月29日に GitHub で公開されました。

### Mostromancer が Mostro ノードのセットアップを生成 {#mostrop2p-mostromancer}

Mostromancer は、Nostr ベースの Mostro マーケットでノードを運用するためのセットアップを生成する Web ウィザードです。11月25日に[ソースリポジトリ](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22)で公開され、シェルスクリプトまたは cloud-init 設定を出力します。運用者は既存の LND ノードを再利用することも、Mostro と一緒に LND も含めたデプロイ構成を生成することもできます。推奨セットアップでは、ノードの Nostr 鍵をサーバー上で生成します。

### Golazo が署名付き relay レポートをもとに Mostro の資金目標を追跡 {#mostrop2p-golazo}

Golazo は、Mostro の月次統計を、公開されている開発資金の目標と比べて追跡する進捗ボードです。11月27日に [pull request #1](https://github.com/MostroP2P/golazo/pull/1) でマージされた初期版のボードは静的フロントエンドで、既存の Bestiario 統計を Nostr から取得します。想定される署名者と署名を確認し、ペイロードのハッシュを署名済みインデックスと照合してから、月次の数値を目標と比べます。月の途中のデータは、締めのデータが届くまで暫定扱いになります。

## プロトコルと仕様の動向

### Marmot が新たにリンクされたデバイスの鍵を MLS リーフに紐付け {#marmot-device-linking}

11月25日にマージされた Marmot 仕様の変更により、新しいデバイスの tag 署名鍵が、そのデバイスを追加する MLS Add に紐付けられます。この紐付けによって、後から削除するときに正しいデバイスリーフを特定できます。[デバイス鍵の紐付け](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot がグループのデバイスリンクを妨げる要因を表示 {#marmot-device-link-blockers}

11月30日のマージにより、グループ単位で有効化がブロックされている理由が全メンバーに表示されるようになりました。管理者は、どのアカウントがまだ有効化を妨げているかを確認できます。また、`kind 477` のリンク一覧には閉じたチャットも含まれます。[リンク一覧と適格性の通知](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot が管理者クライアント向けに自動有効化ルールを規定 {#marmot-device-auto-activation}

11月30日の2件目のマージでは、グループの全リーフがサポートを告知した時点で、管理者のクライアントが account-devices を有効化するよう求めています。クライアントはランダムな時間だけ待ってから、有効化の前に適格性を再確認します。[自動有効化ルール](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 が relay から認証チャレンジを送るタイミングを明確化 {#nip-42-authentication-timing}

12月2日の [NIP-42 の更新](https://github.com/nostr-protocol/nips/pull/2563)では、`auth_required: true` を告知している relay は、接続直後に `AUTH` チャレンジを送信しなければならないと定めています。クライアントは、それを受け取るまでリクエストや event を送信せずに待つべきです。一部のリクエストや書き込みに限って[認証を要求する](/ja/topics/nip-42/) relay は、これまでどおり必要なときにチャレンジを送ることができます。

### NIP-5A の提案で blob 検証後の圧縮が可能に {#nip-5a-gateway-compression}

この提案が採用されれば、nsite ゲートウェイは Blossom の blob を検証した後に HTTP 圧縮をネゴシエートできるようになります。署名済みのパスハッシュはその後も元のバイト列を指し、レスポンス長はエンコード後のデータの長さを表します。[ゲートウェイ圧縮の修正案](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 に共有できるミュートセットを追加 {#nip-51-shareable-mute-sets}

12月2日の [NIP-51 の更新](https://github.com/nostr-protocol/nips/pull/2564)で、pubkey、ハッシュタグ、単語、スレッドを対象とする、アドレス指定可能な `kind 30029` の[ミュートセット](/ja/topics/nip-51/)が追加されました。置き換え可能な `kind 10026` リストには `a` tag が入り、ユーザーが個人のミュートと併せて適用するセットを指します。キュレーターはセットを編集することで、購読者に表示される内容を変えられます。NIP-51 はキュレーターに対し、そのセットが何を非表示にするのか、エントリーをどう選んでいるのかを説明するよう求めています。[Amethyst](#vitorpamplona-amethyst) は開発ブランチで、この2つの kind を単語リストに使っています。

### NIP-D5 が BIP 353 支払いアドレスの DNSSEC 証明を提案 {#nip-d5-dnssec-proofs}

提案中の NIP-D5 は、DNSSEC で署名されたレコードを RFC 9102 形式のデータとして埋め込む kind 9364 の event を定義します。これにより、ブラウザクライアントを含む読み手は、保存されたチェーンをもとに、BIP 353 アドレスと BOLT12 オファーが過去に紐付いていたことを検証できるようになります。ただし、検証には保存されたチェーンの有効期間による制約があります。作者は、この提案の [kind 9736 event](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) と[署名付き証明 event](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h) を使ったデモ zap を公開しました。2つの Nostr 署名はいずれも検証に成功しました。DNSSEC と支払いの証明は未テストです。[DNSSEC event フォーマット](https://github.com/nostr-protocol/nips/pull/2560)はまだオープンのままです。

### NIP-5E が relay 側での SELECT 集計を提案 {#nip-5e-select}

オープン中の NIP-5E の提案は、JMESPath 式を使って event を集計するよう relay に依頼する SELECT リクエストを追加します。クライアントは証拠サンプルを要求でき、それを使って複数の relay の結果を比べたり組み合わせたりできるほか、偽造されたサンプルを見つけることもできます。ただし [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557) によると、relay が event を省いた場合、サンプルだけでは結果が完全であることを証明できません。

### Marmot がチャット内エージェント向けのメッセージ kind を起草 {#marmot-agent-items}

11月28日のマージで、ツール呼び出しや承認など型付きのエージェント項目向けの `kind 1201` と、回答やコントロール向けの `kind 1202` が導入されました。エージェントの通常の発言は引き続き `kind 9` を使います。[エージェントメッセージ形式](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot がエージェントチャット機能を採用 {#marmot-agent-adoption}

11月28日の2件目のマージで、この機能が Marmot 仕様に採用されました。MDK での実装は Compass #50 で取り上げました。仕様では認可をクライアントやランタイムに任せており、表示されるエージェントの権限は参考情報として扱います。[エージェントチャットの採用](https://github.com/marmot-protocol/marmot/pull/525)

## NIP 詳解：公開チャンネルとチャットメッセージ

[NIP-28](/ja/topics/nip-28/) のチャンネルと [NIP-C7](/ja/topics/nip-c7/) のチャットメッセージは、どちらもチャットを扱いますが、使う kind と tag が違います。`kind 9` のクエリでは NIP-28 のログが1件も取得できません。チャンネルメッセージは `kind 42` であり、`e` tag でルームを特定しているためです。[NIP-C7 仕様](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### NIP-28 公開チャンネル {#nip-28}

Christopher David は2022年9月に NIP-28 を追加し、公開チャットルームのフォーマットを定めました。このオプションのドラフトには現在「非推奨」のラベルが付いており、実装者には NIP-29 を使うよう案内しています。[Christopher David による NIP-28 追加のコミット](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

`kind 40` event は、JSON メタデータを持つチャンネルを作成します。その event ID はそのままチャンネル ID としても使われます。`kind 41` はこのメタデータを更新するもので、同じ鍵から発行されるべきです。`kind 42` メッセージは、`root` とマークされた `e` tag で `kind 40` を指します。返信の場合は、親を示す `reply` `e` tag と、その親の作成者を示す `p` tag を追加します。[NIP-28 の event kind](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

`kind 42` と、`#e` に入れたチャンネル ID でフィルタリングすると、履歴の取得クエリを絞り込めます。relay ヒントは、どこを探せばよいかの手がかりになります。root 参照の形式が不正なメッセージは、どこに置くべきかを確実には判断できません。`kind 43` と `kind 44` は、クライアント側でメッセージを非表示にしたりユーザーをミュートしたりするためのものです。これらはブロードキャストされた時点で公開され、relay 側で強制する要件もありません。[NIP-28 の relay ヒントとモデレーション](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

12月1日の kind 42 メッセージは公開の平文です。このメッセージが持つ `e` tag は1つだけで、空の relay ヒントと `root` マーカーを付けて、`79fd1c61` で始まる `kind 40` を指しています。その親は別途検証済みです。ここで例に挙げたメッセージはいずれも nos.lol から取得したもので、それぞれの `id` は NIP-01 シリアライズの SHA-256 ハッシュと一致し、`sig` もその `pubkey` に対して BIP-340 上有効です。署名によって、content と tag が署名鍵に結び付けられます。`created_at` は作成者が申告した作成時刻で、Unix 秒で表されます。[NIP-01 の event 検証](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

```json
{
  "kind": 42,
  "id": "31e6b09db7952c193d994f4b92ec410ed275347bfa12486956784d2ff677f8b0",
  "pubkey": "480f0f56b94f11d2d3923272760ab6a3e840f7a9e20edbb8edb0296f177f6c69",
  "created_at": 1796129546,
  "tags": [
    [
      "e",
      "79fd1c61d1785466c23a9eaf1a553fc22d60488f54c2b37dff2ce5a3cc3ae681",
      "",
      "root"
    ]
  ],
  "content": "なんか話そう",
  "sig": "4362c9aff09e186db16662f4d99ec1b13986f921cf0bf17a0af0de912f8703f8b1d1829bd0bd40e358b30d072c0ac4f20ac24a3302740fa28d644bbdbf3f3393"
}
```

### NIP-C7 のチャットメッセージ {#nip-c7}

Hodlbod は 2024年11月に、チャット機能を NIP-29 から切り出して NIP-C7 にしました。チャットビューは、メッセージストリームとして `kind 9` を取得します。`q` tag を使うと、親の ID と作成者の鍵を指定して親を引用でき、relay ヒントは省略できます。[チャットを NIP-C7 に分割したコミット](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

`q` tag はルームのアドレスを持たず、親が存在することを証明することもできません。そのため、クライアントは取得した親を検証し、形式が不正な参照には分かりやすいフォールバック表示を出すべきです。NIP-29 では、`h` tag、ホストしている relay、およびその relay のグループポリシーによって、`kind 9` がグループ内に位置付けられます。NIP-C7 単体では、ルームのアドレスも読み取りアクセスも定めていません。[NIP-29 の relay ベースのグループ](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

11月27日の kind 9 の返信は、Android での Anagram の通知についての質問に答えたものです。この返信の `a` tag は NIP-72 のコミュニティ定義（`34550:`）を指しています。これは `kind 9` におけるクライアント側の慣習です。`q` tag は `2f4dd904` で始まる `kind 9` の親を指しており、relay ヒント `wss://relay.nostr.com/` と親の作成者の鍵が付いています。返信と親はどちらも nos.lol から取得して検証済みで、どちらも公開の平文です。[NIP-72 のモデレーション付きコミュニティ](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

```json
{
  "kind": 9,
  "id": "926cd71470c07546144bd325018106fda982fbe6b54b186b5227b73fa0801714",
  "pubkey": "29e764dceac9a27cef83c2e13b72c6e1b000de2c47a5fce77e54611491595a36",
  "created_at": 1795786742,
  "tags": [
    [
      "a",
      "34550:c1fc7771f5fa418fd3ac49221a18f19b42ccb7a663da8f04cbbf6c08c80d20b1:c609a674-94c2-4af3-a810-ffbbdd7ac4cb"
    ],
    [
      "q",
      "2f4dd904b3d1dfe759374e64b33c6487b2d33c933a7c1163b1f2168cbb1e1608",
      "wss://relay.nostr.com/",
      "6c273d00ba7e5246147bb6028667d8f6c348ccb759fa0918e795aea6d47e1fe5"
    ]
  ],
  "content": "yes,\nif you have relays added to Settings -> Notifications\nIf there is no relay selected then there will be no forgrond service",
  "sig": "d45b175f12c8018442e250f3f69ef352ec3ac67742bd30c813e3b08d83503a72ac719b19427aed5f64573baa879074cc9d012015ede1bdce3366a6c8e16950e7"
}
```

### 両者の連携 {#public-channels-and-chat-messages}

両方に対応するクライアントは、`kind 42` では `root` `e` マーカーを、`kind 9` では `q` 引用を読み取ります。kind や tag を編集すると ID が変わり、署名も無効になります。そのため、両者をまとめて表示するビューでは、各 event を署名されたままの形で、取得元の情報とあわせて保持すべきです。[バージョン固定の NIP-28 仕様](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) および [バージョン固定の NIP-C7 仕様](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### 実装

Smirk v0.3.3 は NIP-28 のルームを読み込み、返信を送信できます。この機能は [11月28日のコミット](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) で追加され、[v0.3.3 リリース](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3) に含まれて公開されました。Flotilla 1.16.0 は、[publish 処理のコード](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142) で、`h` コンテキストと `q` 引用を付けた `kind 9` を発行します。11月27日のコミット時点の Grimoire のコードでは、`q` ポインタがネストした引用として表示されるのは、親自体が `kind 9` である場合に限られます。[Grimoire のチャットメッセージレンダラー](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
