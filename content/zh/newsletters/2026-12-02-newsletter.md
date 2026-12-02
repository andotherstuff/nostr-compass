---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**本周：**[Satori Desktop](#letdown2491-satori-desktop) 将每份草稿作为独立的加密 event 同步。[GRAIN](#0ceanslim-grain) 为多 filter relay 请求中的每个 filter 设置各自的 limit。[White Noise](#marmot-protocol-mdk) 为其 CLI 和守护进程加入远程签名。

## 头条新闻

### Satori Desktop 0.15.0 以加密 NIP-37 event 同步草稿 {#letdown2491-satori-desktop}

Satori Desktop 0.15.0 于 11 月 29 日发布，把每份草稿作为独立的加密 [NIP-37](/zh/topics/nip-37/) event 同步。草稿被同时编辑后，它会保留两个版本。无法安全编辑的草稿会以只读模式打开。如果账户设有 `kind 10013` 私有 relay 列表，Satori 只会把草稿发送到这些 relay。此版本还替换了空编辑器的一条保存路径，原路径可能在草稿加载完成前将其清除。[Satori Desktop 版本发布](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 为每个 REQ filter 设置各自的 limit {#0ceanslim-grain}

GRAIN 于 11 月 30 日发布 0.8.4 版。该版本对多 filter `REQ` 中的每个 filter 分别应用 [NIP-01](/zh/topics/nip-01/) `limit`，上限为 `max_limit`。0.8.3 中所有 filter 共用一个搜索上限，导致靠后的 filter 拿不到结果，此版本修复了这个问题。当可替换或可寻址 event 已被取代时，relay 现在会回应 `OK` `false`，并附带 `duplicate:` 原因。已删除的 event 仍会被拦截。GRAIN 还会批量处理连接写入，并按作者、kind 和 tag 为实时订阅建立索引（[GRAIN 0.8.4 版本发布](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)）。

### Bitchat 加入 NIP-17 私信并修复 mesh 交接 {#permissionlesstech-bitchat}

适用于 Apple 平台的 [Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) 于 11 月 30 日发布。它可以发送标准 [NIP-17](/zh/topics/nip-17/) 私信，并为关联设备保留发送者自己的副本。12 月 1 日发布的 [2.1.1 版](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) 修复了两个问题：私信从低功耗蓝牙交接到 Nostr 的问题，以及 relay 扇出的问题。12 月 2 日的一项[源码修复](https://github.com/permissionlesstech/bitchat/pull/2149)会回退到默认的 [Blossom](/zh/topics/blossom/) 服务器。Primal 的服务器拒绝了加密上传，而这些默认服务器接受。如果配置了自定义服务器，则仍然只使用该服务器。

### Rust Nostr Dev Kit 发布四项安全修复 {#nostrdevkit-nostr}

Rust Nostr Dev Kit 于 11 月 28 日发布了已修补的 crate，应用更新后即可获得四项安全修复。`nostr` 0.45.8 收紧了 NIP-05 名称和域名验证（[NIP-05 验证安全公告](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)）。`nostr-sdk` 0.45.7 在其内嵌 relay 上为 gift-wrapped 私信强制执行 NIP-42 访问控制（[内嵌 relay 访问安全公告](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)）。`nostr-connect` 0.45.4 把 NIP-46 响应绑定到已配对的签名器（[NIP-46 响应绑定安全公告](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)）。Compass #50 报道过 0.45.2 版本，此次 `nostr-browser-signer-proxy` 0.45.3 修复了令牌处理，并加入主机和来源验证（[浏览器签名器代理安全公告](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)）。

### White Noise CLI 和守护进程加入 NIP-46 远程签名 {#marmot-protocol-mdk}

12 月 1 日发布的 [MDK 0.20.0 稳定版源码](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0) 为 `wn` 命令行客户端和 `wnd` 守护进程加入了 [NIP-46](/zh/topics/nip-46/) 远程账户（[已合并的实现](https://github.com/marmot-protocol/mdk/pull/3816)）。`wn` 可以使用已批准的远程签名器，无需导入用户的私钥。`wnd` 重启后会分别恢复每个已持久化的远程账户。Apple XCFramework 现在附带静态库切片。Apple 应用更新 [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) 时，需要同时使用配套的 Swift 封装和隐私文件，构建中才会保留该 SDK 的隐私声明。

## 已标记版本发布

### Nostream 3.17 发布可选启用的 NIP-43 成员列表 {#cameri-nostream}

Nostream 3.17.0 于 11 月 28 日发布，新增可选启用的 [NIP-43](/zh/topics/nip-43/) 成员列表。这个已签名的 `kind 13534` event 会在成员加入、离开以及消失请求被接受后更新，最多容纳 10,000 个条目。[NIP-70](/zh/topics/nip-70/) 保护 tag 限制了提交，读者可以看到列表中的密钥。3.17.1 版在创建续期发票时会保留准入状态和消失状态。[成员列表实现](https://github.com/cameri/nostream/pull/1199)，[3.17.1 版本发布](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### Amber 7.0.0-pre6 预发布版按应用分组桌面审批 {#greenart7c3-amber}

Amber 是一款 Android 和桌面签名器，于 11 月 27 日发布了预发布版 7.0.0-pre6。这是首个包含[共享的按 relay 订阅修复](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber)的已发布构建。在桌面端，审批请求现在会按应用和方法分组批量送达。用户可以逐个处理请求，也可以对整个分组统一决定。`amber switch-relays` 命令会把签名器返回的 relay 保存到已配对的 CLI 配置文件中。该预发布版还修复了 Android 和桌面端过度重连的问题，以及 Tor 客户端残留不退出的问题。[Amber 预发布说明](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 在重连后重试 NIP-46 请求 {#mptfire-wisp}

Fire Wisp 是 Wisp 的 Android 分支，于 12 月 1 日发布 1.3.7 版。重连后，它会重试仍在进行中的 [NIP-46](/zh/topics/nip-46/) 请求，并修复了订阅竞态问题。它还会在使用 Tor 时相应延长超时，并在应用流程中显示签名器故障。信息流和私信中的链接预览现在默认关闭。在 Tor 模式下开启链接预览的用户，应用在抓取预览时会考虑 Tor 模式。自动回退到公共 [Blossom](/zh/topics/blossom/) 服务器的功能已被移除，因此上传时显示的是所配置服务器的错误，详见 [Fire Wisp 1.3.7 发布说明](https://github.com/mptfire/wisp/releases/tag/v1.3.7)。

### Sidecar 1.19.4 可回复浏览器标签页中打开的笔记 {#dmnyc-sidecar}

Sidecar 浏览器扩展于 11 月 30 日发布 [1.19.3 版](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3)，在 Profile 标签页中加入了公开和私密屏蔽列表。12 月 2 日发布的 [1.19.4 版](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4) 可以回复 Web 客户端标签页中打开的笔记，并自动填入 [NIP-10](/zh/topics/nip-10/) root 和 reply tag。在编辑器中切换账户不会丢失已写的文本。**Check my note**（检查我的笔记）会显示哪些写入 relay 上有这条已发布的笔记。发出的 event 引用可以包含 relay 提示和目标作者的 pubkey。

### Flotilla 1.16.0 扩展社交信息流 {#coracle-social-flotilla}

Flotilla 是一款面向 Nostr 空间和聊天的客户端，1.16.0 版于 11 月 26 日发布。它的社交信息流现在可以显示你关注的账户点赞、转发或 zap 过的帖子。个人资料页现在会列出用户在各个空间中发布的帖子，点击笔记链接可以打开完整的讨论串。据 [Flotilla 1.16.0 发布说明](https://github.com/coracle-social/flotilla/releases/tag/1.16.0)，内容较少的页面不会再丢弃房间历史记录。

### Citrine 3.3.5 减少 Android 上的后台活动 {#greenart7c3-citrine}

Citrine 是一款 Android 个人 relay，于 11 月 27 日发布 3.3.5 版本。该版本将 WebSocket 保活间隔从 5 秒延长到 60 秒。内置的 Tor 客户端不再预先建立空闲线路，减少了填充流量，并会随 relay 一同关闭。此版本还会批量写入日志，并降低维护任务的执行频率。[Citrine 3.3.5 发布说明](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 在重启后保留统计数据和目录快照 {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0 于 11 月 27 日发布。它将站点和作者统计数据存储在 SQLite 中，与可随时丢弃的 relay 缓存分开存放。它还会保存最近一次目录快照，因此重启后即使 relay 仍在同步，目录页面也能加载。`/health` 端点现在会报告计数，`STATS_PATH` 用于设置持久数据的存储位置。根据 [nsite Gateway 3.8.0 发布说明](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0)，如果在迁移后降级，计数器历史将从零重新开始。

### Hashtree 的 TypeScript 适配器可在读取 relay 的同时读取签名 event 存档 {#mmalmi-hashtree}

[Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3) 于 11 月 30 日发布。它在 Git 远程助手（remote helper）中批量处理 Blossom 读取和 ref 发布，遇到标准 Blossom 服务器时则回退为逐个请求。12 月 2 日发布的 TypeScript 运行时 [0.5.57 版本](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) 让公开查询和订阅可以使用普通的 Nostr 过滤器，在读取 relay 的同时读取经过签名的默认 Hashtree event 存档。[0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) 在查找该存档的签名索引根时，无需等待最慢的 relay 就能完成查找。

### White Noise 桌面版新增默认消息自动消失计时器和消息重试 {#marmot-protocol-whitenoise-linux}

11 月 27 日发布的 White Noise Linux 桌面版允许用户为新聊天设置默认的消息自动消失计时器，并可重新发送失败的消息。回复可以引用投票和贴纸。11 月 26 日的稳定版构建新增了本地已知的联系人备注和照片，并可查看每个会话的 relay 详情。这些构建只适用于 Linux 桌面应用，它与移动客户端分开发布，详见 [v2026.11.27-build.2 版本](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) 和 [v2026.11.26-build.1 版本](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1)。

### Nostr Navigator 0.48.7 提供 White Noise Companion 面板原型 {#imattau-ncc-browser}

Nostr Navigator 0.48.7 于 11 月 29 日发布，通过 White Noise Companion 扩展新增了一个可安装的 Marmot 聊天原型。在 0.44.4 版本中，会话需要转交给独立的 White Noise 应用处理。维护者在隔离的模拟器中与 White Noise Android 进行了测试，记录了一次群组邀请和一次引用回复往来。可以在“设置”的“扩展”中安装。多设备配对、成员名单同步和历史记录同步仍不在该原型的范围内。[桌面版发布](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7)、[模拟器测试](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb)、[尚存限制](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 将 WebAssembly 运行时移入浏览器 worker {#qntx-marmot}

qntx 的 Marmot 库于 11 月 30 日发布 0.6.0 版本。该版本将 WebAssembly 运行时从 UI 线程移到浏览器 worker 中，并新增带类型定义的群组管理功能。之前的 0.5.0 版本已经开始以二进制数据的形式向运行时传递附件。[库发布](https://github.com/qntx/marmot/releases/tag/v0.6.0)、[浏览器 worker 实现](https://github.com/qntx/marmot/pull/72)

### Quartz 将已暂存的签名器载荷带入审批流程 {#vitorpamplona-quartz}

Kotlin 库 Quartz 于 11 月 28 日发布 2.32.0 版本，将其 NIP-34 Git 客户端扩展到多个平台目标（[Quartz v2.32.0 发布](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)）。在 11 月 30 日发布的 2.33.0 中，如果某个 Android NIP-55 请求的大型载荷已经暂存，那么在配合兼容的签名器时，该请求可以把这个引用从后台请求带到交互式审批中。这样签名器就不必再次传输相同的数据（[Quartz v2.33.0 发布](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0)、[签名器载荷交接 pull request](https://github.com/vitorpamplona/quartz/pull/172)）。

### Applesauce 按每次同步划定 relay 认证范围 {#hzrd149-applesauce}

TypeScript 工具包 Applesauce 于 11 月 30 日在 npm 上发布了多个版本。`applesauce-relay` 7.2.0 会在不同操作之间保留已被接受的 relay 认证身份，为每次同步单独分配认证额度，并为受保护的 relay 新增一个独立的 `receiveFilter`。`applesauce-extra` 7.4.1 在获取 gift-wrap 和旧版 DM 历史记录时会保留调用方传入的选择器。这些更改旨在避免不必要的身份质询，并防止无关的 event 混入获取到的历史记录（[relay 认证范围 commit](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb)、[npm 上的 applesauce-relay 7.2.0](https://registry.npmjs.org/applesauce-relay/7.2.0)）。

### Pollerama 新增国际象棋，对局结果经过签名 {#formstr-hq-nostr-polls}

Pollerama 2.5.0 于 11 月 29 日发布，新增国际象棋功能，可以在本地对弈，也可以通过 Nostr 对弈。对局结果经过签名，Elo 等级分由客户端计算。验证者只需一份签名结果就能重放棋局，从而确认将死或按规则判定的和棋。认输和协议和棋则需要双方棋手都签名。私密邀请链接可以附带一个用于加密着法的密钥。发布计入等级分的对局结果时会公开该密钥，以便其他人重放这盘棋（[Pollerama v2.5.0 发布](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)）。

### Satori Android 1.4.0 在付款前进行检查并限制媒体自动加载 {#letdown2491-satori-android}

[Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0) 于 12 月 2 日发布，将 Follows 设为默认信息流，并移除了 For You。该客户端会屏蔽来自本地网络地址或通过明文 HTTP 加载的图片和预览，私信中的图片要等用户点击后才会加载。付款前它会先检查发票，显示转发和 zap 收据前也会先进行检查。匿名模式不会向 relay 透露账户的公钥，排队中的请求也不例外。

### KithMoot 桌面版可诊断已保存房间缺失的问题 {#forgesworn-kithmoot}

KithMoot 桌面版于 12 月 2 日发布了几个版本，为已保存房间无法显示的情况提供了帮助。[0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) 新增 **Run diagnostics**（运行诊断）。从 [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) 开始，在 Chats 界面为空时，也可以用它检查已登录账户和已保存的房间书签。恢复账户或签名器访问后，点击 **Retry room sync**（重试房间同步）即可重新显示已找回的房间。[0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) 在 relay 返回空书签记录时也能加载已保存的房间。此前这种情况会触发一个具有误导性的签名器解密错误。

### Self-Sown 1.1.0 在 Android 上将 Nostr 登录单独归为一组 {#shopstr-eng-self-sown}

[Self-Sown 的 Android 1.1.0 版本](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0)为卖家分别提供电子邮件、Google、Apple 和 Nostr 登录选项。选择 Nostr 后，可以导入密钥、连接远程签名器或创建新的卖家密钥。[发布源代码](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b)还新增了移动端 OAuth 交接流程。12 月 2 日的版本在 GitHub 上提供了已签名的 APK 和 app bundle。

### My Signet 0.33.0 改进远程签名器恢复功能 {#forgesworn-signet-app}

[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0) 于 12 月 2 日发布，可打开来自其他应用的 [Nostr Connect](/zh/topics/nip-46/) 链接和二维码。其[已签名的 Zapstore 发布说明](https://zapstore.dev/apps/app.mysignet)称，当 Heartwood 签名器不再识别该手机时，应用可以与其重新配对，同时保留相同的身份和本地数据。应用现在还会说明配对码被拒绝的原因。

### ZephCore-BitChat 将 MeshCore 桥接到附近的 Bitchat 手机 {#jooray-zephcore-bitchat}

[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat) 于 11 月 26 日发布，是一款基于 Zephyr 的桥接器的首个公开固件，可让附近的 Bitchat 手机与 MeshCore 互通 #mesh 公共频道消息。MeshCore 配套设备通过 USB 或 UART 连接，手机则通过低功耗蓝牙（Bluetooth Low Energy）连接。可选的区域范围限定功能可以限制桥接器在哪些范围内转发这些消息。维护者报告称，已在一台 Heltec 设备上使用 CLI 和 Android 应用完成了端到端验证。其他目标平台则进行了构建检查和主机测试检查。

### nostr-status-lastfm 新增 ListenBrainz 作为“正在播放”来源 {#mattn-nostr-status-lastfm}

[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23) 于 11 月 27 日发布，在 Last.fm 之外新增 [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) 作为另一个“正在播放”来源。这个小型自托管工具会将播放器当前播放的曲目发布为 Nostr [kind 30315 状态 event](/zh/topics/nip-38/)，可用于仪表板或个人资料状态显示。该版本提供 Linux、macOS 和 Windows 构建。

## 开发中

### few.chat 允许对等方重新发送缺失的 MLS 群组变更 {#941design-few-chat}

few.chat 是一款浏览器端 Marmot 客户端。其 11 月 30 日的源码变更尚未随版本发布，但允许对等方在普通 relay 历史记录缺少原始已签名 MLS 群组变更时，通过双方共同配置的 relay 发送这些变更。提供服务的对等方最多保留五次状态转换，并且需要请求方的起始状态。根据[恢复提交](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2)和[项目变更日志](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md)的记录，新的群组配置文件需要兼容的客户端；以新配置文件加入群组后，降级将不再安全；现有群组则保留其原先的配置文件。

### BitPolito Hub 新增 Marmot 办公室在场状态和门铃请求 {#giancpl-bitpolito-app}

11 月 26 日，BitPolito Hub 源代码为其原生 Android 团队协作应用加入了 MarmotKit，提供共享的办公室在场状态和门铃请求功能。办公室成员确认请求后，到达的成员再确认进入。浏览器预览版模拟了这一流程。根据 [MarmotKit 提交](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700)和[项目 README](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md)，真实 Android 设备上的后台和 relay 行为仍有待试点验证，且这项工作尚未打 tag。

### NostrAuction 为区块高度拍卖新增最后一个区块提醒 {#thebutterzone-nostrauction}

NostrAuction 于 11 月 25 日发布了其首个公开的 NIP-34 已签名仓库公告。11 月 28 日的源代码更新新增了一个可选提示音：当页面处于前台且区块高度拍卖只剩最后一个区块时播放。该网页查看器会跟踪对笔记的 kind 1 和 kind 1111 回复，并从 Mempool WebSocket 读取区块高度。根据[提醒提交](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba)和[已签名仓库公告](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr)，它尚无带 tag 的发布版本，也不会在客户端独立验证签名。

### Amethyst 新增 Git 收件箱和共享屏蔽词 {#vitorpamplona-amethyst}

Amethyst 的 Git 仪表板默认打开其 [Needs you 收件箱](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c)。如果自查看者上次操作以来有其他人采取了行动，该收件箱会突出显示与查看者相关、处于打开状态的非草稿项目。对该项目采取操作后，它会被标记为已读。

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) 允许用户发布和订阅词语列表。订阅的词语会隐藏匹配的帖子。Amethyst 使用 NIP-44 加密每位用户的订阅。这两项变更都已进入 Amethyst 的源代码，正等待应用发布。

### Alby Hub 拒绝过期的钱包请求 {#getalby-hub}

两项 Alby Hub 变更于 12 月 1 日合并，目前仅在源代码中提供。Hub 会在持久化或执行带有过期时间戳的 NIP-47 请求之前将其拒绝，这也涵盖了 relay 在时间戳过期后送达的支付请求（[请求过期 pull request](https://github.com/getAlby/hub/pull/2755)）。此外，创建、结算和取消 hold invoice 也成为独立于标准发票创建的钱包连接权限（[hold invoice 权限 pull request](https://github.com/getAlby/hub/pull/2760)）。

### diVine 在重新连接后恢复远程签名器订阅 {#divinevideo-divine-mobile}

12 月 1 日，diVine [修复了移动端重新连接问题](https://github.com/divinevideo/divine-mobile/pull/11711)，使应用恢复其 [NIP-46](/zh/topics/nip-46/) 签名器订阅，并在追上进度后重新发送错过的请求。另一项[错误处理改进](https://github.com/divinevideo/divine-mobile/pull/11709)现在会在请求超时之前报告加密被拒绝。

[12 月 2 日的一次合并](https://github.com/divinevideo/divine-mobile/pull/11732)使系列页面在显示数量、列出视频和按顺序播放时仅限于该系列自身的剧集。

### Shopstr 将没有 relay 接受的 event 加入队列 {#shopstr-eng-shopstr}

[12 月 1 日合并的一项修复](https://github.com/shopstr-eng/shopstr/pull/753)使 Shopstr 的浏览器端市场会统计有多少 relay 接受了外发 event。此前，无法连接的 relay 也可能被计为一次送达。当没有任何 relay 接受 event 时，普通发布、重试和 gift-wrapped 消息会保留该 event 或将其加入队列。重试成功后会将其从队列中移除。在零送达后加入队列，可能会让扩展或 bunker 签名器再请求一次签名。

## 新项目

### Pinosu 通过 Nostr 同步 RSS 订阅源和书签 {#pinosu}

Pinosu 是一款带书签功能的 Android RSS 和 Atom 阅读器，于 11 月 29 日发布了稳定版 1.0，并于 11 月 30 日推出了 1.2 版本。订阅源订阅以 NIP-78 kind 30078 event 同步，书签则以 kind 39701 event 同步。订阅源本身仍然是 RSS 和 Atom 格式。Pinosu 使用 NIP-55 Android 签名器。[Pinosu 1.0 版本](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0)，[开发者签名版本](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure 将 beta 版 Marmot 群组带到 Android {#hagakure}

11月28日，Hagakure 发布了首个采用 MIT 许可证的公开源代码快照，并在 Zapstore 上发布了首个 Android 版本 0.2.4。安全群组功能目前处于 beta 阶段。源代码使用了 Kotlin Marmot 实现的一个分支（fork），能够识别 White Noise 的 account-devices 组件，并会校验账户身份证明。开发者表示已恢复对 White Noise 邀请的处理，但更广泛的兼容性尚未得到独立确认。以上信息来自 [Zapstore 页面](https://zapstore.dev/apps/dev.hagakure.app)、[开发者签名的发布版本](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8)和[源代码快照](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286)。

### nostter deck 为网页端和桌面端带来多列信息流 {#snowcait-nostter-deck}

11月30日发布的 nostter deck 1.0.0 是 nostter 客户端的新姊妹项目，围绕可自定义的多列信息流构建。桌面安装包内置更新程序，支持 Windows x64、Apple Silicon Mac、Intel Mac 以及基于 Debian 的 Linux x64。[nostter deck 1.0.0 发布](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris 在 macOS 上保存链接并发布高亮 {#flyingisawol-boris}

Boris 是一款面向 Apple Silicon 的 macOS 应用，用于保存网页链接以及发布高亮和书签。首个版本 0.1.0 于11月27日推出，0.1.1 则于12月1日新增了远程签名功能。配对信息由 macOS 钥匙串（Keychain）保存。签名器持有私钥，并负责解密私密书签。可选的浏览器扩展可用于保存链接，详见 [v0.1.1 发布](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1)和 [v0.1.0 发布](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0)。

### Noscat 利用 Marmot 群组管理私有设备网格 {#letdown2491-noscat}

Noscat 0.8.0 和 0.8.1 于11月29日发布。Marmot MLS 群组负责协调私有设备网格的成员关系，而流量本身则通过独立的 FIPS 和 QUIC 路径传输。0.8.0 版本可以重新接纳落后太多或在群组分叉中落败的设备。它使用 NIP-77 在兼容的 relay 上追赶同步。0.8.1 版本修复了首次中继连接的问题，并要求双方都进行更新，详见 [v0.8.0 发布](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0)和 [v0.8.1 发布](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1)。

### Pregonero 将 Mostro 订单镜像到 Telegram 频道 {#mostrop2p-pregonero}

11月30日发布的 Pregonero 0.1.0 会将公开的 Mostro 点对点订单镜像发布到 Telegram 频道。它从 relay 读取订单 event，并在每条帖子中附上指向 Mostro 网页客户端的链接。对于已被接单、已取消或已过期的订单，Pregonero 会删除相应帖子。它每五分钟检查一次 relay 状态，如果所有 relay 都无法访问，则保留现有帖子，详见 [v0.1.0 发布](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0)。

### Nmail Scheduler DVM 发布定时发布服务公告 {#nogringo-scheduler-dvm}

Nmail 的 Scheduler DVM 于11月28日公开了源代码，并于11月30日发布了经过签名的 NIP-89 服务公告，但目前尚无带 tag 的发布版本。客户端将一个已签名的 event 放入加密的 kind 5905 任务中提交，并附上未来的时间戳和目标 relay，服务会将其排队发布，客户端无需保持在线。固定版本的 README 记录了 kind 7000 状态更新和 kind 5 取消机制。定时投递功能仍未经测试（[固定版本的 Scheduler DVM README](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md)、[签名的处理程序公告](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)）。

### Plebeian Signer 推出重写的浏览器扩展 {#plebeianapp-plebeian-signer-v3}

[重写后的 Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) 于12月2日在 GitHub 上发布了 Chrome 和 Firefox 构建版本。其[源代码文档](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md)介绍了：以密码短语锁定、可存放多个 Nostr 身份的保险库，按站点进行的签名审批，以及针对 Plebeian 订单和拍卖的提醒。原扩展中的密钥和 Cashu 资金仍保留在原扩展中。维护者表示，其 secp256k1 实现尚未经过独立审计。

### Payrelay 按 relay 用量计费，并为会员关注的账户提供资助 {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) 是一个基于 Khatru 的新 relay，其源代码于11月27日公开。付费会员为账户余额充值，每次充值的一部分会进入一个单独的资金池，用于支付其所关注账户的部分 relay 使用费用。不属于这些群体的读者在 relay 有富余容量时可以读取内容。他们可以通过简短回复，以有限的方式联系付费会员。[12月2日的源代码更新](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4)会根据会员持续发帖时所存储 event 的增长情况，估算一次充值能维持多久。

### Nostr Business Card 将公开资料变成主屏幕快捷方式 {#dmcarrington-nostr-business-card}

Nostr Business Card 于12月2日公开了源代码，并提供一个[公开的网页应用](https://nostr-business-card.vercel.app/)。名片所用的公钥可通过粘贴 npub 或借助签名器提供，页面会从公共 relay 获取该资料的各个字段。每张名片都有自己的链接和主屏幕图标。名片上的二维码会在 Primal 中打开该资料。[源代码](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md)说明了对浏览器、Amber 和远程签名器的支持。

### nostr-agent-bridge 将 NIP-17 私信接入本地助手 {#smartalb-nostr-agent-bridge}

nostr-agent-bridge 于12月2日发布了三个 alpha 版本，最新为 [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha)。该桥接程序主动向外连接 relay，使所有者能够通过 [NIP-17](/zh/topics/nip-17/) 客户端与本地运行的命令行助手对话。它会记录已处理的消息，避免在多个 relay 投递同一条私信时重复处理。[项目 README](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) 指出，其自动化测试尚未覆盖真实的 relay 传输。

### Nostr for Home Assistant 追踪公开资料动态 {#mroxso-ha-nostr}

Nostr for Home Assistant 将公开的 Nostr 资料动态引入 Home Assistant 仪表盘和自动化中。[0.1.1 版本](https://github.com/mroxso/ha-nostr/tree/v0.1.1)继初始版本 v0.1.0 之后于11月28日发布，以 HACS 自定义仓库的形式安装。每个添加的公开资料都会成为一个设备，带有帖子、回复、点赞、转发和 zap 的传感器。v0.1.1 的 README 指出，[zap 收据](/zh/topics/nip-57/)在计数时并未通过收款方的 LNURL 服务进行验证，因此总数可能包含伪造的收据。

### gittr-git-bridge 为 Nostr 仓库提供 Git 远程 {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge 为在 Nostr 上公布的仓库提供可通过 SSH 或 HTTPS 访问的 Git 远程（remote），让开发者可以继续使用熟悉的 Git 工具。该桥接服务将裸仓库存储在磁盘上。[NIP-34](/zh/topics/nip-34/) 仓库公告和状态 event 让 Nostr 客户端能够找到每个仓库并跟踪其更新。[桥接服务源码及其文档](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0)已于 11 月 29 日发布到 GitHub。

### Mostromancer 生成 Mostro 节点配置 {#mostrop2p-mostromancer}

Mostromancer 是一个网页向导，用于生成在基于 Nostr 的 Mostro 市场上运行节点所需的配置。它于 11 月 25 日发布在[源码仓库](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22)中，可输出 shell 脚本或 cloud-init 配置。运营者可以复用现有的 LND 节点，也可以生成一个同时包含 LND 和 Mostro 的部署。推荐的配置会在服务器上生成该节点的 Nostr 密钥。

### Golazo 根据签名的 relay 报告跟踪 Mostro 的资金目标 {#mostrop2p-golazo}

Golazo 是一个进度看板，用于将 Mostro 的月度统计数据与其公布的开发资金目标进行对照跟踪。初版看板于 11 月 27 日通过[拉取请求 #1](https://github.com/MostroP2P/golazo/pull/1)合并，是一个静态前端，从 Nostr 获取现有的 Bestiario 统计数据。它会检查预期的签名者和签名，将载荷哈希与已签名的索引进行比对，然后对照目标衡量月度数据。尚未结束的月份在期末数据到达之前仍为暂定状态。

## 协议与规范工作

### Marmot 将新关联设备的密钥绑定到其 MLS 叶节点 {#marmot-device-linking}

11 月 25 日合并的一项 Marmot 规范变更，将新设备的 tag 签名密钥与引入该设备的 MLS Add 绑定在一起。有了这一绑定，之后的移除操作就能识别出正确的设备叶节点。[设备密钥绑定](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot 显示群组设备关联的受阻原因 {#marmot-device-link-blockers}

11 月 30 日的一项合并会向每位成员显示激活在群组层面被阻止的原因。管理员可以看到哪些账户仍在阻止激活，并且 `kind 477` 关联清单也包含已关闭的聊天。[关联清单与资格通知](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot 为管理员客户端提供自动激活规则 {#marmot-device-auto-activation}

11 月 30 日的第二项合并要求：一旦所有群组叶节点都声明支持，管理员的客户端就应激活账户设备（account-devices）功能。客户端会先等待一段随机时间，并在激活前重新检查资格。[自动激活规则](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 明确 relay 何时发送认证挑战 {#nip-42-authentication-timing}

12 月 2 日的 [NIP-42 更新](https://github.com/nostr-protocol/nips/pull/2563)规定，声明 `auth_required: true` 的 relay 必须在连接建立后立即发送 `AUTH` 挑战。客户端应等收到该挑战后再发送请求或 event。仅对部分请求或写入[要求认证](/zh/topics/nip-42/)的 relay 仍可按需发起挑战。

### NIP-5A 提案允许在 blob 验证后进行压缩 {#nip-5a-gateway-compression}

按该提案，nsite 网关可在验证 Blossom blob 后协商 HTTP 压缩。届时，签名的路径哈希仍会标识原始字节，而响应长度会反映编码后的数据。[网关压缩修订](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 新增可共享的屏蔽集 {#nip-51-shareable-mute-sets}

12 月 2 日的 [NIP-51 更新](https://github.com/nostr-protocol/nips/pull/2564)新增了可寻址的 `kind 30029` [屏蔽集](/zh/topics/nip-51/)，适用于 pubkey、话题标签、词语和帖子串。一个可替换的 `kind 10026` 列表包含指向这些集合的 `a` tag，用户会将这些集合与个人屏蔽一同应用。集合维护者可以通过编辑集合来改变订阅者看到的内容。NIP-51 请集合维护者说明集合会隐藏哪些内容以及条目是如何选取的。[Amethyst](#vitorpamplona-amethyst) 在其开发分支中将这两种 kind 用于词语列表。

### NIP-D5 提议为 BIP 353 支付地址提供 DNSSEC 证明 {#nip-d5-dnssec-proofs}

拟议中的 NIP-D5 定义了 kind 9364 event，以 RFC 9102 数据的形式嵌入经 DNSSEC 签名的记录。这样，包括浏览器客户端在内的读取方就能根据保存的证明链，验证 BIP 353 地址与 BOLT12 offer 之间的历史绑定关系，但须受该证明链的有效期限制。作者使用该提案的 [kind 9736 event](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) 和一个[已签名的证明 event](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h) 发布了一次演示 zap。两个 Nostr 签名均验证通过，但 DNSSEC 证明和支付证明尚未经过测试。[DNSSEC event 格式](https://github.com/nostr-protocol/nips/pull/2560)仍处于开放状态。

### NIP-5E 提议 relay 端 SELECT 聚合 {#nip-5e-select}

一项尚处于开放状态的 NIP-5E 提案新增了 SELECT 请求，用于请求 relay 使用 JMESPath 表达式对 event 进行聚合。客户端可以请求证据样本，这有助于它们比较或合并来自多个 relay 的结果，并能暴露伪造的样本。根据[拉取请求 #2557](https://github.com/nostr-protocol/nips/pull/2557)，当 relay 遗漏 event 时，这些样本无法证明结果的完整性。

### Marmot 为聊天中的智能体起草消息 kind {#marmot-agent-items}

11 月 28 日的一项合并引入了 `kind 1201`，用于工具调用、审批及其他类型化的智能体条目；同时引入了 `kind 1202`，用于回答和控件。普通的智能体发言仍使用 `kind 9`。[智能体消息格式](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot 采纳智能体聊天功能 {#marmot-agent-adoption}

11 月 28 日的第二项合并将该功能纳入了 Marmot 规范。Compass #50 曾报道过 MDK 的实现。该规范将授权交由客户端或运行时负责，并将显示出的智能体权限仅视为参考信息。[智能体聊天采纳](https://github.com/marmot-protocol/marmot/pull/525)

## NIP 深度解析：公共频道与聊天消息

[NIP-28](/zh/topics/nip-28/) 频道和 [NIP-C7](/zh/topics/nip-c7/) 聊天消息都用于承载聊天内容，但使用不同的 kind 和 tag。`kind 9` 查询会漏掉所有 NIP-28 聊天记录，因为频道消息是 `kind 42`，并通过 `e` tag 找到其所属的聊天室。[NIP-C7 规范](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### NIP-28 公共频道 {#nip-28}

Christopher David 于 2022 年 9 月添加了 NIP-28，为公共聊天室提供明确定义的格式。这份可选草案现已带有“不推荐”标签，并引导实现者转向 NIP-29。[Christopher David 添加 NIP-28 的提交](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

`kind 40` event 使用 JSON 元数据创建一个频道，其 event ID 同时用作频道 ID。`kind 41` 用于更新该元数据，并且应当来自同一个密钥。`kind 42` 消息在一个标记为 `root` 的 `e` tag 中指向 `kind 40`；回复消息则会额外添加一个指向父消息的 `reply` `e` tag，以及一个指向父消息作者的 `p` tag。[NIP-28 的 event kind](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

按 `kind 42` 以及 `#e` 中的频道 ID 进行过滤，可以缩小历史消息查询的范围。relay 提示指明了可以去哪里查找。根引用格式错误的消息无法被可靠地归入对应频道。`kind 43` 和 `kind 44` 用于在客户端隐藏消息或屏蔽用户，它们一经广播即为公开内容，并且不要求 relay 强制执行。[NIP-28 的 relay 提示与内容管理](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

12 月 1 日的这条 kind 42 消息是公开明文。它唯一的 `e` tag 指向以 `79fd1c61` 开头的 `kind 40`，relay 提示为空，并带有 `root` 标记；该父 event 已另行验证。本文中的两条示例消息均从 nos.lol 恢复获取，每条消息的 `id` 都与其 NIP-01 序列化结果的 SHA-256 哈希值一致，且其 `sig` 对其 `pubkey` 而言在 BIP-340 下有效。签名将内容和 tag 绑定到签名密钥上。`created_at` 是以 Unix 秒表示的声称创建时间。[NIP-01 的 event 验证](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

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

### NIP-C7 聊天消息 {#nip-c7}

Hodlbod 于 2024 年 11 月将聊天功能从 NIP-29 中拆分出来，形成了 NIP-C7。聊天视图会获取 `kind 9` 作为其消息流。`q` tag 可以引用一条父消息，其中包含父消息的 ID、可选的 relay 提示以及父消息作者的密钥。[将聊天拆分为 NIP-C7 的 commit](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

`q` tag 不包含房间地址，也无法证明父消息确实存在，因此客户端应验证所获取到的每一条父消息，并在遇到格式错误的引用时清楚地显示降级内容。NIP-29 通过 `h` tag、托管它的 relay 以及该 relay 的群组策略，将 `kind 9` 归入某个群组。仅凭 NIP-C7 本身，既不设定房间地址，也不设定读取权限。[NIP-29 基于 relay 的群组](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

11 月 27 日的这条 kind 9 回复回答了一个关于 Anagram 在 Android 上推送通知的问题。它的 `a` tag 指向一个 NIP-72 社区定义（`34550:`），这是针对 `kind 9` 的一种客户端约定。它的 `q` tag 指向一条以 `2f4dd904` 开头的 `kind 9` 父消息，附带 relay 提示 `wss://relay.nostr.com/` 和父消息作者的密钥。这条回复及其父消息均从 nos.lol 恢复获取并经过验证，二者都是公开明文。[NIP-72 受管理社区](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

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

### 二者如何协同工作 {#public-channels-and-chat-messages}

同时支持这两种规范的客户端，会读取 `kind 42` 上的 `root` `e` 标记，以及 `kind 9` 上的 `q` 引用。修改 kind 或 tag 都会改变 ID 并使签名失效，因此合并视图应当保持每个 event 的签名原貌，并保留其来源。[固定版本的 NIP-28 规范](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)和[固定版本的 NIP-C7 规范](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### 实现

Smirk v0.3.3 可以读取 NIP-28 房间并发送回复，这项功能来自 [11 月 28 日的一次 commit](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc)，并随 [v0.3.3 版本](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3)发布。Flotilla 1.16.0 在其[消息发布代码](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142)中发布带有 `h` 上下文和 `q` 引用的 `kind 9`。在 11 月 27 日某次 commit 时的 Grimoire 代码中，只有当父消息本身也是 `kind 9` 时，才会把 `q` 指针渲染为嵌套引用。[Grimoire 聊天消息渲染器](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
