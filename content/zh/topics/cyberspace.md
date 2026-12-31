---
title: "Cyberspace 协议"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace 是一种面向共享 3D 空间的 Nostr 协议，规范定义于 [arkin0x/cyberspace 仓库](https://github.com/arkin0x/cyberspace)，并与 ONOSENDAI 客户端相关联。经过签名的 Nostr 事件用于在空间中放置对象，并将虚拟化身的移动记录为一条跳步链，每次跳步都附带一份供验证者校验的证明。

## 对象与门

[携带对象合并](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)将 SNO 对象所携带的对象纳入父载荷。根表会在向任何中继拉取前先解析 `a` 地址放置项，每个条目均以载体作者的密钥为索引，因此根表副本优先于拉取到的引用。若条目存在但无效，则会生成占位符，且不会触发拉取。被携带的对象密封在包（bag）内，从包中重新发布对象时，除非用户另行选择，否则会省略该对象自身的表。

[门与箱子外观合并](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)新增了 kind `3341` 的门。每扇门对应特定高度处的一个房间，房间密钥由位置密钥与门秘密值结合派生。房间包采用密封处理，并支持多扇门或嵌套门。轮换门锁时应当（SHOULD）轮换该秘密值并重新密封房间。箱子会采用首个适用于其闭合或开启形态且格式规范的 look 标签，若载荷出错则视为无外观。门的测试向量仍在等待首个实现。

这两项变更在十月还是开放提案，如今已成为规范性正文。

## 移动证明

[抽样余数修订](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)将跳步证明承诺改为带有 16 个抽样揭示的 Merkle 密封模余数。验证者可直接校验字长大小的余数，无需重建大型根。树结构与位置密钥保持不变，新增的 `proof`、`mn` 和 `mp` 标签均为必填项。

唯一的豁免是一份[旧版跳步精确 ID 列表](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)，收录了 2658 个通过该项目公开审计的版本 1 跳步 ID，并剔除了 8 个未通过的跳步。不设基于日期的宽限期。那次审计的普查读取了一个中继，遗漏了一个 feeds 中继，因此该列表无法证明涵盖了完整的历史记录。

[规范性签名链向量](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)为 158 条合成移动链（140 条为移植，18 条为新增）锁定了判定结果、位置和失败点。独立的[非规范性跳步证明黄金向量](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)涵盖 7 个证明者跳步和 26 个验证者用例，以便其他语言的移植实现比对精确编码。若有出入，以规范正文为准。

这些合并修改的是规范本身。它们并不表明哪些客户端会验证新证明或渲染门，也不作任何硬件性能声明。

---

**主要来源：**
- [区域标记草案](https://github.com/arkin0x/cyberspace/pull/159)
- [签名世界数据中的进入规则](https://github.com/arkin0x/cyberspace/pull/104)
- [必选与可选世界规则](https://github.com/arkin0x/cyberspace/pull/105)
- [密钥服务与加密对象预览](https://github.com/arkin0x/cyberspace/pull/70)
- [Cyberspace 规范仓库](https://github.com/arkin0x/cyberspace)
- [父载荷中携带的 SNO 对象](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [门与箱子外观](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [抽样余数跳步证明](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [经审计的旧版跳步 ID 列表](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [规范性签名链向量](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [可移植跳步证明黄金向量](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**提及于：**

- [第 55 期简报](/zh/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [第 54 期简报](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [第 53 期简报：Cyberspace 为移动和建造者名称建立索引](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [第 49 期简报](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [第 46 期简报](/en/newsletters/2026-10-28-newsletter/)
