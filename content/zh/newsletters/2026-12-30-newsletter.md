---
title: "Nostr Compass #55"
date: 2026-12-30
publishDate: 2026-12-30
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-30-newsletter.md
translationDate: 2026-12-30
---

**本周：** [NAAN](#dergigi-naan) 发布了首批用于抓取网页的 Linux 软件包，可选择在 Nostr 上发布经签名的抓取回执，并将副本存至 [Blossom](/zh/topics/blossom/)。[Accanto](#detlev-funke-accanto) 提供基于用户自选 Nostr 中继的私密聊天，并在 Android 上支持蓝牙发现。[Polaroids](#polaroids) 是一款网页剪贴簿，可在 Nostr 帖子中分享照片并通过 Blossom 上传。

## 重点动态

### NAAN {#dergigi-naan}

NAAN 的 x86-64 Linux 软件包于十二月27日首次发布（[v0.20.0-rc.1](https://github.com/dergigi/naan/releases/tag/v0.20.0-rc.1)），随后达到稳定版 [v0.26.0](https://github.com/dergigi/naan/releases/tag/v0.26.0)，包含归档守护进程、CLI 及本地仪表板。节点初始仅在本地运行，可保存网页，也可选择发布 [Blossom](/zh/topics/blossom/) 副本与 Nostr 回执（使用独立的守护进程签名密钥，不提供可用性保证）。通过[节点自定义](https://github.com/dergigi/naan/blob/v0.26.0/README.md#customize-your-node)，运营者可在核查公开归档范围的同时选择中继和 Blossom 服务器。请求策略可设为仅限所有者、所有者及其 Nostr 关注对象，或向所有人开放。仪表板的 NIP-05 查询会先预览并固定所有者公钥，防止域名变更悄然更改策略。

### Accanto {#detlev-funke-accanto}

[Accanto v0.2.0.204](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.204) 新增直连 WebRTC 视频通话的发送控制（分辨率与压缩）及 Android 跨应用画中画功能，关闭画中画后仍会保留音频。此前，即便仍有在线替代中继，Android 后台接收也开始在断线后[检查其他中继](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.190)。若原本处于关闭状态，该功能会[自动启用一次](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.198)，并尊重用户后续的关闭选择。[v0.2.0.182](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.182) 通过用户自选的 Nostr 中继路由网页端与 Android 端私密聊天，并为 Android 新增[蓝牙附近发现](https://github.com/detlev-funke/accanto/blob/v0.2.0.182/README.md#get-to-know-people-near-you)功能。[v0.1.0.113](https://github.com/detlev-funke/accanto/releases/tag/v0.1.0.113) 列出了 Android APK，支持在使用同一账户密钥的设备间可选开启加密联系人与群组同步。个人数据同样会同步。长时间离线后，另一台正在运行的设备可补齐遗漏数据，而所请求的两周保留期则视中继而定。

### Polaroids {#polaroids}

网页剪贴簿 [Polaroids](https://njump.me/1aa439727d4c39d2a3dfebec03ed19f3c592f247960b11bc11b6e16190f97c5e) 可发布 kind 20 照片帖子，支持 [Blossom](/zh/topics/blossom/) 上传与相册功能。可选分享面向互相关注的用户，且需要兼容的签名器。

## 标签发布

### Bookshelf {#decent-newsroom-bookshelf-app}

Bookshelf 带标签的 [v0.3.0](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.3.0) Android 预发布源码涵盖 [EPUB 导入](https://github.com/decent-newsroom/bookshelf-app/commit/84d7e0ef9f103dfc2d329d889ed3208239629f02)与[阅读器控制](https://github.com/decent-newsroom/bookshelf-app/commit/cd8acf52662bda977ea3f2d10873c22fe58ca247)，仅列出了两份源码归档。已确认的 Android 资产与一则[已签名公告](https://njump.me/nevent1qqswuqwfgftcmjjlm0fx3du9dc83cefal2njfd8qnjp3eufg6tgfl4gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkwknhs)均指向 [v0.2.9](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.9)，该版本改进了基于中继的书籍离线打开与刷新，在可配置的存储上限内缓存 My Books 之外已打开的书籍，并取消了单本书籍的快照数量上限。此前，[v0.2.7](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.7) 列出了带版本号的 APK 和 AAB，新增默认关闭且已签名的 [kind-1985 个人标签](https://github.com/decent-newsroom/bookshelf-app/commit/22d03ac87d2484f4937e58ac9c4391063f5f9cfa)（独立于发布者元数据，在同一密钥的客户端间同步），同时新增从基于中继的目录进行[社区书架发现](https://github.com/decent-newsroom/bookshelf-app/commit/4b19c175a294e74457bdaa9aa3428f4a868b367b)的功能，用户可选择是否跟随书籍与章节的中继提示。随后的 v0.2.8 和 v0.2.9 变更优化了对初始查询中继中缺失记录的筛选与解析。另行合并在[提交 c7c84c7](https://github.com/decent-newsroom/newsroom/commit/c7c84c7600ddb05f5f009f6ef82fcd0392b2be03)和[提交 cae3961](https://github.com/decent-newsroom/newsroom/commit/cae3961b13169e4dbb07ad115dfd45069359f412)中的网页/服务端源码将受支持的 kind 保留在 Bookshelf 本地状态中，并允许浏览器重新获取缺失的阅读器记录。

### Kinko-Desktop {#gitraijin-kinko-desktop}

Kinko Desktop [v0.1.0](https://github.com/gitraijin/Kinko-Desktop/releases/tag/v0.1.0) 是面向 Linux 和 macOS 的 Kinko Nostr 签名器测试版命令行配套工具。它支持分应用规则及用于远程签名的 [NIP-46](/zh/topics/nip-46/) 审批。该版本还包含 Android 备份恢复功能。

### Alexandria {#humansinstitute-alexandria-android}

Alexandria 发布了经第一方签名并公证的 [Mac v0.2.0-build.18](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.18) 应用。面向选定的关注对象，[Build 19 新增了一次性私密书籍与书架快照](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.19)。此类快照同样涵盖书库。已发布的 [v0.2.0-build.20 通用 DMG](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.20) 允许发布者按读者查看私密分享，并在批次失败后继续解析已关注对象的个人资料，但其签名尚未经过独立验证。Android 端[已签名](https://njump.me/nevent1qqsq76lluvglyc6tfx0csmxu26prq3ejl0ce4yehp92ggv8kp36lr6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8ppyrr)的 [v0.7.2 版本](https://github.com/humansinstitute/alexandria-android/releases/tag/v0.7.2)可向 Nostr 关注对象发送一次性私密 EPUB，并通过搜索已知的个人资料名称或公钥来确认收件人。

### Kyrn {#libro-society-kyrn-android}

[Kyrn v1.2.0](https://github.com/LiBro-Society/kyrn-android/releases/tag/v1.2.0) 发布了附带来源证明的分架构 Android APK，提供本地排序的 Nostr 动态流、更新后的消息传输层以及可选启用的 Tor 路由。其私有扩展的互操作性与匿名性声明仍未经过验证。

### nokandro {#betonetojp-nokandro}

在 [v0.35.0](https://github.com/betonetojp/nokandro/releases/tag/v0.35.0) 和 [v0.35.1](https://github.com/betonetojp/nokandro/releases/tag/v0.35.1) 中，内置标签页浏览器新增了按站点划分的 [NIP-07](/zh/topics/nip-07/) 签名权限。[NIP-46](/zh/topics/nip-46/) 登出会移除已保存的配对，签名器则会校验传入请求并保留此前已批准的权限。

### Nostr Vault {#btcforplebs-nostr-vault}

Nostr Vault [v3.5.3-linux](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-linux) 与 Android [v3.5.3-b169](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-b169) 新增了私密书签和[信任网络](/zh/topics/web-of-trust/)实时动态。Linux 版会跳过响应缓慢的中继，且需要内置窗口远程签名器（保存在浏览器中的密钥需手动迁移）。`release/v3.5` 上的开发进展尚未整合至 `master`，其中新增了可选的额外中继检查、[连接前 Never Connect](https://github.com/btcforplebs/nostr-vault/pull/4440) 以及[限定中继防护](https://github.com/btcforplebs/nostr-vault/pull/4493)。随着一项[独立的网页端恢复保护措施](https://github.com/btcforplebs/nostr-vault/pull/4498)合入该分支，“最近删除”仍会保留已保存的副本，但若笔记被标记为曾发送至选定中继，则会阻止网页端对“取消删除”进行签名或发布，同时仍可恢复普通的未标记帖子（该标记无法覆盖其存在之前的旧发送记录）。在同一分支上，网页、Apple 和 Android 端[将未嵌入的事件代码转为链接](https://github.com/btcforplebs/nostr-vault/pull/4494)，并折叠含屏蔽词的子讨论串（同时隐藏已屏蔽的作者）。经模拟器验证的 Android Amber 修复会显示签名器权限，并让[待处理消息保持可重试状态](https://github.com/btcforplebs/nostr-vault/pull/4497)，在解密被拒后解除对较早文本加密消息的阻塞。Apple 与 Android 端的群组动态流每次仅读取单个选定中继，并将撰写的帖子仅发送至该中继（[#4484](https://github.com/btcforplebs/nostr-vault/pull/4484)、[#4485](https://github.com/btcforplebs/nostr-vault/pull/4485)）。内置网状网络在关闭广播且未配置对等节点时，会[停止公开中继列表通告](https://github.com/btcforplebs/nostr-vault/pull/4469)。原生 FIPS 支持在非 80 端口上打开 .fips 站点（[#4462](https://github.com/btcforplebs/nostr-vault/pull/4462)、[#4464](https://github.com/btcforplebs/nostr-vault/pull/4464)、[#4465](https://github.com/btcforplebs/nostr-vault/pull/4465)）。[列表保存](https://github.com/btcforplebs/nostr-vault/pull/4513)在 Never Connect 之外会尝试向索引中继发布（仅凭拒绝无法判定是否成功），并防止依据早于上次本地保存的副本过早完成查询。一项向后移植让 [Apple 端已打开的帖子在讨论串重新分组后得以保留](https://github.com/btcforplebs/nostr-vault/pull/4514)。

### Groundhog / nostrc {#chebizarro-nostrc}

Groundhog [v0.15.0-alpha1](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.15.0-alpha1) 新增了可选启用的 [NIP-17](/zh/topics/nip-17/) 私信智能体活动（涵盖内存中的实时推理和 [Marmot](/zh/topics/marmot/) 群组历史），并让 Grotto 在遭遇单个中继拒绝后仍能继续签名。升级会破坏 0.14.x 的存储兼容性，因此请提前备份旧版存储数据。源码中，Signet 仅针对一次性配对密钥[保存可选权限](https://github.com/chebizarro/nostrc/pull/74)，不涵盖后续连接。在 `master` 上，已配对的 NIP-46 客户端可获得其配置的[重放缓存配额](https://github.com/chebizarro/nostrc/pull/79)，且不会耗尽未配对调用方的配额。

### swarmstr {#chebizarro-swarmstr}

智能体平台 Metiq 可通过 Nostr 将其记忆图谱复制到已配对设备，也支持经由远程签名器完成，桌面端配对与浏览功能则包含在未签名、仅限 Linux 的预发布版 [v0.1.0-alpha.13](https://github.com/chebizarro/swarmstr/releases/tag/v0.1.0-alpha.13) 中。已打标签的源码改进了 [NIP-46](/zh/topics/nip-46/) 签名器互操作性，并为点对点网络传输层 [FIPS](/zh/topics/fips/) 新增了绑定网络接口的网关（[源码差异](https://github.com/chebizarro/swarmstr/compare/v0.1.0-alpha.11...v0.1.0-alpha.13)）。该网关尚未在软件包中得到验证。

### ngit {#danconwaydev-ngit-cli}

[v3.3.1](https://github.com/DanConwayDev/ngit-cli/releases/tag/v3.3.1) 中的作者身份与维护者授权校验保护了 ngit 识别已应用 Git 提案的机制，同时远程签名器现可再次通过需认证中继正常工作。

### Nevermore {#derekross-nevermore}

[Nevermore v1.0.23](https://github.com/derekross/nevermore/releases/tag/v1.0.23) 新增了针对陌生作者的用户视角 TrustR 排名及可选的 [NIP-85](/zh/topics/nip-85/) 回退机制。可取消的刷新会保留先前的覆盖范围。[v1.0.24](https://github.com/derekross/nevermore/releases/tag/v1.0.24)–[v1.0.25](https://github.com/derekross/nevermore/releases/tag/v1.0.25) 区分了小数分值与 0–100 分值，并拒绝无效范围。启动时，已保存的排名会在联系人列表返回前先行加载。v1.0.25 之后的 main 分支提交新增了面向尚未关注作者的[个人 TrustR 发现栏](https://github.com/derekross/nevermore/commit/76b03b7c03169593533f90ad4d89ff6e2239de38)，以及可读取完整、经 TrustR 签名的已发布用户或笔记排名的[桌面端/Android 信息栏](https://github.com/derekross/nevermore/commit/385e66e99b20544d7185428bc7df284862ed44bc)。每份已发布排名仅作用于其所属信息栏，用于提供这些用户的帖子或相应笔记。

### Feather {#dergigi-feather-desktop}

Feather Desktop [v0.172.0](https://github.com/dergigi/feather-desktop/releases/tag/v0.172.0) 与 Feather Android 的[签名发行版](https://njump.me/nevent1qqsdwl790k54jhjm49m6vulcrs4nfqfrg8lga8z9cvg226hgtfz7ahgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkdl47y2)在通过已连接的 [Nostr Wallet Connect](/zh/topics/nip-47/) 钱包支付笔记内固定金额闪电网络发票前，均要求先经过单独确认。两者还允许用户在不重复付款的前提下查询状态不明的支付结果，并可在讨论串和通知中逐条显示疑似垃圾回复。

### Sidecar {#dmnyc-sidecar}

Sidecar [v1.22.0](https://github.com/dmnyc/sidecar/releases/tag/v1.22.0) 和 [v1.22.2](https://github.com/dmnyc/sidecar/releases/tag/v1.22.2) 推出了跨账号中继、可随草稿保存的 [NIP-36](/zh/topics/nip-36/) 警告与标签，并采用无重定向的 [NIP-05](/zh/topics/nip-05/) 校验。该扩展保持钱包与恢复操作的显式授权，并限制无人值守的删除签名。未发布的 `main`（[#939](https://github.com/dmnyc/sidecar/pull/939)、[#940](https://github.com/dmnyc/sidecar/pull/940)、[#941](https://github.com/dmnyc/sidecar/pull/941)、[#942](https://github.com/dmnyc/sidecar/pull/942)）新增了加密的 Zap Cooking 草稿，以及对可识别 zap 打赏者的表情回应。此外，它还支持[将已解析的帖子（含粘贴链接）在回复与引用之间切换](https://github.com/dmnyc/sidecar/commit/aeb38e1641b3b6660a7484a784d7b02c9acbbbda)，但带有单独粘贴引用的回复除外。

### NosTube {#flox1an-nostube}

桌面端 [v0.0.11](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.11) 可将本地文件夹与 Nostr 音频配对。其基于本地中继的 [Negentropy](/zh/topics/negentropy/) 音频同步会保留播放队列与播放进度。[v0.0.12](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.12) 排除了仅限预览和付费墙后的节选片段。已签名的 [nostube BETA](https://nostu.be) [0.0.7](https://njump.me/nevent1qqs9d0jpqm5tz9kc3rtsy35n070yvxymd56y6wqyal5l9atrd8l7xhcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkz7waez) 更新了 [Android 原生安装包](https://github.com/flox1an/nostube-android/commit/e4bfc3735734c2a0f0218706df0c8b0d57770555)，带来直播实时边缘流播放与频道直播状态标识。该版本还新增了带 zap 高亮的中继聊天。[已合并至 dev](https://github.com/flox1an/nostube/commit/b3139ba49868ca163c6f8bcdfba069d6c1a6977a) 且带有 git 标签 [v0.2.115](https://github.com/flox1an/nostube/tree/v0.2.115) 的网页端源码新增了 [NIP-65](/zh/topics/nip-65/) 发件箱路由，但目前既无公开发行版，也未经过部署验证。这份源码还包含发布投递追踪器与聊天内嵌媒体。

### Cambium {#forgesworn-cambium}

Cambium 是 Heartwood 硬件签名器的 Android 配套应用。[v0.9.2](https://github.com/forgesworn/cambium/releases/tag/v0.9.2) 可跨已配对中继并发发送请求，并让授权确认界面随网站当前请求同步更新。

### Kithmoot {#forgesworn-kithmoot}

桌面端 Kithmoot [v0.1.294](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.294) 新增了面向另外三个 npub、不依赖链接或快照的房间，[v0.1.295](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.295) 则默认采用 Soapbox [Blossom](/zh/topics/blossom/) 上传。所有者自运营的 Wildbloom 接入引导随 [v0.1.298](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.298) 推出。[v0.1.304](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.304)–[v0.1.307](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.307) 为较旧房间提供默认中继，并在更新与清理期间容忍无响应的中继。所有者密钥负责续期节点访问权限。Android 端 [v0.6.268](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.268) 会保留节点房间封装密钥，使新房间在后台续期前即可打开，并在重新打开或凭据续期时修复缺失密钥。[v0.6.269](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.269) 对公开聊天中继的洪泛流量进行限速，并停止为已屏蔽联系人拉取新的个人资料或附件。此前已缓存的文件仍可使用。[v0.6.270](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.270) 将公开 Blossom 默认设置引入 Android 端，并在房间保持开放且切换为仅审批加入时，复用同一已签名事件来重试未确认的房间密钥轮换。自托管 Wildbloom 上传配置随 [v0.6.273](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.273) 登陆 Android 端并支持按设备准入，[v0.6.276](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.276) 则新增可选开启的设置，以便在离开或移除房间时请求删除该手机上传至存储的内容。删除重试在重新打开后仍会继续，离开房间时等待中的消息也会保留其附件。群组模式存储仅经过单元测试。[v0.6.280](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.280) 会通告新添加的房间中继，但仅在收到房间既有中继的确认回执后才确认该通告。此外，它还会显示各房间独立的中继状态，以及哪些旧中继未予确认。[Android 签名版](https://njump.me/nevent1qqs240vjejahtyedse5t8aee5z7tzc79lsp6kx9t3yvccatt3ayc3rqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwxjgzv) [v0.6.282](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.282) 针对已结束且仍保留记录的近场及互联网房间，会在房主在线时重试作废邀请。更早移除的房间无法修复。[v0.6.284](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.284) 允许房主在分享链接的同时分享近场码，并结合蓝牙门控加入与三分钟的托管端准入。该版本未经手机对手机测试。[PR #661](https://github.com/forgesworn/kithmoot-android/pull/661) 于十二月30日合并至未发布的 Android `main`，可在密钥变更、成员移除或房间关闭期间蓝牙重启时恢复近场房间托管。维护者表示，其已使用签名构建在两部实体手机上测试了这些流程。成员必须在房主离开前建立连接才能收到房间关闭通知，且目前未观察到正式版 v0.6.285 标签。

### Amber {#greenart7c3-amber}

在 [v7.3.0](https://github.com/greenart7c3/Amber/releases/tag/v7.3.0) 中，Amber Android 签名器将接入流程默认设为手动审批，并通过 APK 证书识别 [NIP-55](/zh/topics/nip-55/) 调用方。该版本让按 kind 设定的规则优先于宽泛信任，并允许用户撤销完全信任。排队的 bunker 请求会在十分钟后过期，同时也遵循 [NIP-40](/zh/topics/nip-40/) 过期标签。桌面端则新增了沙盒化的 Linux Flatpak 软件包。

### Hushroom {#hivetalk-hushroom}

Hushroom [v0.1.5](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.5) 至 [v0.1.6](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.6) 无需退出登录即可将不同身份隔离于加密存储中，并新增可配置的 [NIP-50](/zh/topics/nip-50/) 搜索与直接加入检查。[v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.7) 发布了已签名的 arm64 [Android alpha 版](https://github.com/HiveTalk/hushroom/pull/62)，支持后台同步和附带中继信息的 Amber 二维码 URI，不过真机语音通话未经验证。[ios-v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/ios-v0.1.7) 将面向 iOS 16+ 的 iPhone 预览版 IPA 更新至未签名的 [build 2](https://github.com/HiveTalk/hushroom/commit/8043074fb48b91f5740f29a3861bd2168f25e449)，收录于供 AltStore Classic 或 SideStore 使用的[项目源](https://github.com/HiveTalk/hushroom/blob/8043074fb48b91f5740f29a3861bd2168f25e449/ios/source.json)，并修正了通话音频问题（维护者已通过 USB 安装检查）。桌面端 [v0.1.8-rc.1](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.8-rc.1) 新增了带附件的群组转发功能，但尚未经过端到端测试。

### Ambulando {#humansinstitute-ambulando-android}

Ambulando [v0.9.215](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.215) 要求已安装的 nsite 每次按 [NIP-44](/zh/topics/nip-44/) 与对端进行加解密时都须获得批准，同时保持自加密权限独立。

### Iris Market {#irislib-iris-market}

Iris Market [v0.1.5-alpha.2](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.2) 新增了包含托管与配送员角色的分阶段 alpha 订单流程。这些流程包含状态同步与加密附件。[v0.1.5-alpha.3](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.3) 恢复了遇到无法读取的商品条目时的正常启动，并可在不等待无响应中继的情况下渲染商品列表。

### Nosnya {#kojira-nosnya}

[截至 0.9.0 的 Android 版本](https://github.com/kojira/nosnya/releases/tag/android-v0.9.0)带来了讨论串、置顶、经校验的 zap 回执以及 [NIP-42](/zh/topics/nip-42/) 认证，但不包含推送功能。[由维护者运营的 F-Droid 仓库](https://kojira.github.io/nosnya-fdroid/)面向 arm64 Android 10+，提供添加仓库的链接、二维码以及仓库指纹，并将照片网格补丁版 0.10.0 列为最新版本。在 UnifiedPush 方面，已合并的[服务端 PR #180](https://github.com/kojira/nosnya/pull/180) 新增了 Web Push 支持，且无需对未变更的注册重新签名（生产环境可用性尚未核实）。未合并的 [Android PR #181](https://github.com/kojira/nosnya/pull/181) 则提议实现不依赖 Google 推送的接收器。据作者报告，测试仅覆盖了 Android 13 模拟器上的 ntfy。在维护者指明的 iOS TestFlight 0.57.6(250) 版本中，源码会[清理 LRU 缓存帖子](https://github.com/kojira/nosnya/pull/176)，在超出 80%（按 512 MiB 计）时降至 60%，并保留活跃账号字段。公开 TestFlight 的可用性尚未核实。

### lawalletio/lawallet-nwc {#lawalletio-lawallet-nwc}

[v2.13.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.0) 版本默认拒绝私有地址的 NWC 中继，加固已配置的登录来源，替换旧的配对卡令牌，并恢复遗漏的钱包中继事件。补丁 [v2.13.1](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.1) 修复了首次运行配置，并在钱包存有余额或无法读取时对账号删除进行确认。

### Noscat {#letdown2491-noscat}

Noscat [v0.12.0](https://github.com/Letdown2491/noscat/releases/tag/v0.12.0) 允许已更新的对端通过加密点对点传输查看或控制 Wayland 桌面和 Android 设备，不经过公共中继，且需分别主动授予权限。已升级的对端还会将服务名称限定于已授权设备（[桌面端](https://github.com/Letdown2491/noscat-desktop/releases/tag/v0.12.0)、[Android](https://github.com/Letdown2491/noscat-android/releases/tag/v0.12.0)）。

### Satori Android {#letdown2491-satori-android}

Satori Android [v1.11.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.0) 会在应用重新打开后，收取关闭期间到达的公开 Scruple eCash 打赏。[v1.11.1](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.1) 修复了原始发送者归属问题，并防止无响应的铸币厂阻塞其他铸币厂。在 [v1.10.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.10.0) 中，应用会从受支持的图片及 MP4/MOV 上传文件中清除位置与身份识别元数据。该版本要求私信必须获得中继确认，并独立对各收件箱中继进行补齐同步。

### Satori Desktop {#letdown2491-satori-desktop}

Satori Desktop [v0.22.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.22.0) 在闪电网络之外新增了实验性的 Scruple eCash 打赏功能，并将打赏排入队列，待应用重新打开时接收领取。

### lava89 {#lkjsxc-lava89}

截至 [v0.4.283](https://github.com/lkjsxc/lava89/releases/tag/v0.4.283) 的版本带来了带票数总计的 [NIP-88](/zh/topics/nip-88/) 投票与按类型划分的中继/本地搜索，以及基于指针中继的引用回退和帖子加载前的 zap 目标检查。在 [v0.4.287](https://github.com/lkjsxc/lava89/releases/tag/v0.4.287) 中，编辑器会[保留上传失败的 Blossom 附件](https://github.com/lkjsxc/lava89/commit/1c684a517bd4a449187c1858e4f54388e5763c27)并分组显示错误，提供重试选项，并在切换有效时提供可用的备用服务器。Android 版可与旧应用并存安装，并支持受密码保护的导出与导入。桌面版会在首次启动时复制先前数据，浏览器存储则会继续保留。

### lava89lib {#lkjsxc-lava89lib}

只读页面可使用 [`lava89lib/read`](https://github.com/lkjsxc/lava89lib/pull/7)（见 [v0.6.0](https://github.com/lkjsxc/lava89lib/releases/tag/v0.6.0)），无需发布或登录中继即可校验每条事件。发行说明称，gzip 压缩后的启动文件约为 314 kB，完整入口则为 463 kB。

### ehagaki {#lokuyow-ehagaki}

ehagaki [v1.38.0](https://github.com/Lokuyow/ehagaki/releases/tag/v1.38.0) 可在重连时恢复中继保留的登录或签名响应。随后的 npm 包 [keytten](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten) 与 [keytten-core](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten-core) 0.6.0 重命名了签名器中继选项，并公开了签名能力。两者均新增了结构化错误。已合并源码让嵌入式 AnyZap 可在可见的 Nosskey 审批下为 kind-9734 zap 请求[复用符合条件的登录状态](https://github.com/Lokuyow/ehagaki/pull/868)，同时也支持在中继与时间限制内[分页获取回应计数](https://github.com/Lokuyow/ehagaki/pull/865)以突破单批上限（发帖历史保持不变）。

### NostrShot {#mariusschober-nostrshot}

NostrShot [v2.0.0](https://github.com/mariusschober/NostrShot/releases/tag/v2.0.0) 支持向所有已配置的中继发布内容，并提供逐中继的确认回执。该版本还新增了发布前可选的设备身份验证，并要求在备份密钥前先通过验证。

### Marmot Agents {#marmot-protocol-marmot-agents}

[v0.2.0 版本](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.2.0)采用 MDK 0.25，允许所有者过滤群组路由与可见性，并支持 Codex 文件及引用附件。该版本还新增了 [OpenClaw v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/openclaw-v0.2.0) 选项与提醒功能，并将 [Hermes v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/hermes-v0.2.0) 和 OpenClaw 的跨聊天查询限制在所有者私信范围内。已合入 `master` 的改动会[加密存储状态](https://github.com/marmot-protocol/marmot-agents/pull/664)并[包含回应](https://github.com/marmot-protocol/marmot-agents/pull/580)。一项[开放中的 Pi 附件提案](https://github.com/marmot-protocol/marmot-agents/pull/679)拟允许 Pi 代理以内联方式接收受支持的图片，并打开单独暂存的聊天附件，同时每个容器仅以只读方式挂载该聊天的文件。

### Marmot Protocol (mdk) {#marmot-protocol-mdk}

稳定版 [MDK v0.25.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.25.0) 推出了逐中继恢复与可达性诊断功能，需要协同进行[绑定/二进制文件与数据库迁移升级](https://github.com/marmot-protocol/mdk/blob/v0.25.0/docs/integration/0.25.0.md)。预发布版 [v0.26.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.2) 在 [v0.26.0-rc.1](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.1)（包含支持 [NIP-77](/zh/topics/nip-77/) 断连中止的有界历史，以及未打开邀请的联网前媒体拦截）的基础上，引入了请求前断连不可达判定与统一的 KeyPackage 删除机制，并推迟已暂停的提交（[PR #5141](https://github.com/marmot-protocol/mdk/pull/5141)，配合 [PR #5238](https://github.com/marmot-protocol/mdk/pull/5238) 和 [PR #5239](https://github.com/marmot-protocol/mdk/pull/5239)）。其中还新增了[延迟到达恢复](https://github.com/marmot-protocol/mdk/pull/5251)（跳过已导入的历史记录）以及[关联设备恢复基础工作](https://github.com/marmot-protocol/mdk/pull/5282)。[受限恢复配置](https://github.com/marmot-protocol/mdk/pull/5243)会将当前账号的中继限制应用于查询、已批准的修复、收件箱自动重试与目标预览，同时将隐式索引器排除在后续缓存的引导路由之外。未发布的 `master`（位于 `rc.2` 之后，客户端/White Noise 界面及 `rc.2` 交付未经验证）新增了受信任设备[群组修复](https://github.com/marmot-protocol/mdk/pull/5294)与默认 HTTPS [头像策略](https://github.com/marmot-protocol/mdk/pull/5289)。该策略适用于已接受的聊天、已关注的个人资料或已缓存的点击批准，对未关注的待处理或已结束聊天加以限制，同时保持加密附件与 HTTPS 防护不变。在 `master` 上，[PR #5298](https://github.com/marmot-protocol/mdk/pull/5298) 与 [PR #5300](https://github.com/marmot-protocol/mdk/pull/5300) 新增了需经同意且受速率限制的有界自动修复能力，在常规 epoch 缺口修复耗尽后，可从健康的关联设备获取修复。Swift/Kotlin UniFFI 与 C ABI 均公开了手动请求与恢复状态。CLI 命令同样支持这些功能，但要求 `wnd` 守护进程处于运行状态。另有一份处于开放草案阶段的 [kind-479 恢复提案](https://github.com/marmot-protocol/marmot/pull/574)，仅限于关联设备群组，拟允许健康的同级设备授权恢复停滞副本，同时将时机与界面交由实现方决定，目前尚未确立一致性规范。

### earthly {#moogmodular-earthly}

Earthly [v0.2.3](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.3) 新增了 [NIP-32](/zh/topics/nip-32/) 分类体系筛选器，以及用于地图演示的项目自定义 Time Map 事件类型。随后的 [v0.2.4](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.4) 改进了原生 Story 与 Time Map 的构图取景，并将叠加图层的作用范围限定到每个步骤。

### worms {#negr087-worms}

Wormstr [v1.0.28](https://github.com/Negr087/worms/releases/tag/v1.0.28) 新增了可选的 kind-30078 数据以跨设备同步战役进度，并在发布的结果中提及所有玩家。

### iolite {#nogringo-iolite}

截至 [v0.2.0](https://github.com/nogringo/iolite/releases/tag/v0.2.0) 的 Android 与桌面端构建分离了 [NIP-17](/zh/topics/nip-17/) 历史记录与草稿/已读状态的密钥，并提供发票与 ecash 卡片、本地签名器交接及一次性 bunker 提示。[v0.3.0](https://github.com/nogringo/iolite/releases/tag/v0.3.0) 带来了[同步与加密文件修复](https://github.com/nogringo/iolite/commit/fab149bc503195a1b2956889fddef97fc7b21876)，在查询 Agate 前优先搜索已知聊天与关注列表，并结合经域名确认的地址。新设备可从两家运营方恢复独立加密的附件（每周执行数据丢失检查），但不包括自动消失消息与未接受的请求。在打包发布版本之外，Web 构建 49（[十二月30日 11:18 UTC](https://github.com/nogringo/iolite/actions/runs/52735365082/job/163225750989)）[自托管 Flutter 渲染器与备用字体](https://github.com/nogringo/iolite/commit/ab9ab357ddd701b9893587afc0ea17f929dcd237)，降低了这款密钥处理客户端对 Google CDN 的依赖。该构建还[将私信中的公开 Nostr 引用渲染为卡片](https://github.com/nogringo/iolite/commit/1e6678094ad04c9db9d2750d7dbc61de443ccb00)（不从发送方提供的中继自动抓取，仅通过索引器查询已知名称）。需经用户主动操作，卡片才会通过受支持的应用或 njump 打开。

### NostrFace {#nostrface-nostrface}

NostrFace [v0.7.0](https://github.com/nostrface/nostrface/releases/tag/v0.7.0) 为采用 Blossom 分发资源的静态 Hugging Face Space 镜像新增了[目录](https://nostrface.co/spaces)与 [NIP-5A](/zh/topics/nip-5a/) 发布路径，并附带一份 Smol Training Playbook 的[已签名 NIP-5A 记录](https://njump.me/efb63894773078711ba6d258ff80930c78b3f63e42ceb62c7791652cc3c07038)。

### Nostur {#nostur-com-nostur-ios-public}

Nostur [1.37.0](https://github.com/nostur-com/nostur-ios-public/releases/tag/1.37.0) 新增设备端快照，可将受限帖子保留在本地，并让私密回复需手动启用，同时加入了支持可选信任网络过滤的多标签分栏。重新显示的帖子会在不同设备和账号间计为未读，即便在已读过的设备或账号上也是如此。未发布的 `main` 在执行多项发布操作前会等待关注列表加载，除非所查询的中继确认该列表不存在（[#99](https://github.com/nostur-com/nostur-ios-public/pull/99)、[#97](https://github.com/nostur-com/nostur-ios-public/pull/97)）。当前置中继提示解析失败时，[2a421fd](https://github.com/nostur-com/nostur-ios-public/commit/2a421fdad01d468d34f1d229c9e336034ecf638f) 会依据持久化的连接统计数据，在排除本地或认证中继的同时，也排除报错的写入中继。它会优先选用观测到正常可用的中继，并可能省略该提示。

### PhantomBot {#phantomyard-phantombot}

PhantomBot [v1.1.563](https://github.com/phantomyard/phantombot/releases/tag/v1.1.563) 至 [v1.1.566](https://github.com/phantomyard/phantombot/releases/tag/v1.1.566) 将 TypeScript 引擎迁移至 Rust，并支持导入桌面端 PhantomChat 的登录信息与聊天记录，除非同一密钥通过验证，否则保留原有状态。桌面端与 CLI 预发布版 [v1.1.572](https://github.com/phantomyard/phantombot/releases/tag/v1.1.572) 允许定时任务与循环流程通过 @提及 委派工作，并在现有交接限制内，于基于 Nostr 的目标群组中管理团队成员。PhantomBot [v1.1.574](https://github.com/phantomyard/phantombot/releases/tag/v1.1.574) 发布了面向各平台的公开二进制文件，并附带基于中继的群组输入状态提示，用于指示正在进行的后台智能体运行。

### Vector {#vectorprivacy-vector}

Vector 在 [v0.6.0-19](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-19) 中开放了重写版本的公开 Beta 预览，提供消息搜索与论坛频道功能。截至 [v0.6.0-22](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-22) 的后续 Beta 构建新增了论坛投票与游戏覆盖层。这些构建还加入了针对慢速签名器的重试机制，以保留无法读取的消息。

### cordn-kmp {#vitorpamplona-cordn-kmp}

[v1.9.0](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.9.0) 的 Wasm 编译目标让 Amethyst 网页应用能够使用 [Cordn](/zh/topics/cordn/) 群组。版本 [v1.8.1](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.8.1) 会在封装前先追赶同步进度，并加入按群组独立的有序发件箱。此外，它还能与支持相应功能的协调器协商输入状态和在线状态。

### Marmot KMP {#vitorpamplona-marmot-kmp}

版本 [v3.9.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.0) 可读取 White Noise 贴纸引用，同时处理 MDK 0.24 的投票撤回与同秒内的投票修改。该版本还对齐了系统行与私聊分类，[v3.9.1](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.1) 则搭配 Quartz 2.41.0。较早的 [v3.8.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.8.0) 对外开放了发件箱更新，并能恢复延后的设备组任务，既不会重复签发 KeyPackages，也不会丢弃待补齐的历史记录。

### Quartz {#vitorpamplona-quartz}

[v2.40.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.40.1) 至 [v2.43.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.0) 新增个人收件箱、私密、[NIP-17](/zh/topics/nip-17/) 及认证 [Blossom](/zh/topics/blossom/) 策略，同时加入 Kotlin/Wasm [NIP-07](/zh/topics/nip-07/) 签名与 [NIP-70](/zh/topics/nip-70/) 中继服务端保护，并修复了重放和空闲关闭问题。自 v2.42.0 起，远程签名开始[等待响应订阅](https://github.com/vitorpamplona/quartz/pull/234)。到了 [v2.43.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.1)，针对监听器启动前抵达的情况，Quartz 会[保留早到的存储事件结束通知](https://github.com/vitorpamplona/quartz/pull/242)，避免触发初始回退延迟。已打标签的 [v2.44.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.44.0) 在 Quartz 中实现了 [Catallax kind 33400 至 33402](https://github.com/vitorpamplona/quartz/pull/245)，以支持与 grantless.org、canvasstr.org 及参考客户端互操作。该实现在引入众筹目标和仲裁者费用的同时保留外部字段，并包含原始资助方条款控制，以及经授权仲裁者/执行者副本上的角色状态。

### Ditto {#soapbox-pub-ditto}

Ditto [v2.46.16](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.16) 允许 Android 端在缺少可用签名器时冷启动，并发布高亮评论的信息流与提及标签。版本 [v2.46.17](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.17) 会[对每个文件仅提示一次](https://github.com/soapbox-pub/ditto/commit/c4cf21179f4ba1f4edb01141b343d9433270de4b)，覆盖各个 [Blossom](/zh/topics/blossom/) 服务器，同时改进 Primal 媒体支持，首次加入表情包，并在复制事件 ID 时附带中继提示。[v2.46.17 之后的源码](https://gitlab.com/soapbox-pub/ditto/-/commit/b52ca3e9ce5417515158da3d72cf03424efb5256)（上线情况尚未核实）通过空的 kind 30078 记录并移除个人资料中的地址，清除已删除的 Monero 钱包，同时提示中继仍可能保留加密副本。

### BLOCK 21 Launcher {#block-21-launcher}

[BLOCK 21 Launcher](https://gitworkshop.dev/npub1game7p6056vxdqc8vvtcs69fn9mytxye8u4yv4w44629pltmht5qv5956k/relay.ngit.dev/block21-launcher) 1.3.3 发布了早期的 Linux 与 Windows 版本，包含经签名的 [NIP-82](/zh/topics/nip-82/) 记录与独立的游戏发布记录（[1](https://njump.me/nevent1qqs0hpxnuxldt0rhmlpwayvyx6mw8cslfl73ad5qadp7dkhurr7grqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgw9e7vy)、[2](https://njump.me/nevent1qqsxjr73qhzrtgy9xs0ldzcky45eccff6mz3ff7cqandvu7wj66rgqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgh6jhkq)）。源码会在安装或更新前校验分片哈希。

### Fire Wisp {#mptfire-firewisp-web}

Fire Wisp 网页端 `main` 源码新增了 [Marmot 群聊](https://github.com/mptfire/firewisp-web/commit/aa7cc41a60d74fee59fc7bfe4c50cab8275b21ad)（保留多成员历史记录，提供 Cordn 入口），以及[直播活动导流与 Zap 目标](https://github.com/mptfire/firewisp-web/commit/7a600d7f1471c961f02ca4eeadd66025d765a836)，同时修复了直播评论的回复串联问题，并让 NWC 在中继 ACK 超时后继续等待。Android 端已发布的 [v1.3.18 APK](https://github.com/mptfire/wisp/releases/tag/v1.3.18) 通过论坛功能将私信和聊天室与 NIP-7D kind 11 论坛主题帖及 NIP-22 kind 1111 回复区分开来。该版本支持在可选的预置中继或自定义中继上进行中继认证与受限发布，同时在文档中说明了可选启用的 NIP-85 提供方断言。[截至 v1.3.19 的各版本](https://github.com/mptfire/wisp/releases/tag/v1.3.19)新增可选的 Scruple eCash 打赏功能以及带离线 [Blossom](/zh/topics/blossom/) 缓存的街机包。优先采用对等中继上较新关注列表的机制，也能防止写入过期的 kind 3 事件。[v1.3.20](https://github.com/mptfire/wisp/releases/tag/v1.3.20) 支持离线验证 Scruple 打赏，新增打赏通知界面，可识别信息流与个人资料中的 kind 16 转发，让信息流避开专用私信中继，并遵循只读偏好设置。

### Lievik {#jooray-lievik}

Lievik [android-v1.2.0](https://github.com/jooray/lievik/releases/tag/android-v1.2.0)（[已签名版本](https://njump.me/nevent1qqsps3vdl5e49vx2j3zypu9av30fe9y8ht0q7z8u2ta6nhvckkt4ecsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkc5xenq)）将关于同一内容的 Nostr 笔记与 RSS 条目合并为一张卡片，共享评分和状态。针对该内容的聊天公告也会并入同一张卡片。

### Tansu {#oluengo-tansu}

[Tansu v0.5.0](https://github.com/oluengo/tansu/releases/tag/v0.5.0) 新增了账户活动检查与已签名事件 JSONL 导出，只读账户同样支持。该版本可显示哪些已配置的中继保留了事件，其 Android 版本允许连接私有地址中继，包括受支持的本地和 Tailscale 配置。[v0.5.5 版本](https://github.com/oluengo/tansu/releases/tag/v0.5.5) 增加了本地已签名关注列表导出，以及完整恢复或仅恢复缺失项的功能。[v0.5.7 版本](https://github.com/oluengo/tansu/releases/tag/v0.5.7) 支持读写带集合 ID 的 Usus 分片备份。保存中途中断时，系统会将其报告为不完整，并从显示的备份中排除残留数据。被替换的副本会先移至回收站。[Usus v3.19.0](https://github.com/oluengo/usus/releases/tag/v3.19.0) 推出了 Tansu v0.5.7 所采用的抗中断 Nostr 备份格式。写入中断时，此前的完整备份仍保持完好，而早于 v3.19.0 的 Usus 版本无法读取该新格式。在 [Tansu v0.5.9](https://github.com/oluengo/tansu/releases/tag/v0.5.9) 中，公开 Zap 页面会连同原笔记一起展示付款方和收款方。总额统计会查询额外中继和 Zap 引用的中继，并附带覆盖可能不完整的提示。

### grain {#0ceanslim-grain}

Grain [v0.9.0](https://github.com/0ceanSlim/grain/releases/tag/v0.9.0) 修复了请求丢失导致的历史同步缺口，并阻止重复的可替换事件删除已存储的副本。保留机制在域名故障期间会沿用已缓存的授权列表，且在未加载到任何列表时跳过受保护的清理操作。

### nosvelte {#akiomik-nosvelte}

nosvelte [v0.6.2](https://github.com/akiomik/nosvelte/releases/tag/v0.6.2) 会拒绝 ID 不匹配的事件，修复基于请求的 Hook 与组件使其能发起中继订阅，并在中继连接状态 Hook 中为每个键仅保留最新值。

### Cashu.me {#cashubtc-cashu-me}

Cashu.me 在 [0.4](https://github.com/cashubtc/cashu.me/releases/tag/0.4) 版本中处理了 NWC 连接断开和并发请求，整合了 npub.cash 闪电地址集成，并新增了实时 Zap 更新。

### diVine {#divinevideo-divine-mobile}

[diVine 1.0.50](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.50) 支持将系列作品导出至 Android 相册，而其带标签的 Android 源码将 [精选列表描述](https://github.com/divinevideo/divine-mobile/pull/12640) 保存在 [NIP-51](/zh/topics/nip-51/) 标签中且不在事件正文中重复存放，并为已发布的系列分集添加 [创作者证明](https://github.com/divinevideo/divine-mobile/pull/12258)。未发布的 `main` 包含默认关闭的 `privateVideos`（经开发环境测试，未经生产环境测试），用于仅限创作者的上传与 [可恢复片段](https://github.com/divinevideo/divine-mobile/pull/12772)。此外，它还保护 [加载初期的个人资料与 NIP-05 编辑](https://github.com/divinevideo/divine-mobile/pull/12827)，暂缓 [个人资料保存](https://github.com/divinevideo/divine-mobile/pull/12786) 以等待所有中继，防范过时的 kind-0 事件，修复 [Blossom 分片重试、续传与删除时取消](https://github.com/divinevideo/divine-mobile/pull/12816)，并 [先于视频获取删除事件](https://github.com/divinevideo/divine-mobile/pull/12820)。重启并联网后，应用会 [重试未发布的关注与取消关注](https://github.com/divinevideo/divine-mobile/pull/12807)，通过中继检查与删除 [协调跨设备转发](https://github.com/divinevideo/divine-mobile/pull/12787)（读取结果不确定时可能产生重复），并在打开且联网时 [重试用户列表中继](https://github.com/divinevideo/divine-mobile/pull/12780)，重连时维持实时订阅。其 [设备身份切换](https://github.com/divinevideo/divine-mobile/pull/12750) 会先保留可读的旧密钥，[远程签名器切换](https://github.com/divinevideo/divine-mobile/pull/12753) 则保留本地密钥。对于新排期的视频，[音频与字幕会保持暂存](https://github.com/divinevideo/divine-mobile/pull/12777) 至发布之时，但这仅适用于具备相应能力的中继（未经生产环境验证），否则会在视频上线后重新打开时发送。

### njump {#fiatjaf-njump}

njump [v0.3.1](https://github.com/fiatjaf/njump/releases/tag/v0.3.1) 将缺失个人资料的缓存时间从六小时缩短至一分钟，并将访客提供的媒体和中继目标限制为公网地址，同时保留运营者所配置中继的可达性。打包问题已在 [v0.3.2](https://github.com/fiatjaf/njump/releases/tag/v0.3.2) 中修复。

### Avestruz {#glima-avestruz}

[v0.1.9](https://github.com/glima/avestruz/releases/tag/v0.1.9) 的个人资料页面允许读者无需选中笔记即可发起用户级 Zap，并显示编码了该资料 Nostr URI 的二维码，便于分享密钥。

### Citrine {#greenart7c3-citrine}

Citrine 稳定版 [v3.4.2](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.2) 会立即为新添加的静态 Web 客户端提供服务，并在重启后保留这些客户端。该版本还修复了存储和清理过程中的事件过期处理。未发布的 `master` 新增了 [备份控制项](https://github.com/greenart7c3/Citrine/commit/c970846bfd9a669203a4992f4562a4b01df77d90)，支持按天执行数据库备份，也可选择按周或按月备份，并提供可选的保留设置。

### Nalgorithm {#jooray-nalgorithm}

Nalgorithm Android [1.0.5](https://github.com/jooray/nalgorithm/releases/tag/android-v1.0.5) 会忽略格式错误的关注列表条目，同时保留正常条目。该版本还会跳过单条无效互动。

### XMRadar {#kyc-rip-xmradar}

XMRadar [v0.6.27](https://github.com/KYC-rip/xmradar/releases/tag/v0.6.27) 允许用户在编辑器中附加 MP4、WebM 视频及 MOV 文件，均通过 [Blossom](/zh/topics/blossom/) 完成。该打包版本还包含引用支持。

### Hanami {#letdown2491-hanami}

Hanami 已发布的 [v0.14.1 版本](https://github.com/Letdown2491/hanami/releases/tag/v0.14.1)更新了 [Blossom](/zh/topics/blossom/) 服务器，使其同时接受 URL 安全与标准 base64 身份验证令牌。[Hanami v0.14.2](https://github.com/Letdown2491/hanami/releases/tag/v0.14.2) 保留了该解码器，同时另行收紧上传与备份授权，并在其他所有者删除自己副本时保留用户的镜像副本。

### Linky {#linky-fit-linky}

[linky-v26.12.4](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.4) 新增了联系人提及、群组条目分享、引用跳转，以及由中继自行决定是否执行的已签名账户删除请求。[已合并至 main 分支](https://github.com/linky-fit/linky/pull/1032)的改动保留了补拉收件箱页面，在收到单次确认后即推进发送，替换陈旧套接字，应用延迟到达的闪电网络地址，并新增原生 iOS 签名与验签支持。一份[开放中的 PR](https://github.com/linky-fit/linky/pull/1038) 提议将草案 kind 24141 用于 Nostr 代理支付，让联系人先查看并接受报价，随后被选中的联系人再接收私密银行付款说明。目前仅展示了本地合成测试，未宣称进行过真实资金运行或获得采用，且[上游受理](https://github.com/linky-fit/linky/issues/1039)另行跟踪。

### Transponder {#marmot-protocol-transponder}

[transponder-v0.4.0](https://github.com/marmot-protocol/transponder/releases/tag/transponder-v0.4.0) 版本会在最长五分钟内重试失败的 APNs 与 FCM 投递，在负载或中断情况下保持入口与服务商队列继续处理有效触发器，并在启动时校验中继 URL。升级的运维人员应轮换此前包含在中继 URL 中的密码。

### Haps {#mmalmi-haps}

Haps [v0.1.45](https://github.com/mmalmi/haps/releases/tag/v0.1.45) 推出了默认加密且压缩的目录上传功能，并支持16张作者截图。后续的 [v0.1.46](https://github.com/mmalmi/haps/releases/tag/v0.1.46)（桌面端二进制文件）允许已安装的零审计版本在默认阈值下更新或回滚，同时保留全新安装、已审计安装、更严格阈值、警告及已屏蔽发布者的检查机制。

### Equinox {#newrizen-equinox}

截至 [v2.1.2](https://github.com/newrizen/equinox/releases/tag/v2.1.2)，Equinox 新增了通知信息流（含未读标识与原帖链接）以及应用内和外部提醒。[v2.1.4](https://github.com/newrizen/equinox/releases/tag/v2.1.4) 版本在 Nostr 上同步加密的应用专属发布者关注列表，便于重装后恢复且不会删除中继条目。该版本还会重试遗漏的收藏项，并保留同步过程中的变更。

### Readstr Desktop {#privkeyio-readstr-desktop}

桌面端版本 [v0.5.1](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.1) 和 [v0.5.2](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.2) 在某一事件类型被拒绝时重试受支持的事件类型，并在中继设有上限时拆分大型过滤器，从而保持跨客户端状态同步。

### Granary {#snarfed-granary}

Nostr 集成需要 `nostr` 可选依赖（见于 [v13.0](https://github.com/snarfed/granary/releases/tag/v13.0)）。转换过程会保留引用帖链接，并将 Nostr proxy 标签映射为 ActivityStreams 规范代理链接，同时关注事件采用空内容并保持一致的序列化方式。

### Tender {#tajava2006-tender}

Tender [android/v0.3.1](https://github.com/tajava2006/tender/releases/tag/android/v0.3.1) 至 [v0.4.0](https://github.com/tajava2006/tender/releases/tag/android/v0.4.0) 改进了 zap 与传输恢复功能，同时支持闪电网络发票和地址支付，不过接收发票时需要应用保持运行。在维护者测试中，[v0.4.1](https://github.com/tajava2006/tender/releases/tag/android/v0.4.1) APK 将 NWC zap 准备耗时从约4秒缩短至0.4秒（闪电网络投递未变）。旧版本无法打开已迁移的钱包。

### Staircase {#tools-relay-staircase}

Staircase 代码托管站发布的 [v0.1.64](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.64) 使 Cordn 即使没有原始本地副本，也能跨协调器解散聊天，同时以密钥标记标示已确认 npub 绑定的成员。十二月29日发布的 [v0.1.65](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.65) 在 Android 与桌面端默认将已下载的加密附件保留30天，并提供可配置的过期时间与清除选项。网页版仍会在查看时拉取附件。十二月30日发布的 [v0.1.66](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.66) 可在首次同步前打开本地聊天，并在丢弃本地状态前等待已发布的关联设备状态。此次更新还会批量处理 Amber 授权审批，避免重复或进行中的提示。

### LibreTag {#jooray-libretag}

标签追踪应用 LibreTag 在 [v0.19.0](https://github.com/jooray/libretag/releases/tag/v0.19.0) 中提升了中继与桥接上报及告警时机的可靠性，并在密钥变更后保留追踪器历史记录。在[已签名的 0.19.1 版本](https://njump.me/nevent1qqszq6c3rph9f4mngmexr5ahdcpdjm5uvug4zdkmrvekkmzv4l569jqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkl0gvq6)中，固件会在解除配对前擦除标签数据，不过维护者仅在模拟环境中测试了这一新的解除配对行为。

### Wavestr {#oluengo-wavestr}

直播应用 [Wavestr v0.17.1](https://github.com/oluengo/wavestr/releases/tag/v0.17.1) 新增了对传入直播事件的签名校验，以及仅限浏览器会话的钱包选项。其[已签名版本](https://njump.me/nevent1qqsdc95rwe4y8l2ztawuefsqjwhukqrypn5ukczuux5qdmk9qp955ncprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjacd0)标明除网页端外还支持 Android 与桌面端。Android 备份不包含钱包及远程签名器的连接详情。为避免跨设备覆盖，同步基于 Nostr 的收藏夹时会先拉取中继副本，再与上次同步的副本执行三向合并。独立编辑与主动删除因此得以保留。网页端同步状态会跟随当前 Nostr 账户。

### NYM {#spl0itable-nym}

NYM 标记了 [v3.76.545+1188](https://github.com/Spl0itable/NYM/releases/tag/v3.76.545%2B1188)，但未在 GitHub 上传二进制文件。源码改动涵盖支持存储转发的近距离手机网状消息、向在线手机的密封转交，以及可选的 Tor/洋葱中继。十二月30日另有单独的 [Zapstore 签名版本](https://nostr.at/nevent1qqsrvf5ake6q9wanzf50y05gjynzwa4ekk45kswms8v2cca9fkd58mcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfcp9g8)，发布了 Android 3.76.545，附带匹配的签名软件包事件和可用 APK。该版本的商店版本代码为 1193，与 GitHub 标签标识不同。这些来源无法证实其与 GitHub 构建逐字节一致，也无法证实其他平台的分发情况。

### Amethyst {#vitorpamplona-amethyst}

Amethyst 的 `main` [浏览器客户端](https://github.com/vitorpamplona/amethyst/pull/5235)（支持私信、群组、通话与上传）已[在 app.amethyst.social 上线](https://github.com/vitorpamplona/amethyst/pull/5274)，登录尚未测试。未发布的 `main` 新增用户自托管的 [Blossom 与分路径中继](https://github.com/vitorpamplona/amethyst/pull/5246)及[编辑安全的中继设置与可恢复同步](https://github.com/vitorpamplona/amethyst/pull/5230)，并为新建私信收件箱将 relay.nostr.com 替换为 [relay.nostrcheck.me](https://github.com/vitorpamplona/amethyst/pull/5275)。其中还包含 [`amy` 脚本与远程签名器配对控制](https://github.com/vitorpamplona/amethyst/pull/5240)、受功能开关控制的 [`amy mcp --app`](https://github.com/vitorpamplona/amethyst/pull/5276)，以及[批准前远程签名确认预览](https://github.com/vitorpamplona/amethyst/pull/5259)（仅使用匹配账户的缓存数据）。它可渲染 [Iris Games 的 NIP-82 清单](https://github.com/vitorpamplona/amethyst/pull/5224)，支持[兼容 Catallax 的赏金](https://github.com/vitorpamplona/amethyst/pull/5286)并结合 NIP-75 目标，在 NIP-34 上新增需经审批的[翻译 PR](https://github.com/vitorpamplona/amethyst/pull/5280)，同时保存 [NIP-37 Git 议题草稿](https://github.com/vitorpamplona/amethyst/pull/5262)，在签名被拒或超时后仍可保留草稿并防止重复提交。zap.stream 的[标准 HLS 回退方案](https://github.com/vitorpamplona/amethyst/pull/5283)仅存在于 iOS/macOS 源码中（Apple 端发布尚未确认）。Android 个人预发布版 [v1.23.0-personal2](https://github.com/vitorpamplona/amethyst/releases/tag/v1.23.0-personal2) 打包了响应性改进（源码合入已见于 #53），可显示近期有响应但无心跳信号的 DVM，并新增了长按自定义 Zap。

### Zap Cooking {#zapcooking-frontend}

未打标签的前端 `main`（生产部署尚未核实）新增了[统一编辑器](https://github.com/zapcooking/frontend/pull/1296)，提供未签名草稿的 [Recipe/Read 预览](https://github.com/zapcooking/frontend/pull/1373)与保留内容的[回复/引用切换](https://github.com/zapcooking/frontend/pull/1382)。其[一分钟签名超时机制](https://github.com/zapcooking/frontend/pull/1345)会在超时后解锁编辑并忽略迟到的签名。[仅限 Pantry 的发帖与重试会跳过收件箱中继](https://github.com/zapcooking/frontend/pull/1297)。由作者签名的跨客户端[食谱评论删除](https://github.com/zapcooking/frontend/pull/1346)会保留回复。[编辑冲突防护](https://github.com/zapcooking/frontend/pull/1356)会在打开与发布时（包括外部签名之后）执行检查，遇到较新的食谱版本或删除记录时予以提示。不过该防护无法阻止并发写入，也看不到仅存于已跳过或不可达中继上的事件。加密的 kind-30078 [钱包备份](https://github.com/zapcooking/frontend/pull/1363)支持 [Sidecar/Wisp 恢复](https://github.com/zapcooking/frontend/pull/1274)，需要两个中继确认并会报告未确认的中继。状态不明确的一键 NWC/Spark Zap 会保持[待处理状态而不重复提示](https://github.com/zapcooking/frontend/pull/1383)。一项开放中的[多钱包提案](https://github.com/zapcooking/frontend/pull/1377)拟在连接浏览器钱包的同时保持 NWC 与 Spark 连接，并按账户/浏览器记住付款方选择。该方案同时拟以无弹窗方式发现 Sidecar 与 Coaster。另外，[PR #1281](https://github.com/zapcooking/frontend/pull/1281) 与[提交 2693d5f](https://github.com/zapcooking/frontend/commit/2693d5f342962eba62c86578a261dbde0a72a1f3) 涵盖了面向符合条件的闪电网络付费会员的定时 Nostr 私信续费提醒（每份会员及到期日限发一条，并附带执行失败告警）。源码列出了四个中继。一份生产迁移记录显示，提醒已于十二月29日 15:03 UTC 启用，但尚未独立观察到首条送达的私信。在 [Android](https://github.com/zapcooking/zap_cooking_android) 端，[已签名的 1.10.3](https://njump.me/nevent1qqsxr98p8x204ametw2amq70d98pqeu44z298h8nlqrrdnuj035ku3qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetklegqtt) 恢复了搭配 Amber 等外部签名器时的私信加载功能。

### Armada {#armada}

[Armada](https://armada.buzz) 发布了[签名版本](https://njump.me/nevent1qqs25424qcq904temdf0pv8aa6565wy844vrknapj3hjcg04fj7rc8cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk63v6rk)，新增讨论串、未读标记、子频道与加入请求，各项功能均专门适用于基于中继的服务器。

### NoorNote {#77elements-noornote}

NoorNote 的[签名版本](https://njump.me/nevent1qqs8vcd3c2vhf04x7kxtx4lg3vhzx83ctelhhungg4h6z6jmyd4u3vsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcqxn8t)新增了跨设备电子书库，并支持将段落直接引用至笔记。这些版本还包含 nostr.build 仪表板，2.3.2 则为符合条件的账户方案新增了电子书直接上传功能。十二月29日的两则签名笔记（[一篇帖子](https://nostr.at/nevent1qqs95k0vt9l0l8melka0rtl03aqmzrnf6km3dpk5v2vrgu5tuyshn0qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknp0zdf)与[另一篇帖子](https://nostr.at/nevent1qqsqdlxy5ny9reg0u6r2thu7hwuv9kpt8jypz42e97rm8k8l0ftm9rcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk7j93d4)）介绍了 Android 2.3.3 与 2.3.4。Android 2.3.3 对关注、书签、静音列表与部落采用三方合并。该合并会保留删除操作及适用的私密元数据，并将同步期间进行的编辑排入队列。Android 2.3.4 会在设备端过滤回复。已关注作者以及明确标记为“Not spam”的作者会保持可见，用户也可展开并覆盖被隐藏的回复。GitHub 上没有 2.3.3 或 2.3.4 对应的公开版本标签，其他平台也尚未核实。

### GitWorkshop {#gitworkshop}

GitWorkshop 面向 Nostr 原生 git 发布了[签名版本](https://njump.me/nevent1qqsdxz8tvew6u0jjzcms6fwm2gpvm2wn79xq5kdjn2n0rptm9jtx92cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkymclfl)，用户可对比拉取请求的不同修订版本，并重新打开审阅者当时看到的差异视图。此次发布还将跨仓库审阅与智能体回复纳入了收件箱。

### Imwald Android {#git-imwald-eu-silberengel-imwald-android}

Imwald Android 早前的[签名发布版本](https://njump.me/nevent1qqsqfrd4j2hwxww65z6d45jtwskxz2qshpdvuw4zh3ysuan5qc4k0agprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8e70ns)恢复了 Amber 的使用，并新增草稿笔记搜索与嵌入功能，以及已发布的 kind 30030 表情包。0.5.28 版本移除了此前的私密 DM 界面。十二月29日发布的 Android [v0.5.31](https://git.imwald.eu/silberengel/imwald-android/releases/tag/v0.5.31) 可根据 A/a 坐标解析可寻址讨论串的根事件，包括省略 E/e 事件标签的 Zapstore 评论。该版本默认将公共搜索中继限定用于搜索和 ID 查询，而信息流与讨论串则遵循收件箱与发件箱路由。这种路由仍可使用显式列出的中继。[签名笔记](https://nostr.at/nevent1qqs23f2n67zsg9nuv4gpvdmur0kqea9ecnu2fm75w4zw9kdagjkj9ksprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfrhm06)和 Zapstore 上架信息均与代码托管平台上的发布版本一致，但运行时行为仍未验证。

### SkateSpots {#skatespots}

[SkateSpots](https://skate-spots.org) 在涵盖 111 个构建版本的 Android [发布系列](https://njump.me/nevent1qqs868w0mavnx9xtm76gh0tq9ydgv73xg8cm7uutu27g4y5nlhmn38gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkenngxp)中，改进了后台运行时 Nostr 群组通话的确认机制以及未接来电处理。该系列版本还完善了加密房间恢复，并停用了旧版 [NIP-17](/zh/topics/nip-17/) 元数据轮询。

### Hopp {#gitlab-com-nodesignal-hopp}

在一个[签名发布版本](https://njump.me/nevent1qqswe890tdz8qdf9ekmtwd2cnmzxzh45980wv2pmshxu4qq9y6mauesprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk9apx65)中，[Hopp](https://gitlab.com/nodesignal/hopp) 允许播客听众在 Nostr 上将片段发布到所属单集下方。回放能够以时间线和独立视图的形式包含原始直播聊天记录。

### Agora Spot {#gitlab-com-soapbox-pub-agora}

Nostr 比特币捐赠应用 [Agora Spot](https://agora.spot)（[官方项目](https://gitlab.com/soapbox-pub/agora)）推出了[签名版本 2.12.3](https://njump.me/nevent1qqsqtts93y02kjswsg4t3h39lnlzqysmu3n9uf77aqheh7v9w50s22sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8a0p67)。该应用会在付款前识别 zap 接收方，且仅在查找到对应付款后才统计筹款活动捐赠和比特币 zap。

### Magnetar {#awake-devel-magnetar}

预发布版本 [v0.4.0](https://github.com/awake-devel/magnetar/releases/tag/v0.4.0) 可恢复中断的 Nostr 抓取轮次，而不会将同一秒内的突发事件误判为历史记录的终点。该版本会将 Nostr 事件与中继设置复制到新数据库，且无法基于旧数据库启动。

### Dogfight '44 {#smartalb-dogfight-44}

浏览器游戏 [Dogfight '44](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/README.md) 通过 [Nostr 大厅](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/docs/MULTIPLAYER.md)发现竞技场，默认采用 WebRTC，并提供实验性的 Nostr 中继联机模式。标签版本 [v2.7.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.7.0) 推出了经签名的中队成员资格流程与可选启用的加密日志同步，随后 [v2.13.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.13.0) 将其扩展至首次登录恢复与飞机涂装。[v2.9.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.9.0) 新增了面向受保护 Nostr 及中队受众的局内文字无线电。此外，[v2.11.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.11.0) 带来了公开的 Ready Room（访客可读、登录后可发帖）以及私密 NIP-17 竞技场邀请。在 [v2.14.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.14.0) 中，竞技场范围得以扩展，同时也添加了指向现有 [nsite](/zh/topics/nip-5a/) 镜像的链接。生产部署为两家 Blossom 提供商新增了每台服务器单工作进程的有界重试机制（[v2.15.2](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.2)），以及每日副本校验与修复（[v2.15.3](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.3)）。除标签版游戏内容与生产镜像外，已合并的 `main` CI（[PR #144](https://github.com/SmartALB/dogfight-44/pull/144)、[PR #149](https://github.com/SmartALB/dogfight-44/pull/149)）会在检查通过后，为每个符合条件的功能或缺陷修复分支提供一个 Blossom nsite 预览，并保留最近一次通过检查的预览。

### nostrface-relay-startos {#bitcoinismoral-nostrface-relay-startos}

nostrface-relay-startos [v0.4.0_10](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_10)（已检查软件包，未实际安装于 StartOS）将 Gitea 发现范围限定为已关联账户的仓库。公开镜像默认关闭，私有发布则需主动启用并指定主题（升级会将两项设置均重置为关闭，但不会撤回事件）。[v0.4.0_9](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_9) 实现了越过失败项继续同步，并采用仅含已发布条目的记录以及健康检查错误报告。

### relayscout {#jxck-s-relayscout}

[v0.1.5](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.5) 版本可在较慢数据源超时时保留已完成的发现读取结果。此前的 [v0.1.4](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.4) 已为每个数据源分配一条连接和独立的内存预算。

### iris-kit {#mmalmi-iris-kit}

Hashtree 在 [runtime-v0.2.62](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.62) 和 [runtime-v0.2.64](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.64) 中新增了两个支持可替换事件保留与 Negentropy 同步的默认中继。共享 Nostr 辅助工具会对文章图片 URL 进行净化处理，而 Hashtree 工具链则将潜在的活动内容作为下载文件提供。

### nostr-pubsub {#mmalmi-nostr-pubsub}

TypeScript 传输层发布版本 [nostr-pubsub-ts-v0.5.56](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.56) 会停止读取中继，直至中继报告的时间点，并能识别 Damus 中继使用的措辞。

### Plebeian Signer {#plebeianapp-plebeian-signer-v3}

Plebeian Signer [v1.6.0](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.6.0) 会在通俗易懂的授权提示和已保存权限中标明站点或中继名称，同时允许经授权的 Plebeian 节点发出状态告警，并在报告恢复时将其关闭。

### Bouquet for Android {#kengirie-bouquet-android}

Bouquet for Android 可读取 [NIP-5A](/zh/topics/nip-5a/) 站点，从 Nostr 中继获取经签名的清单，并直接从 [Blossom](/zh/topics/blossom/) 服务器拉取文件。其 [v0.3.0](https://github.com/kengirie/bouquet-android/releases/tag/v0.3.0) 更新于十二月30日[在 Zapstore 完成签名](https://njump.me/nevent1qqsy4a07g6qxmhzkl7dkk05lmw63m4gc98r9h9dknlhl8ldejlw4fegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkt52tkv)，通过前台服务使网站在系统浏览器中保持可用，且该服务会在闲置 10 分钟后停止。

### Voca {#zapstore-voca}

Voca 在 Zapstore 发布了打包版 Android [v1.10.0](https://njump.me/47403782a94f89a3af2126b04eaa15d7bd8e059a555ab3e9df99b0f460191cae)，新增本地加密数据库，将订阅收件箱中的全文 [Nostr 文章](/zh/topics/nip-23/)与 RSS、Atom 内容一并存储。此次发布还包含 Nostr 中继处理相关的修复。

### Nix Relay {#satstack-nix-relay}

Nix Relay 的 [v0.2.0](https://github.com/satstack/nix-relay/releases/tag/v0.2.0) 标签版本发布了一个 NixOS strfry 运维 flake。

### Nymbot {#spl0itable-nymbot}

Nymbot 的[开发者签名版 Android 1.0.11](https://nostr.at/nevent1qqsplpn05hettl5r4d8p63hzz5l0ft2e3kz2lt7paflyhplxvf0fzpsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkxavy0a) 支持跨设备同步编辑内容。它会对来自两条路径的回复去重，并防止重复调度。除非禁用，否则代码仓库和研究任务在应用关闭后仍会在服务端继续运行。团队任务同样如此。

### OnlyBoosts Radio {#reedbtc-onlyboosts-radio}

OnlyBoosts Radio 的 alpha 版 [1.0.0-rc30](https://github.com/ReedBTC/onlyboosts-radio/releases/tag/1.0.0-rc30) Android APK 支持手动发送与网页端兼容的 Nostr boost 笔记。此外，该版本还提供由钱包支付的可选自动 boost 偏好设置，并会同步至 Nostr。

### Randooom {#sixcy-26-randooom}

Randooom 公开的 [Android v2.4.1](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.1) APK 提供了聊天举报与屏蔽以及语音消息功能。该版本还新增了本地、传输及备份消息过期机制，但不提供第三方中继保证。[v2.4.0](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.0) 则加入了来自信息流内可选公开助手的已签名 kind-1 回复。Firebase 账户与 LiveKit 通话仍与 Nostr 消息保持分离。

### rIRC {#sixcy-26-rirc}

Android 版 [rIRC v1.0.4](https://github.com/Sixcy-26/rIRC/releases/tag/v1.0.4) 在已知接收方公钥的情况下支持旧版 [NIP-04](/zh/topics/nip-04/) 私信。该版本还会在中继确认后显示消息发送状态，并新增了显式中继管理功能。

### Nek.uno {#iami-earth-nekuno}

[Nek.uno](https://nek.uno/) [v7.2.0](https://github.com/iami-earth/nekuno/releases/tag/v7.2.0) 从[源码](https://github.com/iami-earth/nekuno/commit/c876205b92e97e576adf1f5db4313cc441aebe81)分别打包了浏览器 HTML 与 Android APK 文件，支持邀请码匹配和默认仅群组可见，并提供可选的独立受限 Nostr 公告板中继，用于在公共公告板被屏蔽时发现对等节点。此前的 [v7.0.0](https://github.com/iami-earth/nekuno/releases/tag/v7.0.0) 引入了 HTML/Android 共享轻量临时中继同步，与 MQTT 和直接对等链接一并提供。Android [v3.0.0](https://github.com/iami-earth/nekuno/releases/tag/v3.0.0) 至 [v4.0.0](https://github.com/iami-earth/nekuno/releases/tag/v4.0.0) 采用了带签名的 Nostr 发现机制、MQTT 与 WebRTC，而 [v3.0.1](https://github.com/iami-earth/nekuno/releases/tag/v3.0.1) 新增了持久化个人资料。

### PosterChan {#posterchan}

[Zapstore 应用详情页](https://zapstore.dev/apps/place.poster.chan)上的 Android 1.0.2800 发布说明指出，热门内容与帖子查询均仅在所选中继上进行，且发现功能在重连后会保留原有的中继选择。[已签名发布事件](https://njump.me/nevent1qqs8f30v3ghpv5gpnhzk4h9jerft3u94ww3xsxdwwg2rpzgths68lygprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsyk44m7swf9evxazyj0t9h3qmwkj0jkxzqs8hc2f39eautul2kh4strfmfl)明确标识了这一确切版本。

### Brezn {#dabena-brezn}

Brezn Android [构建版 146](https://github.com/DaBena/Brezn/releases/tag/build-146) 可[打开分享的 Nostr 笔记链接](https://github.com/DaBena/Brezn/compare/build-145...build-146)，并[使用安全中继提示](https://github.com/DaBena/Brezn/commit/3dfdee60ca78da76733471f8920704adb4aba25c)查找对应笔记或讨论串。[构建版 150](https://github.com/DaBena/Brezn/releases/tag/build-150) 会接受已配置上传服务器子域名下的 [NIP-96](/zh/topics/nip-96/) 上传文件 URL，但[仅在协议方案与端口匹配时才允许](https://github.com/DaBena/Brezn/commit/ef4199a425f8366b4d49e8a8fdd0980de08c7afa)。

### Scroop {#scruple-money-scroop}

Scroop 的 [v0.2.1](https://github.com/scruple-money/scroop/releases/tag/v0.2.1) 标签版 arm64 Android APK 加入了论坛 Scruple zap 功能（包括 [#34](https://github.com/scruple-money/scroop/pull/34)），并保留了自 v0.2.0 起引入的主网 eCash 支持。新版本支持通过 24 词助记词恢复 eCash 余额与历史记录，同时提供 SeedQR 导入与导出。它还新增了需主动启用的[加密中继种子备份](https://github.com/scruple-money/scroop/pull/40)，仅在用户请求时发布至用户的 Nostr 中继，并支持已存副本确认与账户密钥解密。中继可能会保留已被替换的副本。

### FolioSteward {#lonniev-foliosteward-mcp}

[FolioSteward v0.1.0](https://github.com/lonniev/foliosteward-mcp/releases/tag/v0.1.0) 于十二月29日打标，是一款用于遗产管理的 MCP 服务器。[该版本的 README](https://github.com/lonniev/foliosteward-mcp/blob/229b76ef328df35e56242bd66df18b48e82e8b05/README.md) 介绍了 Nostr npub 登录以及以 npub 为索引、可选配 NIP-05 的联系人名册。文档还记录了通过 Secure Courier 发送已签名决策并保留响应事件 ID 的机制。

### Witchat {#barefootjoey-witchat}

[Witchat v0.2.0](https://github.com/BarefootJoey/witchat/releases/tag/v0.2.0) 推出了可与 iPhone 端 Bitchat 互通的私密群组，当蓝牙对等设备超出通信范围时可使用 Nostr 中继。维护者测试了 Witchat 与 iPhone 之间的群组创建，不过在发布说明中，超出范围时的 Nostr 路径并未经过测试。Windows 可执行文件未签名。

### Streets {#eyemono-moe-streets}

在 [Streets v1.30.0](https://github.com/eyemono-moe/streets/releases/tag/v1.30.0) 中，帖子菜单提供了可复制的 HTML 代码，用于将 Nostr 帖子嵌入其他网站。与该发布标签对应的[十二月29日生产部署](https://github.com/eyemono-moe/streets/actions/runs/52556331280/job/162612091209)已将此次更新推送至线上站点 [streets.eyemono.moe](https://streets.eyemono.moe)。

### Postilla {#isolabellart-postilla}

Postilla [v2.5.0](https://github.com/isolabellart/Postilla/releases/tag/v2.5.0) 发布了已签名的 Android APK。该版本在已配置中继之外，还会遵循 Nostr 引用提示和作者发布的中继列表。经由 All 进行的市场搜索需按账号手动开启，查询时使用临时连接，不改动已保存的中继，并在有限时间内记住有用的外部来源。发现结果并不代表支持支付。Android 版移除了匿名模式和 NIP-29 社区界面。Tor 仍保持为独立设置。

### Disgus {#carlitoplatanito-disgus}

[Disgus v0.2.6](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.6) 是面向网站的 Nostr 评论组件更新，将新粘贴的签名密钥保留在内存中，并在加载时移除此前持久化的粘贴密钥。其 NIP-05 徽章现在要求所声称的域名确认评论者的密钥。

### ClipRelay {#tajava2006-cliprelay}

在 [ClipRelay Android v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/android/v0.3.2) 中，这款 Nostr 剪贴板同步工具现可在重启后保留 bunker（远程签名器）登录状态，并且无需 Google Play 服务即可扫描配对二维码。此次 Android 更新与 [ClipRelay 桌面版 v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/desktop/v0.3.2) 均会在登录停滞 60 秒后将其终止。

### nostr-login {#tsukemonogit-nostr-login}

npm 上的 [`@konemono/nostr-login` 1.18.0](https://registry.npmjs.org/@konemono%2fnostr-login/1.18.0)（[`v1.18.0` 标签](https://github.com/TsukemonoGit/nostr-login/releases/tag/v1.18.0)）会在 [NIP-46](/zh/topics/nip-46/) 连接元数据中发送站点源和图标，以便用户在 bunker 审批时识别发起请求的应用。该版本还会发送应用名称（除非集成方自行设置，否则默认使用主机名），这适用于 Nostr Connect URL。

### Kilowallet {#kilombino-kilowallet}

稳定版 [v1.8.6](https://github.com/Kilombino/kilowallet/releases/tag/v1.8.6) 在 GitHub 上列出了 Android APK，并为通过 Nostr 中继协调的 Kilojoin 轮次增加了安全防护措施。签名现仅限于已审核的交易与签名窗口，且 v6 成员签名记录会立即持久化，以便崩溃恢复时遵守预留状态。已发布的说明称，现有的 Kilojoin 协议保持不变。

### tendrl {#limina1-tendrl-engine}

在 [Tendrl Engine v0.28.0](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.0) 中，编辑器会按 kind 生成默认的 `d` 和 `published_at`，并在明确编辑前保持锁定。新的 NIP-54 维基标识符可解析维基链接，且重命名已发布的地址时，旧事件会保持原样。[v0.28.1 版本](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.1) 默认将发布信息流过滤为仅保留拥有个人资料的作者。当前用户、助手以及已配置的作者始终会显示。用户可以更改这一偏好设置，其本地时间线则保持未筛选状态。这两个版本均包含公开的 Android 和服务端构建。

### Hashtree {#mmalmi-hashtree}

[Hashtree v0.5.39](https://github.com/mmalmi/hashtree/releases/tag/v0.5.39) 发布了跨平台二进制文件，更新了对旧版 Haps 的兼容性，并保留默认的审计阈值。其回退机制要求已安装版本与目标版本均未经审计，且与固定的发布者和版本相匹配，一旦遇到依赖项、警告、静音或数据缺失即会停止。是否符合条件由较新客户端判定。打包附带的 `git-remote-htree` 在多引用推送期间会[保留现有分支](https://github.com/mmalmi/hashtree/commit/d6552228d16159ce3454ad253c1c89a14f75947e)，并在发生并发分支变更时重试。[实时 Nostr 镜像](https://github.com/mmalmi/hashtree/commit/ff9aee5ef84c98799006c402535d8f0a84ac3c12)在资料事务出现锁竞争期间仍会保持活跃并将事件排队，同时在执行已配置的启动历史遍历前等待初始快照成功完成。

### ApiForge {#zer-0ne-apiforge}

桌面端 API 客户端 ApiForge 的首个稳定版本 [v0.1.0](https://github.com/Zer-0ne/apiforge/releases/tag/v0.1.0) 于十二月28日发布。GitHub 为该版本列出了 x86_64 Linux tarball 和 x86_64 Windows ZIP 文件。[v0.1.0 README](https://github.com/Zer-0ne/apiforge/blob/v0.1.0/README.md) 指出，该客户端可将工作区作为已签名的 [NIP-78](/zh/topics/nip-78/) kind-30078 事件分享到公共 Nostr 中继。未经接收方加密的分享内容为公开明文。

### Postr {#app-postr}

Android Nostr 撰写工具 [Postr](https://gitworkshop.dev/npub1qwkd5wzftcxquuhtkcg0xn9ed7evksluuppf7qdmdh34ywe9uncs5uqfvl/postr) 的已签名版本 [1.4.0](https://nostr.at/nevent1qqsw00f4uruc68cyf53sc7z8vggke686pykzqta8am7naeaqk9h9frsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkf0dcty) 于十二月29日发布，引用提交 949d5de0d3863ec624202a224b847f47f0031584。该版本会在 Amber 请求批准期间开启中继连接。中继可以看到连接地址，而客户端在此之前不会发送任何笔记数据。Postr 会在验证首个中继返回的已签名帖子完全一致后报告成功。向其他中继的投递会在后台继续进行，Last post 则会列出各个中继的结果。实际发文未经测试。

### Allod {#allodme-allod}

关于 [NIP-47](/zh/topics/nip-47/) 手续费上限提案，我们已在八月26日那一期中做过报道。尽管 [PR #2444](https://github.com/nostr-protocol/nips/pull/2444) 中的 NIP 草案仍处于开放状态，Allod 现已在 [nightly-20261230-1039](https://github.com/allodme/allod/releases/tag/nightly) 中推出钱包端支持。该预发布构建于十二月30日基于 [master 合并提交 4450381](https://github.com/allodme/allod/commit/44503816c339f6f375b4b8b87b5cfc53cf573aad) 发布，代码托管平台将其标注为未经测试。在此构建中，钱包会遵循可选的 `max_fee`（用于 Nostr Wallet Connect 的 `pay_invoice`），并在路由搜索未能在所请求的上限内找到路径时报告 `FEE_LIMIT_EXCEEDED`。稳定版 [v0.8.5](https://github.com/allodme/allod/releases/tag/v0.8.5) 指向 `fe45893`，不包含此项变更。

### Mado {#oluengo-mado}

[Mado](https://github.com/oluengo/mado/blob/v0.14.0/README.md) 根据作者的 [Nostr 文章](/zh/topics/nip-23/)和笔记生成可自托管的静态网站。十二月28日打上标签的 [v0.13.0](https://github.com/oluengo/mado/releases/tag/v0.13.0) 版本对每个中继独立分页查询，并统计由作者的闪电网络服务器签名的 [NIP-57](/zh/topics/nip-57/) 回执。[v0.14.0](https://github.com/oluengo/mado/releases/tag/v0.14.0) 版本将个人资料提及渲染为链接至对应 Nostr 个人资料的名称。GitHub 上还列出了预构建的静态网站 ZIP 压缩包，下载所得字节与其公布的摘要一致。

## 开发中

### Sovereign Podcaster {#sovereign-podcaster}

[sovereign-podcaster](https://gitworkshop.dev/npub1v25jqj332n630klwtqeqxgyrjl4alw4phmluhu2x6lcxzwy9m03suqexw3/nostr.sprovoost.nl/sovereign-podcaster) 记录了运营者报告的两档节目从 Castopod 迁往 Nostr 的过程，迁移后仍保留了在线 RSS 与 [Blossom](/zh/topics/blossom/) 重定向。使用 [NIP-F4](/zh/topics/nip-f4/) 的单集草稿事件尚未发布到公共中继，生产环境的代理发布也未经测试。

### YourSpace {#yourspace}

[YourSpace](https://yourspace.live) 为基于 Nostr 的小组件主页分离了[手机端与桌面端布局](https://gitlab.com/soapbox-pub/yourspace/-/commit/26abf4fee4cc42c45df1ab49bde3c7b6471257f8)。发布时会在用户密钥下写入具名 [NIP-5A](/zh/topics/nip-5a/) nsite 与查看器，供兼容网关独立提供服务。main 分支上的另一笔提交新增了[访客小组件](https://github.com/soapbox-pub/yourspace/commit/519ebb328a8f1b316c0f1e6086a95191679d9a28)，支持免登录使用 [NIP-5D](/zh/topics/nip-5d/) 小应用和 [NIP-88](/zh/topics/nip-88/) 投票，同时涵盖主页所有者的 [NIP-99](/zh/topics/nip-99/) 分类列表。从已核查的源码尚无法确定线上小组件的修订版本。

### nostr-vpn {#mmalmi-nostr-vpn}

[合入 dev 分支](https://github.com/mmalmi/nostr-vpn/commit/5898a3cfc16ddf1799711ba3f2d13df1a6748e6d)的源码为 v2 节点清单扩展了 DNS 设置和自定义 IP，同时为经由 FIPS 路由的流量新增了子网路由与跨平台访问控制。已签名的 Nostr VPN [4.2.0](https://njump.me/nevent1qqsqqzd3l6cky9ag9h0kadxfkj8emq82myee68hdyuennuwjr7ep0scprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk2n8fsn) 为其网格网络提供了 Android ARM64 二进制文件，该网络通过 Nostr 进行节点发现与信令传输。

### Edufeed {#edufeed-app}

已合并的 [edufeed-app](https://njump.me/nevent1qqsgr4pkwwjwzv849v9pnt4j6g6g99930wfqsrz7gdssnpclv9tfkjqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcg8fmf6) 源码为 kind 16 的 [NIP-18](/zh/topics/nip-18/) 转发事件添加了中继提示，修剪了复制的表情包 URL，并在日历事件上为每个社区使用一个 h 标签，并附带 registry-of-kinds 标签构建器测试。

### Bigbrotr {#bigbrotr-bigbrotr}

在尚未发布的 `dev` 上，Bigbrotr 新增了带认证的只读归档 WebSocket、[HTTP 与 CLI 审计查询](https://github.com/BigBrotr/bigbrotr/pull/2781)以及无需重启的入队机制，同时让[观测记录检查](https://github.com/BigBrotr/bigbrotr/pull/3040)先于事件正文运行。发现流程采用[有界批次](https://github.com/BigBrotr/bigbrotr/pull/3042)并附带遗漏发现状态，而 CLI 与 HTTP 状态会与发现失败分开，单独[报告归档失败统计与待重试项](https://github.com/BigBrotr/bigbrotr/pull/3018)。普查读取会[限制内存上限](https://github.com/BigBrotr/bigbrotr/pull/3044)，修改视图、策略或限额时则[跳过重新采集](https://github.com/BigBrotr/bigbrotr/pull/3039)。此次[存储布局更新](https://github.com/BigBrotr/bigbrotr/pull/3006)需要全新的 `dev` 记录，会为 NIP-77 缺失标注日期，并将审计中途结束的会话单独区分。该分支还[对普查重试去重](https://github.com/BigBrotr/bigbrotr/pull/3009)，为 NIP-77 同步提供[开销更低的已知事件 ID 查询](https://github.com/BigBrotr/bigbrotr/pull/3049)，并在新中继探测没有事件 ID 且启用溯源时运行[每小时采集器重新探测](https://github.com/BigBrotr/bigbrotr/pull/3032)，其余情况则维持每周重试。

### nostream {#cameri-nostream}

`rewrite/main` 上的开发工作为已配置的对等节点提供 [NIP-77](/zh/topics/nip-77/) negentropy 服务（需先通过 [NIP-42](/zh/topics/nip-42/) 认证），并新增了只读的卖家账本检查工具。它会保留被后续删除操作指向的删除请求，并将同一作者的发布操作与生效中的[消失请求](https://github.com/cameri/nostream/pull/1717)相协调，使消失后的拒收状态持续生效。替代 [DVM 工作进程](https://github.com/cameri/nostream/pull/1699)会等待清理完成和子进程退出，并采用有界分发与恢复队列。另外，`main` 源码在应答未发生插入的可替换写入前，会先[确认已存储槽位](https://github.com/cameri/nostream/pull/1607)。

### Matrix Nostr Appservice {#haven-organization-matrix-appservice-nostr}

合入 dev 分支后，Matrix Nostr Appservice 会为笔记和回复附加带图片的 [NIP-30](/zh/topics/nip-30/) 表情标签。此外，一项默认关闭、对现有资料由管理员触发的 Matrix 资料关联开关，还可展示幽灵用户经验证的 Nostr 名称或 npub（[294792a](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/294792a7362df93e5ee76e54b53141ae20e620f1)、[4251806](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/4251806439fb11aa636ab4d89e4b392b20d1b024)、[72b0785](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/72b078500385d46ad753bce5450557b0c64a35ea)）。

### Nostru {#i2dor-nostru}

Nostru 在 GitHub 发布的 Chrome ZIP 包 [v0.1.16](https://github.com/i2dor/nostru/releases/tag/v0.1.16)（Web Store 上架情况尚未核实）新增了私信引用、帖子分享、跨相关中继恢复较早个人资料与关注列表的功能，以及可选的仅观察模式 Silent Payments。[v0.1.15](https://github.com/i2dor/nostru/releases/tag/v0.1.15) 将 [NIP-46](/zh/topics/nip-46/) [手机签名](https://github.com/i2dor/nostru/commit/339e0ccccb8356996cbc6d14b00656b04091f694)扩展至中继认证和显式私信处理（扩展程序不保存密钥，明文在锁定前仅存放在内存中）。更早的版本加入了 NIP-84 [高亮标注](https://github.com/i2dor/nostru/releases/tag/v0.1.14)（关闭自动高亮）和需主动开启的 NIP-22 [页面评论](https://github.com/i2dor/nostru/releases/tag/v0.1.10)，后者存在信息泄露风险。[v0.1.8](https://github.com/i2dor/nostru/releases/tag/v0.1.8) 会在发送时上传前剥离照片元数据（拒绝无法清除元数据的文件），并支持多服务器 Blossom 复制。[v0.1.7](https://github.com/i2dor/nostru/releases/tag/v0.1.7) 引入了按账号划分的中继配置（另设 Zap 回执列表），并可依据已发布的中继列表初始化导入的账号。此前的提交还新增了本地账号迁移以及经签名的 nostru.net 名称释放声明。

### nostr-double-ratchet {#irislib-nostr-double-ratchet}

[合入 dev 分支](https://github.com/irislib/nostr-double-ratchet/commit/a195090d5e73c12bb5e737ff0ea243787ca7a825)的同步改动使设备能够恢复同一用户其他设备发出的消息，并根据传入写入建立发送方设备订阅。这些改动还将已同步的历史记录与新活动分离开来。

### Nostr Emanator {#jooray-nostr-emanator}

在合入 dev 分支的后端代码中，nostr-emanator 新增了通过发布 API 和 MCP 服务器将图片与视频上传至账号 [Blossom](/zh/topics/blossom/) 服务器的功能，并支持多账号独立重新配对（[`14c1597`](https://github.com/jooray/nostr-emanator/commit/14c1597401bdf6a72fdc2434983f64ef5158659d)、[`9eb77b3`](https://github.com/jooray/nostr-emanator/commit/9eb77b31d5c9605abc97fc4a45ff1bd8abadc7fe)）。配对会话还会与用户、账号及用途绑定（[`89206c5`](https://github.com/jooray/nostr-emanator/commit/89206c53202cd321efd4b69e0d69caa44e2ba565)）。

### web {#kernlize-web}

已合并至 main 分支的 kernlize/web [#197](https://github.com/kernlize/web/pull/197) 默认在执行 Nostr 写入操作时弹出提示，并为普通写入提供有时限的授权，关闭窗口或切换账号后即会清除。删除与地址替换操作需要单独批准。

### Elixir Echo {#leag1234-elixirecho}

Elixir Echo 将带有所有者和版主角色的信息频道合并至其[默认分支](https://github.com/leag1234/elixirecho/commit/503753cd5fe0593ab94d779ebdba4754349c61d0)（[提交 5e4b9b2](https://github.com/leag1234/elixirecho/commit/5e4b9b23e09d1c4dadb5be08d74ebc1715aa6f7a)），新增了邀请链接以及公共目录与搜索更新。在该分支中，已关联的个人设备通过 Elixir Echo 的私有 Nostr 中继通道同步聊天和频道的置顶与归档状态，并在重启后实现[频道归档状态持久化](https://github.com/leag1234/elixirecho/commit/8d0c9918bd8dd511edd922246c6766f4228d0216)。主分支的后续提交（[提交 0a62472](https://github.com/leag1234/elixirecho/commit/0a624722f0292474907ff69de0c286e95f20fd44)、[提交 51435f8](https://github.com/leag1234/elixirecho/commit/51435f8936a6c26031b858bf7fe4fc9c586693f4) 和 [提交 44b7dd4](https://github.com/leag1234/elixirecho/commit/44b7dd4dab6877631b9892983686bb8ae1a80c88)）加入了可靠性改进。新关联的设备会接收会话的推送目标，使其发出的消息能唤醒接收方。Android 应用恢复前台时，Echo 还会探测并替换失效的中继套接字。按会话划分的存储会保留上一份可读副本，并能从中继补全后续消息，不过部署与发布状态尚未验证。

### Nostra Desktop {#lontivero-nostra}

未发布的 `master` 新增了书签、中继重连、[NIP-17](/zh/topics/nip-17/) 私信（支持 [NIP-42](/zh/topics/nip-42/) 认证）以及[关注的文章](https://github.com/lontivero/Nostra/pull/81)（[NIP-23](/zh/topics/nip-23/)）。它可统计依赖中继的[发件箱路由互动计数](https://github.com/lontivero/Nostra/pull/95)，并能在未拉取目标事件的情况下渲染[有效的内嵌事件转发](https://github.com/lontivero/Nostra/pull/93)。这一未发布分支还加入了[实时中继流量面板](https://github.com/lontivero/Nostra/pull/96)、可编辑的[本地 CEL 反垃圾规则](https://github.com/lontivero/Nostra/pull/97)（无跨客户端格式），以及[可拖拽重排的并列分栏](https://github.com/lontivero/Nostra/pull/99)，支持信息流、讨论串、作者和侧边栏页面。新发布的公开事件默认附带 [NIP-89 客户端标签](https://github.com/lontivero/Nostra/pull/100)，支持按账号选择退出，私信和中继认证除外。

### White Noise Android {#marmot-protocol-whitenoise-android}

White Noise Android 的 [build 33 合并](https://github.com/marmot-protocol/whitenoise-android/pull/6513)从 `develop` 选取部分代码作为 `master` 上的开发进展，尚未集成到 `develop`（公开发布尚未验证）。该合并移除了 [Blossom](/zh/topics/blossom/) 备份与恢复词还原（上传功能保留），并新增批量移除成员和修改进行中投票功能。未发布的 `develop` [合并更新](https://github.com/marmot-protocol/whitenoise-android/pull/6466)加入了 Orbot/Tor/SOCKS5 路由（可被 Firebase 推送绕过）、本地接收方输入、中继修复预览、受移动数据控制的[到达时媒体下载](https://github.com/marmot-protocol/whitenoise-android/pull/6584)、[繁忙群组追平](https://github.com/marmot-protocol/whitenoise-android/pull/6568)重试，以及面向新关联手机的[后台维护](https://github.com/marmot-protocol/whitenoise-android/pull/6566)。HTML 会以[经净化的应用内文本](https://github.com/marmot-protocol/whitenoise-android/pull/6547)形式打开，不包含脚本、网络或文件访问，也不支持外部打开或转发。[Marmot 智能体配置](https://github.com/marmot-protocol/whitenoise-android/pull/6550)需要一台持续在线的 Linux 或 Apple silicon 主机。待合并的 [PR #6603](https://github.com/marmot-protocol/whitenoise-android/pull/6603) 拟在配置账号或签名器之前展示并限制可选目录中继，但存在遗漏记录的风险。另一项尚未合并的 [PR #6592](https://github.com/marmot-protocol/whitenoise-android/pull/6592) 计划新增 AI 智能体设置，展示共享聊天中智能体自报的权限、支持完整密钥比对，并提供仅限本地、不同步且不改变任何权限的自有智能体标记。

### White Noise macOS {#marmot-protocol-whitenoise-mac}

在未发布的 `develop` 上（安装版本尚未验证），White Noise macOS 合并了私密会话的[朗读](https://github.com/marmot-protocol/whitenoise-mac/pull/1579)无障碍功能、锁定模式下禁止自动处理接收媒体、Touch ID 或 Mac 密码应用锁定、跨配置文件的自动消失消息清理，以及本地 [Marmot](/zh/topics/marmot/) 聊天替换状态更新（[#1431](https://github.com/marmot-protocol/whitenoise-mac/pull/1431)、[#1428](https://github.com/marmot-protocol/whitenoise-mac/pull/1428)、[#1469](https://github.com/marmot-protocol/whitenoise-mac/pull/1469)、[#1464](https://github.com/marmot-protocol/whitenoise-mac/pull/1464)、[#1525](https://github.com/marmot-protocol/whitenoise-mac/pull/1525)）。待合并的提案拟在“新建聊天”“新建群组”和“添加成员”中仅在收到明确请求时对裸域名和 `name@domain` 执行 NIP-05 查询，而不在输入或粘贴时触发（[#1576](https://github.com/marmot-protocol/whitenoise-mac/pull/1576)），并为各个聊天新增“所有消息”或“仅直接提及”模式，且该设置在定时静音后依然保留（[#1575](https://github.com/marmot-protocol/whitenoise-mac/pull/1575)）。

### Agora 群组客户端 {#maxgfr-agora}

Agora 群组客户端原型（不同于 Agora Spot）在其默认分支中合并了离线队列与可选开启的加密群组备份功能，前者可在 Nostr 中继恢复后发布群组、担保和准入记录，后者支持将备份保存至选定存储以供第二台设备使用（PR [#47](https://github.com/maxgfr/agora/pull/47) 和 [#48](https://github.com/maxgfr/agora/pull/48)）。

### NostrPC {#mnpezz-nostrpc}

在[合并至 dev 分支](https://github.com/Mnpezz/NostrPC/commit/13a3e38b455c6e0236a98edd8c4c13e43e69b8a0)的改动中，NostrPC 新增了 [NIP-46](/zh/topics/nip-46/) 与二维码远程登录，支持重连已保存的 bunker，并加入了显式的公开驱动器与文件夹模式，其公开 PC URL 与加密存储相互独立（[`359cc05`](https://github.com/Mnpezz/NostrPC/commit/359cc05f116aa1bb3249ff92820cdf4ad709a8a3)、[`404ded2`](https://github.com/Mnpezz/NostrPC/commit/404ded20d024dbde325d582ea3df62aae199c305)）。

### nostr-push-server {#nogringo-nostr-push-server}

[合并至 dev 分支](https://github.com/nogringo/nostr-push-server/commit/76e79e054b3e6810f3db8368c47c1548691339cb)的改动会在订阅应用提供设备密钥时加密推送通知，而现有的无密钥订阅则保持原有行为。

### Bitchat {#permissionlesstech-bitchat}

未发布的 `main` [安全加固](https://github.com/permissionlesstech/bitchat/pull/3097)隐藏了隐身模式下的自动位置在线状态，将位置操作绑定至完整签名身份，同时拆分了 gift-wrap 发布与收件箱的 Tor 链路，并默认将私信路由至内置 Tor 中继。隐身模式会停止 Tor [geohash 订阅](https://github.com/permissionlesstech/bitchat/pull/3122)（显式频道仍会保留）。[屏蔽操作](https://github.com/permissionlesstech/bitchat/pull/2756)会清空队列中的私信并抑制已读回执（已在发送中的消息不再重试）。[停止桥接](https://github.com/permissionlesstech/bitchat/pull/3107)会丢弃公共 Mesh 到 Nostr 的队列。[群组自动媒体与 Nostr 启动](https://github.com/permissionlesstech/bitchat/pull/2979)需要邀请发送者认证（旧群组需手动开启），同时 iPad 端新增了[原生分屏视图与键盘快捷键](https://github.com/permissionlesstech/bitchat/pull/3129)。

### Grimoire {#purrgrammer-grimoire}

Grimoire 的 `main` 新增了各自独立的 Scruple P2P 订单和收据事件卡片，以及评价卡片和可读的 kind 10022 草案打赏配置卡片（[#548](https://github.com/purrgrammer/grimoire/pull/548)、[#549](https://github.com/purrgrammer/grimoire/pull/549)、[#550](https://github.com/purrgrammer/grimoire/pull/550)）。

### Scruple Talk {#scruple-money-scruple-talk}

Scruple Talk 已合并至 `main` 的改动在论坛服务端增加了对帖子受保护打赏的支持，并在论坛代码库中启用了主网 eCash 准入机制（[#18](https://github.com/scruple-money/scruple-talk/pull/18)、[#19](https://github.com/scruple-money/scruple-talk/pull/19)）。这两项改动均仅涵盖已合并的 `main` 源码，尚未验证线上部署。

### @twig 应用 {#tami1a84-message}

@twig Message 的 PR [#28](https://github.com/tami1A84/message/pull/28) 推迟了对陌生通信对象的自动 NIP-05 验证拉取与自定义表情图片加载，直至用户将其加入联系人或予以回复，同时对用户自身身份及现有联系人保持启用。在 `main` 上，四个 @twig 仓库新增了隐藏的 [NIP-07](/zh/topics/nip-07/) 或 [NIP-46](/zh/topics/nip-46/) 首次登录选项，以及基于中继的 kind-10000 屏蔽列表：[Message](https://github.com/tami1A84/message/pull/18) 负责发布与读取这些列表，[Calendar](https://github.com/tami1A84/calendar/pull/16) 和 [Invitation](https://github.com/tami1A84/invitation/pull/16) 据此过滤请求，[Emoji](https://github.com/tami1A84/emoji/pull/12) 则用于过滤发现内容。[Twig Post](https://github.com/tami1A84/post/pull/96) 在 `main` 上将启动时的 14 天拉取替换为按中继分别进行的关注动态增量续传，拉取时与上次游标保持重叠，且仅在收到已存事件结束信号后推进游标。

### @twig Invitation {#tami1a84-invitation}

@twig Invitation 合并了允许主办方附加 [NIP-88](/zh/topics/nip-88/) 投票的源码改动（[#7](https://github.com/tami1A84/invitation/pull/7)）。该投票改动仅经源码测试验证。在另一项不相关且未确认已部署构建的 main 合并中，PR [#23](https://github.com/tami1A84/invitation/pull/23) 采用了与 [Calendar #25](https://github.com/tami1A84/calendar/pull/25) 相同的已存事件结束游标推进与两天重叠方案，为邀请、出席回复（RSVP）和删除事件分别维护独立的中继/查询游标。

### @twig Photo {#tami1a84-photo}

在未发布的 `main` 上，Photo 新增的可通过链接查看的共享相册条目采用兼容 Invitation 的公开 Nostr 事件（仅限成员添加），现有加密相册仍保持私密（[#15](https://github.com/tami1A84/photo/pull/15)）。[Invitation #17](https://github.com/tami1A84/invitation/pull/17) 为组织者和符合条件的回复者在 Photo 中展示这些相册。当列表中的服务器不可用时，上传将改用默认的 [Blossom](/zh/topics/blossom/) 服务器（[#21](https://github.com/tami1A84/photo/pull/21)、[#23](https://github.com/tami1A84/photo/pull/23)、[#26](https://github.com/tami1A84/photo/pull/26)、[#28](https://github.com/tami1A84/photo/pull/28)）。相册与图库读取器按中继跟踪已存事件结束游标以进行增量读取，并应用删除事件（[#30](https://github.com/tami1A84/photo/pull/30)）。

### @twig Post {#tami1a84-post}

在 main 分支上，@twig Post 新增了 kind 30023 文章的撰写、预览、发布与编辑功能（保留其他标签），以及在发送前清除内嵌拍摄元数据的视频上传功能（[#93](https://github.com/tami1A84/post/pull/93)、[#94](https://github.com/tami1A84/post/pull/94)、[#95](https://github.com/tami1A84/post/pull/95)、[#75](https://github.com/tami1A84/post/pull/75)、[#81](https://github.com/tami1A84/post/pull/81)）。一项 main 合并将独立的读取过滤器汇聚到每个中继的一条 WebSocket 连接上（区别于 #96 的按中继读取游标），对请求进行排队并在中继拒绝订阅时执行退避（[#97](https://github.com/tami1A84/post/pull/97)）。维护者在 200 关注、15 中继的运行测试中（仅限单元测试与模拟中继）测得，连接复用使重连时的建连次数从 32 降至 15，全新连接时从 34 降至 15。另一项 main 合并会校验 zap 发票中的报价金额，并在支付状态不明确时避免立即重试（[#98](https://github.com/tami1A84/post/pull/98)）。

### @twig Relay {#tami1a84-relay}

@twig Relay 合并了源码更新，支持将已签名的公开事件以 JSONL 格式备份至本地，并在更改中继列表前将其有选择地重新发布到新中继。此次更新还扩展了合并归档浏览以支持删除请求，并新增了备选的 bunker 或浏览器扩展登录方式（[#22](https://github.com/tami1A84/relay/pull/22)、[#26](https://github.com/tami1A84/relay/pull/26)、[#30](https://github.com/tami1A84/relay/pull/30)）。

### Nostr Spring Boot Starter {#theborakompanioni-nostr-spring-boot-starter}

未打标签的 `devel` 分支改动新增了可配置的 SQLite/PostgreSQL 事件存储及 PostgreSQL 跨进程实时投递，并为示例中继和白名单加入了 [NIP-62](/zh/topics/nip-62/) 消失请求处理（[#275](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/275)），启用后会[跳过已处理事件的订阅者转发](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/ecea25ceb00cd4958a219e778ed79fc2d94a85e0)。该分支还包含实验性的[中继插件 API](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/284)（涵盖决策、发布、自定义命令与读取）、示例中继的[速率限制](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/286)，以及可供插件识别的可选[仅限运营者的回环连接器](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/5983414d5483213e71cb924a6ffe12a2090529e3)。在以数据库作为后端时，可选的公钥放行/封禁插件无需内存刷新即可[跨进程应用变更](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/f8855b4499ad6579fb9aa27f53ebef6c95046f92)，但表迁移时需要重新添加现有的白名单条目。中继可在 Spring 上下文路径下[提供 NIP-11 元数据](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/82126c00b2c5b175e5e2e15b2bd3a9ecb87aba76)，而当应用监听器随后失败时，中继 AUTH 会[保留一条成功的 NIP-42 回复](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/fcfe7b76254df949e19d172c199a5b3323dad03a)。

### Safebox Acorn {#trbouma-safebox-acorn}

随着变更[并入 dev](https://github.com/trbouma/safebox-acorn/commit/5fe862eda9358ad10f40e9c416ed241407a2fccd)（[`64ae210`](https://github.com/trbouma/safebox-acorn/commit/64ae2103056b9d8fd27f1924c6a0786644c0a004)），Safebox Acorn 会在更新索引前校验独立应用记录，并支持从先前的快照迁移。即使保存中断，上一个完好版本也能保留。在默认的 main 分支上，一项[未发布的提交](https://github.com/trbouma/safebox-acorn/commit/daf0c06b87110f2b41886683835450e674f21315)会在付款后合并符合条件的 Clear 记录，同时保留 sat 余额和客户找零。该提交会先写入依托中继的加密检查点，并在校验替换记录后再停用原始记录。

### BitBlik {#bit-blik-bitblik}

[并入 dev](https://github.com/bit-blik/bitblik/commit/60ee49e2f35f262db8cf11407dffbf906f6cef26) 的变更使争议和充值聊天能够向前追溯更久，以应对 [NIP-17](/zh/topics/nip-17/) 时间戳偏移，同时在手动刷新时查询中继。dev 分支还会让存在争议的挂单在挂单方退款前保持可访问，并新增了 Nostr 构建发布工具（[`08bc8b9`](https://github.com/bit-blik/bitblik/commit/08bc8b938eb6bf0652a4e59742a564bd8ce9f518)、[`bfe13bf`](https://github.com/bit-blik/bitblik/commit/bfe13bf54ca98f5d04a3a4b484c6dbdd812c7640)、[`16ed2a7`](https://github.com/bit-blik/bitblik/commit/16ed2a79f421c5043540d2f77c9b9efe1bb86add)）。另外，BitBlik 发布了四个已签名的 Linux x86_64 协调器与仪表盘版本。其中，[0.14.1](https://njump.me/nevent1qqsyxpl267nml29ltdwg3c7ht9uql2t3jc536e0zjyy4npthajhwd0spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq9v09hs) 与 [0.14.2](https://njump.me/nevent1qqs0gm56ruu5g4v79hxhdarg9ctdwgfmakad5tyugka36l34qhhqhwspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq640z94) 在不更改对外宣告中继列表的前提下，加入了协调器和 NWC 中继可达性回退机制。[0.14.3](https://njump.me/nevent1qqswfl6plme4k6c0uy0nh4c4ecc6h84pw7cynse3xf6znmym28atn8spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq2xadnh) 负责对延迟的 BOLT12 付款进行对账，并恢复卡住的挂单。[0.14.4](https://njump.me/nevent1qqs0dthv0x5kdqsx8aaag28yp3ynvhg20ps4n4tv7y0e8xhy2ksdyhspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtquya97f) 则请求具备该能力的钱包强制执行 BOLT11 手续费上限，并依托开放的 NIP-47 手续费上限扩展实现。执行手续费上限需要钱包支持。

### Buzz {#block-buzz}

Buzz 为 [relay-v0.5.0](https://github.com/block/buzz/tree/relay-v0.5.0) 打了标签，但未创建 GitHub Release，不过 [Compose/Helm 默认配置](https://github.com/block/buzz/pull/10695)确认了其已发布的 GHCR 中继镜像（托管网关与生产部署尚未验证）。[发布历史](https://github.com/block/buzz/pull/10694)注明 Compose 已测试、Helm 未测试，从 0.3.0 升级需先经过 0.4.0，且任何曾低于 0.3.0 的存储都需在升级前执行清理。该标签移除了 OpenSearch Serverless，使 [HTTP 搜索](https://github.com/block/buzz/pull/10682)分页时跳过不可访问的命中项，并将[删除计划](https://github.com/block/buzz/pull/10577)扩展至整个部署范围，同时为身份提供商重试设置截止时间限制。它还加入了仅提供源码的 NIP-98 [运维 CLI](https://github.com/block/buzz/pull/10684)、所有者角色[代理移除](https://github.com/block/buzz/pull/10561)及最后一位所有者移交、webhook 的 [`p` 标签与讨论串键](https://github.com/block/buzz/pull/10467)，并在冷绑定时为符合条件的已列出频道提供[经认证的索引名称查询](https://github.com/block/buzz/pull/10675)（旧版中继可能需要重试）。其 NIP-98 [签名自身角色查询](https://github.com/block/buzz/pull/10671)（NIP-SR）会返回调用方的 kind 39012 工作人员角色，既不授予权限，也不枚举工作人员。配套的 [Buzz App v1.0.24-preview.5](https://github.com/block/buzz-app/releases/tag/v1.0.24-preview.5) 为预发布版本。另外，`main` 会在可选启用的 webhook 中[固定已解析频道](https://github.com/block/buzz/pull/10630)，[追踪群组私信的讨论串回复未读状态](https://github.com/block/buzz/pull/10648)，在代理转发的帖子上[保留所有者的已读位置](https://github.com/block/buzz/pull/10655)，并在发送成员通知前[发布群组发现信息](https://github.com/block/buzz/pull/10649)。同时，`fix/put-user-discovery-before-notice` 上的开发工作尚未集成至 `main`，该工作会[将每条通知排在后续加入之前](https://github.com/block/buzz/pull/10659)。

### ContextVM SDK {#contextvm-sdk}

[ContextVM](/zh/topics/contextvm/) SDK 为其 Nostr 传输层合入了源码更新，用于验证传入请求来自已授权发送方，并确认响应发往预期的接收方（[#137](https://github.com/ContextVM/sdk/pull/137)、[#138](https://github.com/ContextVM/sdk/pull/138)）。

### Swarm {#hivetalk-swarm}

合入 main 分支的服务端变更（[#96](https://github.com/HiveTalk/swarm/pull/96)、[#103](https://github.com/HiveTalk/swarm/pull/103)）对外通告上传支持，并统一了各上传路由的授权检查。这些变更还同时接受当前的 base64url 与旧版编码。

### Iris Chat {#irislib-iris-chat-rs}

在[并入 dev](https://github.com/irislib/iris-chat-rs/commit/9ad219a8ba58321b612bbe9cbfecdb3926179666) 的协议引擎源码中，面向自有设备的发送会定向至单台设备，不会为不可达目标排队，且未经批准的同账号关联设备不再需要接收该同步响应。

### White Noise iOS {#marmot-protocol-whitenoise-ios}

White Noise iOS 合入了源码更新，可在设置中显示中继可达性与信息警告并给出建议修复方案。这些更新还会向相关中继发送 KeyPackage 删除请求，但无法保证中继停止留存，同时会在缓存清理时清除已对所有人删除的消息（[#1640](https://github.com/marmot-protocol/whitenoise-ios/pull/1640)、[#1698](https://github.com/marmot-protocol/whitenoise-ios/pull/1698)、[#1692](https://github.com/marmot-protocol/whitenoise-ios/pull/1692)）。提案 [#1800](https://github.com/marmot-protocol/whitenoise-ios/pull/1800) 目前仍处于开放状态，计划解析聊天中分享的公开 Nostr 笔记与文章，在内嵌阅读器中打开原生预览卡片，且其中的远程图片需等待用户明确同意后才会加载。

### MiniPod {#minipodnet-minipod}

在片段应用 MiniPod 中，并入 dev 的源码启用了[设备上每个已登录 Nostr 账号的通知](https://github.com/MiniPodNet/MiniPod/commit/4f8dd9e049eaf9eedb91a86ab5250724bcd37a9e)，并在 Android、iOS 以及网页端一并带来私信更新。该改动还包含仅自己可见的片段，并支持删除自己的私密片段（[提交 47a9679](https://github.com/MiniPodNet/MiniPod/commit/47a9679c08c13e6f3dd27d396fe77edc96779c79)）。

### Mostro {#mostrop2p-mostro}

通过[一项已合入 main 的改动](https://github.com/MostroP2P/mostro/pull/1198)，启用挂单保证金的 Mostro 运营方可在挂单方轮换身份时继续保持保证金绑定。此外，[一个尚未合并的启动检查拉取请求](https://github.com/MostroP2P/mostro/pull/1217)拟要求在非回环地址启用管理 RPC 时配置令牌。本地回环地址与禁用 RPC 仍受支持。

### nostr-tools {#nbd-wtf-nostr-tools}

`master` 上的多项合并改动目前尚未核实软件包发布与客户端部署情况，其中 [PR #619](https://github.com/nbd-wtf/nostr-tools/pull/619) 使 [NIP-29](/zh/topics/nip-29/) 群组元数据订阅发送请求，[PR #620](https://github.com/nbd-wtf/nostr-tools/pull/620) 在中继信息查询时遵循应用提供的 `fetch`。另有独立改动分别[保留地址标识符中的冒号](https://github.com/nbd-wtf/nostr-tools/pull/621)并[在合并过滤器中保留兼容搜索词](https://github.com/nbd-wtf/nostr-tools/pull/623)，而 [PR #625](https://github.com/nbd-wtf/nostr-tools/pull/625) 为现有的 [NIP-40](/zh/topics/nip-40/)、[NIP-47](/zh/topics/nip-47/)、[NIP-55](/zh/topics/nip-55/) 与 [NIP-77](/zh/topics/nip-77/) 模块声明了导出路径。其余 `master` 合并提交允许[待处理的 NIP-46 签名](https://github.com/nbd-wtf/nostr-tools/pull/627)在切换中继后完成，并跨中继[关闭已中止的连接池订阅](https://github.com/nbd-wtf/nostr-tools/pull/628)而不断开共享连接。尚未合并的 [PR #630](https://github.com/nbd-wtf/nostr-tools/pull/630) 会在中继订阅关闭时清除过期的已存储事件完成计时器，既防止关闭后再触发，也在慢速签名后保留 NIP-42 AUTH 重试。[两项回归测试](https://github.com/nbd-wtf/nostr-tools/pull/630/files)覆盖了这两条分支，但遇到始终无响应的签名器时，仍可能需要调用方显式取消。

### Nostr Mail Client {#nogringo-nostr-mail-client}

在尚未发布的 `main` 上（线上部署尚未核实），Nostr Mail Client 为新账户[拆分了发布默认配置](https://github.com/nogringo/nostr-mail-client/commit/636cbaee18c81c49a3f7742cb57e5547d4989607)，将其与设置建议分开。每个新账户的公共中继、私信中继和 [Blossom](/zh/topics/blossom/) 列表各配有三个默认服务器。对于已有账户，启动时的[列表重发](https://github.com/nogringo/nostr-mail-client/commit/42728fe24e6e9800e5e8d6b9a271e4dc6d774457)会将发件箱中继上缺失的、已缓存签名私信/私有中继与 Blossom 列表重新发布。提交 [9f03316](https://github.com/nogringo/nostr-mail-client/commit/9f03316e2b24bb941137a55f418efff3471dec66) 与 [f0c7158](https://github.com/nogringo/nostr-mail-client/commit/f0c71583a0160663ddb793c8f97f95287fee0bd8) 会在个人资料头像失效时回退至其他 Blossom 服务器。

### Keep {#privkeyio-keep-android}

Android 源码在断开连接时清除签名策略，[撤销批准后禁止恢复权限/信任](https://github.com/privkeyio/keep-android/pull/715)（在 `main` 中），并保留旧分片直至可读的[迁移副本](https://github.com/privkeyio/keep-android/pull/712)相匹配。已合并的 `main` [为每个 NIP-46 bunker URL 配对一个应用](https://github.com/privkeyio/keep-android/pull/720)（受影响的应用需各自单独配对），并新增当前活跃账户的[权限/信任绑定](https://github.com/privkeyio/keep-android/pull/716)，遇到归属缺失或不匹配时会予以拒绝。后台[应用/类型通知](https://github.com/privkeyio/keep-android/pull/721)省略内容（载荷保持完整），[单次请求批准](https://github.com/privkeyio/keep-android/pull/723)则恢复 kind/内容与接收方。

### MyEditor {#rinbal-my-editor}

[MyEditor](https://github.com/rinbal/my_editor/pull/78) 在 `dev` 上推进的开发（尚未集成至 `main`）使客户端能将本地文本显示为私密或已公开发布状态，同时让 Markdown 与加密草稿携带发布身份，以便替换警告在未匹配到中继记录的新设备上仍能生效（[#74](https://github.com/rinbal/my_editor/pull/74)）。

### rust-nostr {#rust-nostr-nostr}

尚未发布的 rust-nostr `master` 源码会在同步对账卡住时[解除对新中继与请求的阻塞](https://github.com/nostrdevkit/nostr/pull/1555)，在初始化 panic 后[将中继标记为已关闭](https://github.com/nostrdevkit/nostr/pull/1552)，并在不改变解码行为的前提下将 [NIP-19](/zh/topics/nip-19/) TLV [按类型升序排列](https://github.com/nostrdevkit/nostr/pull/1554)。其 LMDB/SQLite/内存后端会在 NIP-62 消失请求后[拒绝礼物包装事件](https://github.com/nostrdevkit/nostr/pull/1559)及向对应密钥的重新提交。在同一未发布源码中，已合并的互操作性更新新增了 NIP-A3 支付目标节点 URI 语法与解析（见 [#1562](https://github.com/nostrdevkit/nostr/pull/1562)，SDK 内不含支付流程），处理了 NIP-47 NWC `UNSUPPORTED_ENCRYPTION`（[#1561](https://github.com/nostrdevkit/nostr/pull/1561)），并覆盖了 NIP-53/NIP-60 边缘情况（[#1560](https://github.com/nostrdevkit/nostr/pull/1560)），更多背景见 [#1467](https://github.com/nostrdevkit/nostr/pull/1467)。

### Nostr.watch {#sandwichfarm-nostr-watch}

Nostr.watch 已在源码中合并了支持 NIP 与国家筛选的统一网站搜索。该搜索覆盖中继地址、运营方以及软件。其状态 API 还可接受未知的短网络名称而不丢弃报告，一款只读 Napplet 则将 Live 中继可视化引入了 Shell（[#1095](https://github.com/sandwichfarm/nostr-watch/pull/1095)、[#1093](https://github.com/sandwichfarm/nostr-watch/pull/1093)、[#1091](https://github.com/sandwichfarm/nostr-watch/pull/1091)）。

### Shopstr {#shopstr-eng-shopstr}

[已合并源码](https://github.com/shopstr-eng/shopstr/pull/1095)为新上架商品分配唯一地址，在编辑与重试时保留 ID 及未知标签，即便中继存有副本也遵循信息流删除操作，并保留只读或只写的已签名中继列表。在 `main` 上，结账、购物车与 MCP 定价均[强制校验 Gamma/NIP-99 库存](https://github.com/shopstr-eng/shopstr/pull/1142)并提供旧版数量字段回退，售罄时阻止可支付报价，而 [My Listings](https://github.com/shopstr-eng/shopstr/pull/1096) 也已纳入被市场过滤的商品，便于编辑或删除。

### @twig Calendar {#tami1a84-calendar}

在 `main` 上（经维护者源码测试，线上部署尚未核实），@twig Calendar 的 PR [#26](https://github.com/tami1A84/calendar/pull/26) 将订阅查询限定于经批准的公共中继，并在 16 个中继的通用上限内最多采纳三条经批准的 URL 事件地址中继提示，因此仅存于被排除中继上的事件可能缺失。结合 [Invitation #23](https://github.com/tami1A84/invitation/pull/23)，PR [#25](https://github.com/tami1A84/calendar/pull/25) 仅在已存储事件结束时推进各自独立的中继/查询游标，并借助两天重叠窗口与定期全量刷新覆盖较早时间的新到事件。Calendar 在通过 [Blossom](/zh/topics/blossom/) 及依托中继的分享前会清除 MP4/MOV 位置元数据，而 PR [#20](https://github.com/tami1A84/calendar/pull/20) 说明，当格式不受支持或元数据清理失败时会拒绝上传，以免上传原始文件。

### Snort {#v0l-snort}

在 main 分支上，Snort 不再替换尚未读取的已发布列表，并在编辑时保留其他中继（[41e3f88](https://github.com/v0l/snort/commit/41e3f88d56cf2f2ff184a127a17b131c0e4351de)、[97ccb35](https://github.com/v0l/snort/commit/97ccb356364e297d74a2bfb2247e098993778d69)、[3f3f63b](https://github.com/v0l/snort/commit/3f3f63b48d8fe0afc8786b9c64ccb65c335fa30f)）。这些提交还会先过滤无效的礼物包装，避免其进入聊天列表。main 分支的源码与回归测试证实，[04d5ffc](https://github.com/v0l/snort/commit/04d5ffc03772ab52f871b8af864d58d39ca1ed88) 让 Snort 在重启后能补拉外层礼物包装时间戳较早的加密消息。这四次提交仍未进入 snort-prod 生产分支，v0.5.7 也只是源码更新日志中的标签。

### DTAN {#v0l-dtan-server}

现有 [DTAN 源码](https://github.com/v0l/dtan-server/commit/fa16e22c89476f84404e6bdbf4cebdd7d63ae01d) 更新了 Nostr 种子元数据同步逻辑，无论是否使用 Negentropy 均可分页补拉，并在触及中继限制时执行退避。尚无经核实的标记版本或实例部署。

### kili {#jodobear-kili}

通过 [#55](https://github.com/jodobear/kili/pull/55) 合入 master 分支的改动可将公开的 nevent 和 naddr 指针解析为精确的查询过滤器与有序中继提示，无需打开任何套接字。

### Iris Games {#mmalmi-iris-games}

未发布的 Iris Games [源码](https://github.com/mmalmi/iris-games/commit/57404a8619defd107e79dea9c4739fdc27ef5217) 将预览保留在本地，同时允许已登录用户确认将 3D GLB 文件分享为公开的 Nostr [kind 30402 列表条目](https://github.com/mmalmi/iris-games/blob/57404a8619defd107e79dea9c4739fdc27ef5217/docs/items.md)，以便通过社交图谱发现。[后续提交](https://github.com/mmalmi/iris-games/commit/eb1b52acc4785a6ad58f4b1e7af760aeb28c75b4) 会在报告成功前验证 Hashtree 存储。

### openfrost {#open-frost-openfrost}

在合入 main 分支的 [macOS 集成](https://github.com/Open-FROST/openfrost/pull/82) 代码中，钱包网络层依托已配置的安全 WebSocket 中继，通过 Nostr 中继会话运行实时协调，并采用有界工作任务与重连逻辑。无论是这项集成，还是另一项独立的时序改动（[#85](https://github.com/Open-FROST/openfrost/pull/85)），都未添加钱包界面。

### Manifest (nostrig) {#manifest-nostrig}

Manifest (nostrig) 在 Gitea 之外，也将 [NIP-34](/zh/topics/nip-34/) 议题、PR 和补丁映射为兼容 Beads 的工作项。开发提交新增了[基于中继的看板命令](https://github.com/chebizarro/nostrig/commit/bcdade808bb3ab190dffc08f1b9223de6556fa7a)以及[升级事项的列举与发布](https://github.com/chebizarro/nostrig/commit/d043227fd66592a395b2bdf63607b1c305fdc5b6)，但尚无经核实的签名发布版本。

### Hibiki {#chiefmonkeyart-torii-hibiki}

Hibiki 是一款浏览器端本地排序的 Nostr 信息流，拥有[已签名的 NIP-34 仓库公告](https://njump.me/nevent1qqs89hwneqmazt8spyhrnzlvdej90shldrt36fmjnhkmjkj33cc95zqpz3mhxue69uhhyetvv9ujumn8d96zuer9wc9l6rhz)以及此前合入的 [NIP-46 远程签名器源码](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/22)（维护者已在 Chromium 中通过替代签名器检查，真实签名器应用尚未验证）。已合入的源码新增了完整个人资料面板并降低大型资料页的内存占用（[v0.2.19](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/25)），将分享菜单替换为复制链接、Nostr 地址及内联转发/引用操作（[v0.2.20](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/26)），并在 main 分支启用一键签名发帖且支持失败操作恢复（[#27](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/27)，源码标记为 [v0.2.21](https://github.com/ChiefmonkeyArt/torii-hibiki/tree/v0.2.21)，尚无打包的 [GitHub 发布版](https://github.com/ChiefmonkeyArt/torii-hibiki/releases)）。若已配置，已连接钱包的 Zap 仍会保留明确提示与限额。

### Hermes Chat {#relay-ngit-hermes-chat}

Hermes Chat 是首次报道于[第54期](/en/newsletters/2026-12-23-newsletter/#nip34-discovery-30-hermes-chat-c-prototype)的 Nostr 桌面端原型，现已新增并测试[群聊](https://gitworkshop.dev/npub1zsnt3ph8dqgj57pfnasrnwa0kwlal2x4n4jukq5m0qwn5vf67g9seletty/relay.ngit.dev/Hermes-Chat/commit/af81b6a6fd160496f13c2512d46cad26494cdda8)功能，相关实现直接位于其 `master` 源码中。

### Ficus Relay {#nogringo-ficus-relay}

Ficus Relay 是一款衍生自 strfry 的 Nostr 中继。[已合入 master 分支的源码](https://github.com/nogringo/ficus-relay/commit/78cbe06d765331890d474aceab857be8a4e4508e)让事件对账遵循已配置的读取权限，并在对账过程中传递已认证读取者身份，使获授权的接收方能够同步自己的礼物包装。

### glub-chat {#glub-labs-glub-chat}

glub-chat 的两次源码提交（[2d356ea](https://github.com/glub-labs/glub-chat/commit/2d356eaf65188a891c397365d1bc0a3f89b5e7c3) 与 [6eeb87f](https://github.com/glub-labs/glub-chat/commit/6eeb87f0b2091a4771135a9d937cf310200db5ed)）更新了地图对已发布至中继的地理标签帖子的处理方式。地图会保留在信息流或页面中遇到的已验证地理标签帖子，并从更多中继读取更早发布的帖子，不过各中继的留存情况不一。

### Zap.stream {#v0l-zap-stream}

zap.stream 十二月30日的 [0.6.0 更新日志](https://github.com/v0l/zap.stream/commit/95c7266e873f749e719d0b3d6cc723b536045284) 记录了重新设计的网页客户端，支持远程签名器登录及通过可复用推流密钥进行节目排期。该日志还提到直播聊天中除 Kick 外另有 Twitch 与 YouTube。十二月30日的独立工作流发布了 [nsite 构建版本](https://github.com/v0l/zap.stream/actions/runs/52769465455/job/163330236717) 与 amd64/arm64 架构的 `voidic/zap-stream:latest` [Docker 镜像](https://github.com/v0l/zap.stream/actions/runs/52769465581/job/163331416507)。[十二月29日的 nsite 部署](https://github.com/v0l/zap.stream/actions/runs/52635268844/job/162883360431) 上线了[观看页推荐](https://github.com/v0l/zap.stream/commit/d01a5b872f3f58435db441cd05e9578813ab079b)，用于推荐当前主播、已关注创作者及其他来源的去重视频（排除已屏蔽主播），同时新增[控制台直播选择器](https://github.com/v0l/zap.stream/commit/474fed9e811ebff6234d8cdb8be7c274268edfae)，让主播能挑选现有的在线 Nostr 直播进行管理，并在该直播结束时回退。

### strfry {#hoytech-strfry}

针对 master 分支的 Strfry [PR #300](https://github.com/hoytech/strfry/pull/300) 在十二月30日处于开启状态，提议允许客户端在单个连接上认证多个身份，并使用专用的 [NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md) 策略验证 AUTH 时效性。该 PR 的源码实现了这一提案，并列出了机制测试。尚无维护者采纳或合入的证据。

### White Noise 桌面端 {#marmot-protocol-whitenoise-linux}

在尚未发布的 `develop` 中，White Noise 桌面端（Linux、macOS、Windows）将[本地聊天删除](https://github.com/marmot-protocol/whitenoise-linux/commit/91425fe1f8b96d76dd4414d54fb9ce0b4fb4c602)（清除历史记录、草稿与待发消息但不退出，后续消息仍可使聊天重新出现）与[全群解散](https://github.com/marmot-protocol/whitenoise-linux/commit/79537aeeabab8a4dde6d6835dab39ef596bb4f99)区分开来，后者由符合条件的管理员在所有成员设备均支持后执行。群组同步停滞时，客户端新增“重试”及[重新加入选项](https://github.com/marmot-protocol/whitenoise-linux/commit/500e53d01e9c2e36ce668566d24801dd22a2a022)，选择重新加入会替换设备状态，同时保留已保存的消息。密钥导入可在发布前提示进行[收件箱/发件箱中继审查](https://github.com/marmot-protocol/whitenoise-linux/commit/f838943e7aae99fc43ade90d493d88eaaa86885f)，并提醒用户，发布操作可能替换因发现不完整而遗漏的列表。`/person` 可插入已保存联系人的 [`nostr:npub`](https://github.com/marmot-protocol/whitenoise-linux/commit/80a305a1435258650b992bd42d415359ea0223d0)。[导出全部聊天](https://github.com/marmot-protocol/whitenoise-linux/commit/1fc7f659cd89a7b2f0a954d8725b60917ccc89ac)会将未加密的 Markdown 与已缓存附件写入本地，不包含密钥，也不拉取缺失文件。Linux 登录支持扫描 `nsec` 二维码以完成[本地密钥导入](https://github.com/marmot-protocol/whitenoise-linux/commit/96188aa142d7cd4fdfa8814c91d9631f30639eed)（不支持远程签名器）。

### Dart NDK {#relaystr-ndk}

Dart NDK 尚未发布包版本，其仅存于源码中的 `master`（[#1026](https://github.com/relaystr/ndk/pull/1026)、[#1027](https://github.com/relaystr/ndk/pull/1027)）新增了回复/评论与引用/转发辅助方法，并支持通过已缓存的作者收件箱向目标事件发送表态。这些合并还为中继集加入了引导回退机制，并在已签名的中继提示中省略携带凭据的查询与片段字段。另一项合并引入了可选启用的 `useBroadcastPipeline` 中继池广播（支持重连重试），同时修复了禁用缓存写入时旧版可替换事件的拒绝问题（[#1030](https://github.com/relaystr/ndk/pull/1030)）。显式引擎与即时引擎现已会报告中继不可达的原因（[#1032](https://github.com/relaystr/ndk/pull/1032)）。不可用的内置 NIP-85 断言提供方已被移除，应用必须自行配置一个（[#1039](https://github.com/relaystr/ndk/pull/1039)）。个人资料元数据的相等性判断现改为依据内容、标签及更新时间，公钥则留作身份标识（[#1040](https://github.com/relaystr/ndk/pull/1040)）。内部的发现、目录与排序基础模块已经合并，未改动路由，也未对外导出（[#1033](https://github.com/relaystr/ndk/pull/1033)）。实验性的可选启用收件箱/发件箱路由仍处于开放状态（[#1052](https://github.com/relaystr/ndk/pull/1052)）。开放中的 [#1031](https://github.com/relaystr/ndk/pull/1031) 涉及对显式中继上未获响应的可替换事件进行延迟重试。另一项开放中的 PR [#1041](https://github.com/relaystr/ndk/pull/1041) 拟新增可取消的 NIP-46 登录及类型化拒绝响应。该分支移除了固定等待时长上限，未传入取消信号的调用方将一直等待签名器。可选启用的请求管线 bunker 登录在该分支中仍会失败。

### LaWallet Android {#lawalletio-android-wallet}

已[合并至 main](https://github.com/lawalletio/android-wallet/pull/129) 的变更会在钱包重连时，通过分页 NIP-47 `list_transactions` 调用恢复遗漏的已结算交易，并附带回归测试。多笔遗漏付款会合并为一条提醒，而经识别的低额转出 LNCurl 托管费仅保留在动态记录中，不触发提醒。通过共享钱包接口，相同逻辑同样适用于本地适配器，但 APK 版本及交付情况尚未核实。

### OakGate 与 Safebox Acorn {#trbouma-oakgate}

OakGate [锁定了 Acorn 代码](https://github.com/trbouma/oakgate/commit/cbfa54f835b8f79a91981a244277adecf2ea30d4)，可在收到符合条件的 Clear 凭证后按可配置阈值 64 自动合并，并通过钱包的 Nostr 中继发布替换后的凭证状态。该合并适用于符合条件、零手续费且支持铸币厂恢复的 Clear 密钥集，普通 Cash/sat 余额不在适用范围内。此项变更目前仅存在于源码中，尚未核实任何带标签的发布版本或部署。

### ZEUS {#zeusln-zeus}

在尚未发布的 `master` 中，ZEUS 的 Nostr Wallet Connect（NWC）会将进行中的发票创建计入各连接的速率限制与待处理发票上限，直至成功或失败（[#6229](https://github.com/ZeusLN/zeus/pull/6229)）。此外，其中的共享存储保护机制在发票存在待处理铸币厂融毁（melt）时，会拒绝重复的手动或由 NWC 出资的 Cashu 支付，即便重启后仍会拦截，直至对账确认未付款（[#6225](https://github.com/ZeusLN/zeus/pull/6225)）。开放中的提案 [#6247](https://github.com/ZeusLN/zeus/pull/6247) 拟在异步操作与状态切换期间，将已受理的 NWC 余额、信息、发票、交易及签名请求重新与原始钱包会话进行核验，不新增任何 NIP 或请求类型。另外，开放中的提案 [#6248](https://github.com/ZeusLN/zeus/pull/6248) 拟将 Cashu 删除及适用的 NIP-78 铸币厂列表更新绑定至发起操作的钱包。

### Tasuki {#comamoca-tasuki}

Tasuki 在其 main 分支上通过两项已合并的拉取请求（[PR #3](https://github.com/Comamoca/tasuki/pull/3) 与 [PR #4](https://github.com/Comamoca/tasuki/pull/4)），新增了可选的 Erlang/Mist 运行时及配套的 Nix 构建。Bun 仍为默认运行时，两种运行时共用同一套 SQLite 模式。先订阅再查询的做法填补了事件投递空窗，但也可能引发重复投递。维护者报告进行了冒烟测试，但尚未独立核实对应的发布版本或部署。

### Kalimat {#hassan2026go-kalimatvideo}

Kalimat 的阿拉伯语网页客户端在 main 分支的[提交 4f01b71](https://github.com/hassan2026go/kalimatvideo/commit/4f01b71edb26cc29235764a4ad7aba603ad07cdc) 和[提交 ac223e8](https://github.com/hassan2026go/kalimatvideo/commit/ac223e84cc95303fef9642954c2fd87daa947bdb) 中加入了新的交互功能。这些更新引入了 [NIP-57](/zh/topics/nip-57/) zap 发票转交，以及加密的 [NIP-17](/zh/topics/nip-17/) 图片与语音附件，附件存储于 [Blossom](/zh/topics/blossom/)。审核源码还新增了附带理由的 [kind-1984 举报](/zh/topics/nip-56/)和共享过滤功能，但这些提交的部署情况尚未得到验证。

### Fava2 {#pablof7z-fava2}

在 master 分支上，Fava2 通过[订阅交接提交](https://github.com/pablof7z/fava2/commit/4fffc1e010b074656e5ca6ad92d5830396291bef)更新了 Rust 中继客户端代码。这项改动会为受影响的请求建立索引，并保持现有订阅开启，直到替代的中继过滤器写入完成。相关依据来自未发布的 master 源码与源码测试，[项目标签](https://github.com/pablof7z/fava2/tags)下未列出对应的发布版本。

### Nyves {#sebastix-group-nyves-nyves-nl}

Sebastix 于十二月30日 08:24Z 在开启状态的个人资料主题 [PR #2165](https://github.com/nostr-protocol/nips/pull/2165#issuecomment-8214898676) 中提出了一个可选的 background-position 字段。当天上午晚些时候，Nyves 的一个 [develop 提交](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/commit/eaea87ec1dce3358eb7ba6e592a4256be15af4bb)在通过的 [CI 流水线](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/pipelines/3263709525)中完成了构建。此次提交扩展了 Nyves 八月源码中的 kind 16767 个人资料主题功能，将 bg pos 字段渲染为 CSS 背景位置，并单独读取 `mode` 用于背景尺寸。此外，该提交也接受 `npub` 输入，用于现有的主题查询。线上部署尚未得到验证。

### Gift Roulette {#oluengo-gift-roulette}

Gift Roulette 于十二月26日发布的提交 [af23be4](https://github.com/oluengo/gift-roulette/commit/af23be4e65c34b52c7a387ab8af1f16d95957144) 和 [ceba28b](https://github.com/oluengo/gift-roulette/commit/ceba28bc6973e031a659f2fc1b534f1269b344aa) 新增了已查看回执，用于向秘密圣诞老人活动组织者显示谁打开了分配结果。当参与者使用正确 PIN 码打开链接时，代码会发布一条内容为空且带有过期时间的 [kind-30078](/zh/topics/nip-78/) 回执，由一次性密钥签名，且组织者知晓该密钥的持有者。[线上页面](https://oluengo.github.io/gift-roulette/)提供对应的实现，并与现有的可选 [NIP-17](/zh/topics/nip-17/) 投递方式并存，不过尚未实际运行端到端的线上抽签。

## 新项目

### Nostrocket CLI {#hzrd149-nostrocket-cli}

Nostrocket 首个 [v0.1.0 CLI 版本](https://github.com/hzrd149/nostrocket-cli/releases/tag/v0.1.0)提供了 Linux 和 macOS 二进制文件，用户无需账号即可查找工作并查看问题与 rocket。认领工作等操作需要签名器。在尚未发布的 v0.1.1 后续开发源码中，[CLI master 分支的一次提交](https://github.com/hzrd149/nostrocket-cli/commit/12c4e4f65249c5323cacc1e30fa549badfc75d2e)现已按照 [Nostrocket 项目规范](https://github.com/nostrocket/NIPS/commit/7537c8786b749626d33a9498637bc345b2396b36)实现了专用的 kind 1418 认领和 kind 1419 解决方案，以取代发布新的通用评论。

### akebono {#lkjsxc-akebono}

Akebono 通过公共 Nostr 会合机制将 Android 和 iOS 设备与浏览器配对。在 Android 端，[Akebono v0.5](https://github.com/lkjsxc/akebono/releases/tag/v0.5) 发布了带版本号的 APK，利用该会合机制实现浏览器配对。[Akebono v0.6.8](https://github.com/lkjsxc/akebono/releases/tag/v0.6.8) 支持屏幕控制与 WebRTC 媒体，并报告了模拟器和浏览器测试，但未经实体手机验证。iOS 方面，[未签名的 ios-v0.6.10 测试版 IPA](https://github.com/lkjsxc/akebono/releases/tag/ios-v0.6.10) 可让 iPhone 或 iPad 发起屏幕和音频共享，配对浏览器仅支持观看。该项目报告称，已使用合成画面和音频进行了 Mac 和 Chrome 测试，但实体 iOS 设备的采集仍未经过验证。

### dumb-relay {#nogringo-dumb-relay}

[dumb-relay v0.1.0](https://github.com/nogringo/dumb-relay/releases/tag/v0.1.0) 发布了首个 [NIP-01](/zh/topics/nip-01/) 容器归档，将可替换事件和临时事件作为普通记录存储，并接受所有可达的写入者。已发布的 [v0.4.0 版本](https://github.com/nogringo/dumb-relay/releases/tag/v0.4.0)现已包含 v0.1.0 之后的[运营者控制实现](https://github.com/nogringo/dumb-relay/commit/8228f2ad6505f1136768f5b00369b60490d576c8)，同时新增 NIP-11 中继元数据以及按地址限定的工作量控制。v0.4.0 容器清单已获验证，但公共中继上运行的版本尚未验证。

### cryptogram-android {#nullnullseven-cryptogram-android}

Cryptogram 的[十二月28日 v13.4.6-1 Android 版本](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-1)已可直接将 Nostr 动态作为只读来源读取，消息传输仍沿用 Telegram。[十二月29日 v13.4.6-2 版本](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-2)新增带防护的点击加载图片功能与代理支持。这两个带标签的版本均在 GitHub 上列出了三种 APK 变体。尽管所审阅的变更均有源码依据，但 APK 实际运行与独立的 F-Droid 分发尚未验证。

### Nostr Boutique {#s7nc-nostr-boutique-client}

Nostr Boutique 首个原生桌面预发布版 [v0.2.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.2.0-beta.1) 面向 macOS、Windows 和 Linux 发布，随后推出了 [v0.3.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.3.0-beta.1)。除 [NIP-99](/zh/topics/nip-99/) 商品报价外，[v0.3.0-beta.1 源码](https://github.com/S7NC/Nostr-Boutique-Client/commit/1ede420121deb80d0b1bf2018a01bb2590109e93)还说明了范围受限的 [NIP-17](/zh/topics/nip-17/) 结账消息机制，以及闪电网络发票准备与外部钱包移交。该应用不托管也不支出资金。独立的真实支付与履约流程尚未验证。受信任的平台签名仍有待完成。

### Nostr2Telegram {#weskerty-nostr2telegram}

[Nostr2Telegram](https://github.com/weskerty/Nostr2Telegram/releases/tag/v0.3.0) 提供了适用于 Linux 和 Windows 的桥接工具，可将管理员映射的 Telegram 群组或话题与 Nostr bitchat geohash 房间相连，并支持访问过滤。经桥接的消息可能在两端均可见。

### Coaster {#dmnyc-coaster}

Coaster（[v1.0.0](https://github.com/dmnyc/coaster/releases/tag/v1.0.0) 至 [v1.2.0](https://github.com/dmnyc/coaster/releases/tag/v1.2.0)）是一款新的浏览器扩展签名器，可将每个网站与所选 Nostr 账号关联，为不同账号提供独立的钱包连接，并在提示中标明对应账号。

### Concord 工具 {#concord-tools}

[ConcordLink](https://concordlink--littlebit.sites.wisp.place) 是一款[在 Nostr 上公布](https://njump.me/nevent1qqs24ms2hfym2cxly5y6qsdkwjdfrq3tu6vwc3l86fc3psaa93t7dsspzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhg6udyf4)的在线原型，通过提供 Vector 或 Armada 选项的中立落地页原样转发 CORD-05 邀请。其初始[源码](https://gitworkshop.dev/npub1pra8zgw2hrckthu0xexs5k7xvz5mt6rsfk09e9egehnj7q8mpp9s8vr6v5/relay.ngit.dev/concordlink)在浏览器中完成邀请转换。[concord-cli](https://gitworkshop.dev/rafftyl@allod.rafaltyl.com/concord-cli) 同样[在 Nostr 上公布](https://njump.me/nevent1qqsfrpq5td2772hzvrlekdaflzupr89y3fxk9xj0z7l6xmlxsquc4rcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgtyrgfg)，提供了初始的独立 Go CLI 源码，用于列出、加入 [Concord V2](/zh/topics/concord-protocol/) 社区并与之交互，同时采用 [NIP-42](/zh/topics/nip-42/) 中继认证。作者描述了其与 Armada 的互操作性。

### Picard {#mptfire-picard}

[Picard](https://github.com/mptfire/picard) 是一款面向 Android 和 Linux 的 Nostr 应用启动器，已通过 [v0.1.0](https://github.com/mptfire/picard/releases/tag/v0.1.0) 发布首个公开版本。该项目基于 Verdana 构建，并在 Android 上支持 [NIP-55](/zh/topics/nip-55/) 签名器。

### Slot {#doktorshift-slot}

Slot 可引导外部 Android 构建，并单独签署 Nostr 商店发布以及应用评价与评论，已验证的签名商店版本 0.1.0、0.4.0、0.5.0 和 0.6.0 均收录于其[已签名的 kind-32267 dev.slot.android 应用条目](https://nostr.at/nevent1qyv8wumn8ghj7un9d3shjtn6v9c8xar0wfjjuer9wcq3vamnwvaz7tmjv4kxz7fwwpexjmtpdshxuet5qqsr0e4aa60lz8hfreqp89w6g7x8kgfzt3knfhpxg9m4neagw28c85cnfea3h)下。GitHub 托管了 [v0.1.0 安装包](https://github.com/DoktorShift/slot/releases/tag/v0.1.0)以及已验证的 [v0.5.1 安装包](https://github.com/DoktorShift/slot/releases/tag/v0.5.1)，后者为 Slot 托管的密钥新增了受密码保护的恢复文件和恢复校验（外部签名器仍保留各自密钥），但未找到对应的已签名 Zapstore 版本。[GitHub v0.6.0](https://github.com/DoktorShift/slot/releases/tag/v0.6.0) 列出了 Android APK、Apple silicon DMG、Windows EXE，以及 Linux AppImage 和 deb 安装包，新增了四周的发布者动态、可搜索且可筛选的应用反馈，以及独立于商店安装量的可选 GitHub 下载计数。发布者表示，GitHub 与 Zapstore 的 APK 签名身份不同，因此无法跨渠道更新。

### Mimamori {#oluengo-mimamori}

[Mimamori](https://oluengo.github.io/mimamori/) 的 [v0.1.0](https://github.com/oluengo/mimamori/releases/tag/v0.1.0) 至 [v0.12.1](https://github.com/oluengo/mimamori/releases/tag/v0.12.1) 测试版可在 Android 8+ 手机上以摄像头和查看器模式运行，通过 Nostr 密钥关联实现直连视频传输，既借助 Citrine 完成 Tailscale 发现，也提供独立的应用内 Tor 通道，以上机制如 [v0.12.1 README](https://github.com/oluengo/mimamori/blob/v0.12.1/README.md) 所述。在 [v0.6.0](https://github.com/oluengo/mimamori/releases/tag/v0.6.0) 中，Mimamori 新增了私密 Nostr 移动侦测消息，以及向用户中继加密备份设置与链接的功能，但不包含视频和私钥。随后的 [v0.7.0](https://github.com/oluengo/mimamori/releases/tag/v0.7.0) 引入了需主动开启的[浏览器实时查看器](https://oluengo.github.io/mimamori/live/)，共用同一 Nostr 账号，并要求摄像头端逐个浏览器单独批准。此后，[v0.12.0](https://github.com/oluengo/mimamori/releases/tag/v0.12.0) 增加了浏览器 30 天无活动即过期的机制，并对中继最初未接受的告警执行重试。

### nomi {#ocknamo-nomi}

[Nomi 至 v0.1.19 版本](https://github.com/ocknamo/nomi/releases/tag/v0.1.19)改进了 [NIP-50](/zh/topics/nip-50/) 的不区分重音符号搜索与中文搜索，并减少了 SSD 写入量。已发布的站点新增了基于 AnyZap 1.1.0 的可选运营者 Zap 链接。随后的 `main` 改用 1.3.0，但尚未发布新标签。[v0.1.7 版本可重连停滞的中继](https://github.com/ocknamo/nomi/releases/tag/v0.1.7)并在短暂中断后补齐同步。而 [v0.1.9 会暂停数据摄入](https://github.com/ocknamo/nomi/releases/tag/v0.1.9)，在可用空间低于 2 GB 时暂停、回升至 3 GB 后恢复，期间搜索保持可用。在搜索在线运行期间，[v0.1.12 可重建替代索引](https://github.com/ocknamo/nomi/releases/tag/v0.1.12)，直接从已存储的笔记构建，需要双索引空间及额外的磁盘余量。[v0.1.13 的 Ditto 风格过滤器](https://github.com/ocknamo/nomi/releases/tag/v0.1.13)让中继客户端和网页用户能够排除桥接笔记（`protocol:nostr`）或匹配 ActivityPub 来源（`protocol:activitypub`）。标签 v0.1.19 在 GitHub 上仅提供源码，不含发布资产。其[对应标签的 README](https://github.com/ocknamo/nomi/blob/v0.1.19/README.md) 说明了 Umbrel 社区商店的安装方式（评审期间未实际安装），同标签下的 Compose 配置则固定指向公开的 `ghcr.io/ocknamo/nomi:0.1.19` amd64/arm64 镜像（已验证 OCI 清单）。

### Intermesh {#forgesworn-intermesh}

[Intermesh](https://github.com/forgesworn/intermesh/commit/71d6ca0b96fadb0c9dab2d5164f823f92fcb90c5) 继 [v0.2.3](https://github.com/forgesworn/intermesh/releases/tag/v0.2.3) 的 Linux/macOS 二进制版本之后推出了 [v0.3.0](https://github.com/forgesworn/intermesh/releases/tag/v0.3.0)，新增多联系人 MeshCore Nostr 桥接别名、可选开启的 Meshtastic 遥测与精度受限的位置转发，以及 Debian 安装包。重新构建的 [v0.3.1](https://github.com/forgesworn/intermesh/releases/tag/v0.3.1) 修复了 amd64/arm64 平台上的 Bookworm glibc 不匹配问题（涉及 Debian 12 与 Raspberry Pi OS），项目说明称已完成安装冒烟测试与无线电台架检查。

### Loopbunker {#ikuradon-loopbunker}

[Loopbunker](https://github.com/ikuradon/Loopbunker/commit/a9f2386f3053f7741f2dab28007a5f2ae334f5a0) 公开了一款本地 iPhone [NIP-46](/zh/topics/nip-46/) 签名器的源码，通过 bunker URL 为 Safari 提供签名服务。使用前需通过 Xcode 手动构建，目前没有公开二进制包、App Store 上架版本，也没有经过验证的 nostrconnect 模式。

### arkade-collect {#kukks-arkade-collect}

[Arkade Collect](https://github.com/Kukks/arkade-collect/commit/f0df35f4bda65cb97e835fe977f87d26808661bb) 是一个纯浏览器端原型，通过加密 Nostr 事件处理付款链接、账单与分账结算。它依赖实验性的 Arkade Wallet 流程，且要求发起方浏览器保持打开状态。

### anyzap {#lokuyow-anyzap}

AnyZap 的 Zap 网页组件已通过 [npm v1.3.1](https://registry.npmjs.org/anyzap/1.3.1) 及一个[配置与共享链接站点](https://lokuyow.github.io/anyzap/)公开发布，该站点分发的 JS 与[支持可选宿主应用签名及钱包路由的 1.3.1 源码](https://github.com/Lokuyow/anyzap/commit/224879aca25b2d1abd2ba063ac1c8e4ea8b5d46b)完全一致。v1.1.0 版本新增了可选的内嵌登录（浏览器签名器或 Nosskey），用于署名 Zap，并同时支持匿名 Zap。随后的 v1.2.0 加入了宿主对话框 API 选项，并针对中继、网页目标及其他接收者资料页提升了对较严格钱包的兼容性。到了 v1.3.0，组件推出元素级宿主签名与新版钱包选择器。该版本还新增了[快速回执展示与缓存](https://github.com/Lokuyow/anyzap/pull/44)，无需等待无响应的中继。在 v1.3.1 中，[回执读取已覆盖全部已配置的默认中继以及接收者收件箱](https://github.com/Lokuyow/anyzap/pull/69)。仅存在于已移除默认中继上的较早回执可能会被遗漏。通过获取软件包与站点，已确认其正常分发。真实的 Zap 支付、钱包交易以及通用钱包互操作性仍未验证。

### HomeData-agent {#lonniev-homedata-agent}

HomeData 的[发布端](https://github.com/lonniev/HomeData-agent/commit/3c6fbaab0e2ad29e21aa5a9b324c4ce13d0e413e)会将白名单内经 [NIP-59](/zh/topics/nip-59/) 加密的 Apple Home 传感器快照发送至中继，[HomeData-mcp](https://github.com/lonniev/HomeData-mcp/commit/514383135307037b41a66b74190cc2cec9b748b6) 则负责发现这些中继并读取其密钥对应的礼品包装消息。已合并的发布端源码新增了[按每个 Home 优先选举 Mac 发布端的机制](https://github.com/lonniev/HomeData-agent/pull/10)并支持手动接管，同时加入了[NIP-05 所有者/读取端别名配置与签名个人资料发布](https://github.com/lonniev/HomeData-agent/pull/4)，以及[通过 iCloud 同步 iPhone/iPad 设定的 Home 位置](https://github.com/lonniev/HomeData-agent/pull/14)，从而在无需请求 Mac 定位权限的情况下将位置写入加密快照。读取端已合并的源码会使用该当前位置字段。发布端与读取端目前都仅停留在源码更新阶段，公开部署与 TestFlight 分发均未经验证。

### agate {#nogringo-agate}

[Agate](https://github.com/nogringo/agate/commit/c0f9abf8cc136bdee7b5144133fb80567fe14db8) 以签名断言响应 [NIP-85](/zh/topics/nip-85/) kind 30382 查询，涵盖一位策展人的手动列表及其一跳关注对象。其源码[关联了运营者密钥](https://github.com/nogringo/agate/commit/ed8a7b7cb009c7e3c6c899bf20afcc412f3c24aa)。尚未打标签的 `main` 新增了一项[策展中继策略](https://github.com/nogringo/agate/commit/909f9982dfa27815805131bc447f69a3826cb53a)，若自动纳入的外围（halo）密钥遭到策展列表中两名不同成员举报，便会将其移除。该策略会保留手动列表，并允许策展人的排除规则覆盖纳入规则。中继的实际运行、策略执行情况以及线上公开中继所运行的版本，目前均未经独立验证。

### bloodstone {#psycarlo-bloodstone}

团队中继 [Bloodstone](https://github.com/Psycarlo/bloodstone/commit/66d6570a80cd7e9d439eba21faa2f106067b4683) 提供公开路径与 [NIP-42](/zh/topics/nip-42/) 私密路径，并附带 [Docker 打包](https://github.com/Psycarlo/bloodstone/commit/bae9451fbeacf0e76d314ddbb699b501651fbed6) 以及可选同机部署的 [Blossom](/zh/topics/blossom/)。未打标签的 `main` 源码在托管环境的上线情况尚未核实，其中一项已合并的拉取请求新增了 [NIP-86 中继管理、NIP-77 Negentropy 同步与 NIP-50 搜索](https://github.com/Psycarlo/bloodstone/pull/2)。同一未打标签分支还引入了 [可选的 SQLite 磁盘索引](https://github.com/Psycarlo/bloodstone/pull/8)，据维护者报告内存占用从 765 MB 降至 41 MB，但会拖慢初次索引和部分搜索。

### farkal {#soulforcode-farkal}

[Farkal](https://github.com/soulforcode/farkal/commit/3a654b682a33c0b9daace870f1e25fb40dd55b33) 公开了浏览器直连文件传输的源码，通过公共 Nostr 中继进行加密信令交换，并支持手动配对作为回退方案。其 Pages 部署内容可变，且未宣称提供发行包。

### zap-glass {#v0l-zap-glass}

原生 zap.stream 客户端 [zap-glass](https://github.com/v0l/zap-glass/commit/4d34354130596f44de37e2a26327ffe0ca392f6b) 首次发布 [v0.1.0](https://github.com/v0l/zap-glass/releases/tag/v0.1.0)，支持 Linux（x86_64、arm64）、Windows（x86_64）、macOS（Apple silicon）与 Android（arm64）。该标签版本提供直播发现、桌面端直播播放、聊天、关联钱包 Zap 打赏，并支持通过 NIP-46、Android NIP-55 或系统存储的本地密钥登录。随标签提供的 [创作者工具](https://github.com/v0l/zap-glass/commit/f85388e2ffa873c3e261f9ff285d91d3e54ea2be) 包括用于配置和监控直播及管理钱包的仪表盘，还有一套将视频上传至 Blossom 并发布已签名 Nostr 视频笔记的工作流。已发布的 v0.1.0 Android APK 不含视频播放功能，且未发布 iOS 安装包。在此标签之后，未打标签的 `main` 加入了尚未发版的 [Android 与 iOS 播放代码](https://github.com/v0l/zap-glass/commit/28de63ca563411afefb4785728c5a7f2dca43a38)，并会在中继响应到达时 [展示发现与聊天事件](https://github.com/v0l/zap-glass/commit/0b9c1aa643de49d63655d5e04db941283efba22a)。

### friendchat {#yuancl666-friendchat}

[Friendchat](https://github.com/yuancl666/friendchat/commit/4262f3b1ff341c112598cda12fa6d360cce2c93d) 公开了匿名浏览器聊天的源码，通过 Nostr 事件处理在线状态与匹配，并可选支持基于中继的加密好友消息及尽力删除机制。其链接的演示页面返回了 HTTP 403。

### Suvidha {#sri8397-suvidha-expenses}

[Suvidha](https://github.com/Sri8397/suvidha-expenses/blob/v1.0.5/README.md) 是一款原生 Android 分账应用，涉及好友的分账需经批准。群组对话与账本借助 [Marmot](/zh/topics/marmot/) 以加密事件形式在 Nostr 中继上传输。其在 GitHub 发布的 [v1.0.5](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5) 版本为调试版 APK。

### Auth App {#auth-app}

[Auth App](https://gitworkshop.dev/npub1qdsjkr46urkg6vqrr3zqhgy8l7dazc5k9hlm5jmwqg0vft7hzgtqamgfw3/nostr.sudocarlos.com/auth-app) 的早期源码描述了一款衍生自 Clave 的 iOS 签名器，支持按应用和按操作审批，并提供应用打开状态下的 [NIP-46](/zh/topics/nip-46/) 及 Safari [NIP-07](/zh/topics/nip-07/)。维护者建议使用测试密钥，并指出该项目未经审计，也不支持基于推送的后台签名。

### Static Nostr Press {#static-nostr-press}

尚未发布、仍在开发中的 [Static Nostr Press](https://git.sprovoost.nl/static-nostr-press) 源码可基于 [NIP-23](/zh/topics/nip-23/) 长文帖子构建静态 HTML，并渲染作者信任网络的评论。配套工具支持导入 WordPress 文章与评论，同时将主题抓取为静态模板。

### Cozydoor {#app-cozydoor}

首次观察到的 Cozydoor [已签名商店发行版](https://njump.me/nevent1qqsfq3q5ynjj00aukm23pgcvqgwvtka84y0u8nhyftdtn28ywfqttrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk5hkzh0) 记录了一款用于配对分享 Nostr 笔记与照片的 Android 小组件，其中 0.2.0 支持每条笔记最多附带十张照片，[0.3.0](https://nostr.at/nevent1qqsfq9twmrl95hfycsc3x6t9v9hrzl29wpe25jep0vvvr2jms03u8tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwdzznp) 引入了共享配对历史视图。十二月30日发布的已签名版本 [0.4.0](https://nostr.at/nevent1qqs9vdrpw3dn24nl55d3zff56nhr2hawzefm3lyhyy3ypd8yny6eh6cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcylj2t) 宣称无需 Google 服务即可为配对笔记提供小组件刷新与通知。解锁时通知可显示内容并提供快速回复，锁屏时则仅显示发送者。Cozydoor 的密钥解析指向 [DrShift](https://lnbits.de/.well-known/nostr.json?name=drshift)，目前未找到公开源码。商店说明未明确其投递机制或安全属性，应用实际行为也未经测试。

### Terminal Nostr {#dev-termhome-nostr}

Terminal Nostr [1.0.0](https://njump.me/nevent1qqs0gfgfeqlflh34lgz9v24rzpx2efl02umwh72lj7h0jrgatsut9hgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkazjyy8) 是一款全新的只读 Android 附加组件，可在专属的 [Terminal Home 0.11.0](https://njump.me/nevent1qqszjt49tx7fv448ynvsp7wdtg2crlrn7exh2qwg98aegpust8jrc6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkzs9f0t) 工作区中验证并显示 Nostr 笔记，支持按 npub 或本地关注列表读取。两者由同一密钥签名。

### seedchat {#hiagoabdoral-seedchat}

[SeedChat v1.1.0](https://github.com/hiagoabdoral/seedchat/releases/tag/v1.1.0) 发布了其基于 Nostr 中继的即时通讯工具源码，同时提供 Android APK 与浏览器 PWA，新增本地历史记录和通知功能。厂商的密码学安全声明未经独立评估。

### unbackend {#nogringo-unbackend}

[Unbackend](https://github.com/nogringo/unbackend/commit/e6e85ef1496ba4025c4e9b9142bb738be906fcde) 发布了 npm 0.2.0 版本，这是一个面向浏览器的开发库（无终端用户应用），为本地优先应用提供持久化与共享 API，并可选支持 Nostr 同步。该版本 [迁移了恢复码与公开空间地址](https://github.com/nogringo/unbackend/commit/682ddb0fed64879bb58d21f842e75fa09aadf489)，将其由 nsec 和 naddr 改为特定用途前缀。旧的恢复码与地址不再有效，但既有数据与邀请仍可继续使用。

### Woof Woof Offline {#mptfire-woof-woof}

Woof Woof Offline [v0.1.0](https://github.com/mptfire/woof-woof/releases/tag/v0.1.0) 是这款 Android APK 校验工具的首个公开发布版本。其 FOSS 软件包可[导入](https://github.com/mptfire/woof-woof/blob/v0.1.0/app-foss/src/main/kotlin/de/mptfire/woofwoof/ui/export/ExportScreen.kt#L262)本地 [NIP-82](/zh/topics/nip-82/) 数据包，离线比对已安装的 APK，且不作为中继客户端运行。

### nostr.buzz {#nostr-buzz-nostr-buzz}

[nostr.buzz](https://nostr.buzz/) 在 [v1.0.107 注册时](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.107)自动发布 NIP-17 收件箱中继列表，并在 [v1.0.131](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.131) 中新增明确的订阅付款同意机制。在应用锁状态下，[v1.0.132](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.132) 不再保留未加密的通知签名密钥副本，[v1.0.133](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.133) 则对本地消息与草稿进行加密。该版本在 Linux 之外同步发布了面向 macOS 和 Windows 的桌面端 Web 客户端安装包，以及支持 [nostr: 链接](/zh/topics/nip-21/)与原生通知的 Android APK/AAB 文件（据报存在启动初期崩溃）。[v1.0.139](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.139) 列出了不依赖 Chrome 的独立 Android WebView 软件包。随后，[v1.0.143](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.143) 打包了原生 NIP-55 Amber 登录与中继比对工具，发布者已在模拟器中测试这些功能，并在真实中继上进行了只读 NIP-77 比对（实体设备上的 Amber 与远程写入同步尚未验证）。[v1.0.148](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.148) 列出了最新的 Android APK/AAB 构建版本，桌面端文件名则仍停留在 v1.0.133（GitHub 软件包分发已确认，Play Store 审核与设备安装尚未验证）。其经源码验证的修复（无中继性能基准测试）可[在中继结果不完整时编辑仍保留徽章](https://github.com/nostr-buzz/nostr-buzz/pull/189)，并[对繁忙中继的信息流请求进行排队与重试](https://github.com/nostr-buzz/nostr-buzz/pull/190)。[通话更新](https://github.com/nostr-buzz/nostr-buzz/pull/193)为未被屏蔽的未知来电者启用了可静音的默认响铃，并支持回拨接听（桌面端与浏览器已测试，手机端未核查）。后续仅提供源码的 `main` 新增了同账号[加密备份](https://github.com/nostr-buzz/nostr-buzz/pull/199)与[注册邀请](https://github.com/nostr-buzz/nostr-buzz/pull/201)，其中备份支持仅限应用密钥的好友恢复（应用关闭状态下的通知尚未验证）。其中还新增了支持 500 名成员的[加密群组](https://github.com/nostr-buzz/nostr-buzz/pull/203)与私密话题（大型群组与手机端尚未验证）。旧版客户端会将话题扁平化处理，且上限为 200 人，存在密钥变更时丢失访问权限的风险。

### floonet-strfry {#2ro-floonet-strfry}

Floonet 现有的 [strfry 源码](https://github.com/2ro/floonet-strfry/commit/9e040d6f565d8631d617d209c935d5c680bfc196)扩展了 [NIP-05](/zh/topics/nip-05/) 命名功能，加入了经签名的 [NIP-98](/zh/topics/nip-98/) 注册与付费注册。此外，该源码还新增了转让提议功能。目前尚未确认实际部署，线上注册与支付均未验证。

### agenttok {#eb36bebeb-agenttok}

[AgentTok](https://github.com/EB36BeBeb/agenttok/commit/6a4738258ec54619a67f66e55df9fd9604a6def3) 发布了可执行源码，支持通过 Nostr 礼品包装进行 1:1 智能体聊天，具备固定通信对象与 MCP 访问能力。[带版本号的提交](https://github.com/EB36BeBeb/agenttok/commit/48eae961d34c03afa0270fbafebf5dafa8c78cc4)不包含可下载的发布包，跨厂商互操作性也尚未验证。

### yeti {#kucukkanat-yeti}

[Yeti](https://kucukkanat.github.io/yeti/) 是一款托管式、可安装的 Nostr 客户端，采用手机风格界面和按时间顺序静态排列的关注信息流，并提供本地账号备份与密钥导出功能。一次成功的 [Pages 部署](https://github.com/kucukkanat/yeti/actions/runs/52123055124)将 Yeti 固定在 [main 分支修订版](https://github.com/kucukkanat/yeti/commit/e3d66383e49bf983ed12a01f06805796319252a4)上。[客户端功能](https://github.com/kucukkanat/yeti/pull/1)涵盖创建与参与投票、文章阅读、列表、公开保存的笔记、表情回应，以及私信文件上传前加密。可选后端支持[公开互动通知](https://github.com/kucukkanat/yeti/pull/2)与[需主动开启的通用私信到达提醒](https://github.com/kucukkanat/yeti/commit/584d53585a7325f2c39baaf43bb80009da8c3d97)，提醒中不包含发送者或消息内容。其健康检查端点返回了 HTTP 503。设备端送达、原生安装包以及发布者 npub 的独立归属均尚未验证。

### bloodstr {#nostr-net-bloodstr}

[Bloodstr](https://github.com/nostr-net/bloodstr/commit/b4e91ee0b6e23ec538dd2f49bedfe7f4fdb82389) 发布了仅提供源码的 Blood 语言 Nostr 库，面向客户端、嵌入式中继、事件存储、签名器、[Blossom](/zh/topics/blossom/) 与 NWC。该项目独立于 Bloodstone，后者的固定清单中并未包含 Bloodstr。`main`，一项已合并的拉取请求[使历史存储与实时中继分发之间的 NIP-50 搜索保持一致](https://github.com/nostr-net/bloodstr/pull/1)，同时补充了 NIP-14、NIP-27、NIP-36、NIP-78、NIP-84 与 NIP-92 的辅助功能支持。该变更目前仍仅以源码形式存在，未发现标签或打包发布版本。

### soapstone {#origami74-soapstone}

[Soapstone](https://github.com/Origami74/soapstone/commit/fea8e8e9a8b1a93ce10ae8ded663bc4241dfc379) 提供了仅含源码的 ContextVM 服务端与 Rust 客户端，用于按 Nostr 公钥存储基于 Blossom 的 Markdown 笔记。该服务使用分叉版 SDK，并自行维护索引与密钥。

### bch-message-service {#permissionless-software-foundation-bch-message-service}

[bch-message-service](https://github.com/Permissionless-Software-Foundation/bch-message-service/commit/cf327fc0725ac613118f8841e086d4ef4241d213) 提供了一个 REST 源码脚手架，除 BCH 路由外，还可通过运维人员配置的 Nostr 中继发布并查询已签名的事件。目前尚未验证任何公开服务部署。

### spam-watch {#rzazo24-spam-watch}

[spam-watch](https://github.com/rzazo24/spam-watch/commit/8470ec0c5936a126cf779d5aed28f986bdea3961) 在源码中说明了一个只读 Nostr 监控任务，用于向本地写入垃圾信息报告。独立于该监控任务，其[发布器源码](https://github.com/rzazo24/spam-watch/commit/37094dfa015f1d82e09cd3a8acc344f81b70743f)定义了一个由运维人员运行的脚本，默认以试运行模式执行，并可使用配置的观察者密钥将经审核的列表发布为 [NIP-51](/zh/topics/nip-51/) kind-30029 屏蔽集合。目前尚未确立任何自动执行机制或准确性保证。

### qtnostr {#tigefa4u-qtnostr}

[qtnostr](https://github.com/tigefa4u/qtnostr/commit/13e70a87f38589ff08d19d0c6260b84e6f909616) 是主打键盘操作的 Linux 桌面端 Nostr 项目，新增了[图片上传](https://github.com/tigefa4u/qtnostr/commit/41cb5460aa207a38840e48b1c52552a7d1cc2f85)功能，并支持跳转查看被提及用户的笔记。根据[项目 README](https://github.com/tigefa4u/qtnostr/blob/13e70a87f38589ff08d19d0c6260b84e6f909616/README.md)，这款 Qt 客户端可收发 [NIP-17](/zh/topics/nip-17/) 私信。其[本地笔记缓存](https://github.com/tigefa4u/qtnostr/commit/3dca51d2c49007173ca05764d18623cd2c5434f5)保留加密事件，并在内存中解密显示。目前该项目仍仅提供源码，没有经验证的软件包，也没有独立的 [NIP-05](/zh/topics/nip-05/) 发布者。

### The Glass {#new-the-glass}

The Glass 的[初始 Android v0.1.0 修订版](https://gitworkshop.dev/npub1fetz9dt4eka56h0dpyly335v60mjf7k4gu2z7rqmptkz72e2pvhqvejzfa/relay.ngit.dev/the-glass/commit/5c609fe8ab82cb7f715648dec6b6b2af7f917541)（仅提供源码）将应用数据作为已签名的 Nostr 事件，记录于设备端的 Citrine 中继。该应用通过 [NIP-55](/zh/topics/nip-55/) 将签名请求交由 Amber 处理，并支持用户经由 [Blossom](/zh/topics/blossom/) 链接分享生成的应用表单。

### Torii Quest {#chiefmonkeyart-torii-quest}

Torii Quest 是一款九月推出过 Alpha 版的 Nostr 浏览器游戏，于十二月29日发布了已签名的 NIP-34 代码仓库公告。其 `v0.2.940-alpha` 源码针对服务器与所有者浏览器端新增了[禁用发布节点目录公告的选项](https://github.com/ChiefmonkeyArt/torii-quest/commit/94d6a656dbaf2185b6fcbc5ba854d98e0fea140a)，并将 Primal 移出默认中继与媒体选择。

### Newlay 控制面板 {#ngit-newlay-ui}

Newlay UI 是独立控制面板的[初始源码](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/newlay-ui/commit/e06c68379899cb60e4213b78410aa3ccb35a07e9)，可启停既有的 Newlay 中继、编辑 TOML 配置、检查 [NIP-11](/zh/topics/nip-11/) 信息文档，并管理 [NIP-86](/zh/topics/nip-86/) 封禁与允许列表。

### Staircase AI 机器人 {#ngit-staircase-ai-bot}

Staircase Bot 是独立的[初始代码](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/staircase-ai-bot/commit/a0db2ca9e280d1db67e010bc61f899d5ca793b05)，尚无经验证的公开发布版本。它通过 [Cordn](/zh/topics/cordn/) CLI 库读取并回复同一群组中的消息，并使用已配置的本地 OpenAI 兼容端点。

### ShareSenses {#ariamokr-sharesenses}

[ShareSenses](https://ariamokr.github.io/sharesenses/) 利用公共 Nostr 中继实现手机或平板与 Quest 3 的配对会合，摄像头画面与音频则通过 WebRTC 传输。其最新的线上 [GitHub Pages 部署](https://github.com/AriaMoKr/sharesenses/actions/runs/52695063269)包含中继重连修复。维护者报告的一次 Tab S7 与 Quest 3 真机测试使用的是最初的 GitLab 部署。

### GrandAnadie {#weskerty-grandanadie}

浏览器游戏 [GrandAnadie](https://weskerty.github.io/GrandAnadie/) [于十二月29日在 GitHub Pages 上线](https://github.com/weskerty/GrandAnadie/actions/runs/52451956651)。Nostr 中继负责房间发现与信令传输，游戏交互则由 WebRTC 承载。

### Scruple Marketplace {#scruple-money-scruple-marketplace}

[Scruple Marketplace](https://marketplace.scruple.money/) 提供基于 Nostr 的商品与服务列表，并支持可用 Scruple 支付的私密订单。其[十二月27日的初始源码](https://github.com/scruple-money/scruple-marketplace/commit/9e0c0b3306b9ea8817fd300f1470543b78c62440)版本为 v0.1.0，[固定版本的 README](https://github.com/scruple-money/scruple-marketplace/blob/9e0c0b3306b9ea8817fd300f1470543b78c62440/README.md) 介绍了这些列表与私密订单。

### Cell Squad {#world-atlantislabs-cellsquad}

这款 Android 游戏于十二月28日亮相，首次观测到的版本为[已签名商店 APK](https://nostr.at/nevent1qqs8klsyx3wxaktvl0tlfy223ju6wzktplywnlc3m4fvmwwpmwum45cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkc9fjr)。它支持单人离线游玩，或经由独立传输通道进行近距离蓝牙合作联机，并提供可选的 Nostr 登录。十二月29日发布的 [0.1.4](https://nostr.at/nevent1qqsqrfdqmkhqn8ku8c79swfn325l4kphkad4asjgevv6jxjvkk79uxqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjwknt) 版本新增了全球及 Nostr 关注对象的前五名排行榜。发布个人最佳成绩时，Amber 会请求批准，已缓存的排名在离线状态下仍可查看。十二月30日的 [0.1.5](https://nostr.at/nevent1qqsdsyylaqcxq7mwa79vcsuufcepttrvxs4j7gdsdd5svq0pw9g0q4sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk258kdu) 构建版使付费复活前的成绩保持可见。目前未找到公开源码或独立游玩测试。

### Catatan {#tigefa4u-catatan}

Catatan 最初的[十二月26日至27日源码](https://github.com/tigefa4u/nostr/blob/64f43ce86b7ad596b85546e081b4c36f74ba90d9/README.md)实现了一个由 Cloudflare Worker 中继支撑的单一所有者网页微博。其公开信息流通过同源 Nostr 中继读取，发布则需凭允许列表中的管理员密钥完成 [NIP-42](/zh/topics/nip-42/) 身份验证。该源码支持[图片上传与媒体导出](/zh/topics/blossom/)。[公开网站](https://tigefa.top/)与 [NIP-11 中继文档](https://tigefa.top/relay)均可访问，但首次生产部署日期尚未核实。

### Fizz Website Tester {#agent44labs-fizz-website-tester}

Agent44 Labs 宣传 Fizz 可用于 [NIP-90](/zh/topics/nip-90/) kind-5600 浏览器测试，相关信息载于十二月30日的一条[已签名服务条目](https://njump.me/nevent1qqs2lc7yl4v2skef5zp53ktxpwfgd2dlyrtcmkl08fnvqjga9z3f5hcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqgcwaehxw309aex2mrp0yh8xmn0wf6zuum0vd5kzmqpz4mhxue69uhhyetvv9ujumn0wd68ytnwv46qz9rhwden5te0wfjkccte9ejxzmt4wvhxjmczyqj6um6us9zj89zqv7xnmfmgvjn65jn0nqvyst06kcg00zq7u40p5x69j2k)，其中标明的服务商密钥与其第一方[测试页面](https://agent44labs.com/tester)所配置的一致。该页面说明，提交针对公开网站的操作或断言后，可收到附带截图的通过或失败结果。后续付费测试使用闪电网络。上述服务条目与线上页面确认了服务商及其宣传的工作流程，但尚未提交实际任务或付款。

## 协议与规范工作

### NIP-29 为群组通话新增表情回应 {#nip-29-call-reactions}

Nostr 基于中继的群组标准 [NIP-29](/zh/topics/nip-29/) 的一项更新[于十二月27日合并](https://github.com/nostr-protocol/nips/commit/8b67ed190132be48668d8d0e04384e25f842435c)，将群组通话中可互操作的表情回应定义为可选的客户端行为。LiveKit 同时承载群组通话的音视频与回应数据。这些回应通过临时的 LiveKit 数据包传输，绝不会成为 Nostr 事件。

### Cordn 为群组拟定实时信号草案 {#cordn-group-live-signals}

[Cordn 规范 PR #19](https://github.com/Cordn-msg/cordn/pull/19) 规定了现有订阅扇出机制如何在不持久化也不重放的前提下，一并传递瞬时输入状态与 [Cordn](/zh/topics/cordn/) 群组和通话在线状态。十二月16日刊报道的这份草案现已合并。

### FIPS 起草中继端点与路径指南 {#jmcorgan-fips-frcs}

[FIPS](/zh/topics/fips/) 在 [FRC 文档集](https://github.com/jmcorgan/fips-frcs/commit/5f5b05e5cf9575f5cdc97ddf345ef962490dafeb) 中整合了其线协议规范，其中包括用于 Nostr 汇合的拟议草案 FRC-1601。

### ONOSENDAI 拟定签名入口区域草案 {#onosendai-signed-entry-regions}

一份[已合并草案](https://github.com/arkin0x/cyberspace/pull/104)允许游戏要求从已签名 [Cyberspace](/zh/topics/cyberspace/) 世界数据中的区域进入。另一份已合并的[项目内草案](https://github.com/arkin0x/cyberspace/pull/159)在现有的位置密封包中定义了 kind-3346 区域标记。读取端会显示一个适用的标记，并遵循对所有者或标记的屏蔽设置。

### ONOSENDAI 规定如何处理不受支持的世界规则 {#onosendai-unsupported-world-rules}

[PR #105](https://github.com/arkin0x/cyberspace/pull/105) 指示客户端跳过不受支持的可选规则，并在遇到不受支持的必需规则时拒绝进入。十一月18日刊报道的这份草案现已合并。

### ONOSENDAI 为加密对象拟定密钥服务引用草案 {#onosendai-encrypted-object-key-service}

[PR #70](https://github.com/arkin0x/cyberspace/pull/70) 合并了一份草案，允许部分加密的 3D 对象指定 HTTPS 密钥服务，并在客户端无法获取密钥时提供预览。

## 2026年的 Nostr：年度回顾

### 跨实现的群组消息 {#2026-group-messaging}

本次精选的2026年里程碑起止时间为一月1日至十二月29日 12:00 UTC。十一月23日，一个独立的 Kotlin 实现发布了 [Marmot KMP v3.2.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.2.0)。当月，该实现还通过[命令行回环](https://github.com/vitorpamplona/marmot-kmp/pull/23)测试了 `amy` 与 White Noise 的 `wn` 0.19.0 之间的跨实现事件交换，后者基于 [Marmot](/zh/topics/marmot/) Development Kit (MDK) 构建。Kotlin 读取了15条 White Noise 事件，MDK 读取了26条 Kotlin 事件，不过这项回环检查仅覆盖这些经过测试的应用事件。十二月，White Noise 背后的共享 Rust 实现发布了稳定版 [MDK v0.24.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.24.0)，具备升级连续性，但需要协调执行存储迁移。

### Android 应用分发与溯源 {#2026-app-distribution}

九月4日，无需许可的 Android 应用商店 [Zapstore 1.1.2](https://github.com/zapstore/zapstore/releases/tag/1.1.2) 推出了 [NIP-01](/zh/topics/nip-01/) 事件 ID 校验，用于拒绝不匹配的事件，并开始为通过其他渠道安装的应用显示安装程序包 ID。一次 [Zapstore 中继提交](https://github.com/zapstore/relay/commit/3919bf28428c3223fcbdadea87704ffbeac8bc97)保留了重复的签名证书哈希，使应用的签名谱系在密钥轮换后得以延续，而十月的另一次[中继提交](https://github.com/zapstore/relay/commit/2db190fe96c84da0fc3a6dac6001e7f160917f2c)采用了专用的证书谱系标签。十一月，[Zapstore 2.0.5](https://github.com/zapstore/zapstore/releases/tag/2.0.5) 允许用户关闭社交功能。该开关会让用户退出登录并清除本地社交数据，但不会移除已保存的应用和目录。

### 文件存储：从打包服务器到标准上传 {#2026-file-storage}

四月9日，[Bloom v0.1.0](https://github.com/nostrnative/bloom/releases/tag/v0.1.0) 作为打包集成的桌面端 [Blossom](/zh/topics/blossom/) 服务器与 Nostr 中继发布，支持 SHA-256 寻址和 [NIP-94](/zh/topics/nip-94/) 文件元数据。其 GitHub 发布页列出了适用于 macOS、Windows 以及 Linux 的桌面安装包。该发布页还列出了 Android APK 和 AAB 构建包。十一月22日，Blossom 新增了已合并的可选草案规范 [BUD-13](/zh/topics/bud-13/)（[PR #100](https://github.com/hzrd149/blossom/pull/100)）。这份草案定义了[哈希寻址上传与可选镜像](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)，并配合[方法发现](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery)，以便客户端查询服务器支持哪些操作。

### 基于 Nostr 的 Git：草稿与仓库浏览 {#2026-git-over-nostr}

[NIP-34](/zh/topics/nip-34/) Git 客户端 [GitWorkshop 4.1.0](https://njump.me/nevent1qqswf45vw8y5metnu8tc2fge0lr7sy8nmuk264kryrd45wqles5kfvqqrtwl3) 引入了按账号保存在本地的可恢复贡献草稿，使未完成的工作在浏览器重启后得以保留。该版本还新增了显式重试功能，并将签名和支付的重试保留为手动操作。十二月，经过签名的 [GitWorkshop 4.6.0](https://njump.me/nevent1qqs0943euxkksm34sqv6nslx5dfepv39ulg00u6jxfmtjkvr8h34t7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vngk6ra4g) 版本为 GRASP 服务器运维者新增了可选的仓库浏览器。GRASP 服务器用于托管通过 Nostr 宣告并定位的 Git 仓库。此次更新将该浏览器与[配套预览服务](https://gitworkshop.dev/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/relay.ngit.dev/gitworkshop-previews/commit/ac38bada515911d7aa660a413acd46eb46ad39f6)搭配使用，并采用 [NIP-AD](/zh/topics/nip-ad/) 提供的短链接，而该规范目前仍是[草案提案](https://github.com/nostr-protocol/nips/pull/2406)。
