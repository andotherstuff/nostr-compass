---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn 是一种由协调器辅助的 [MLS](/zh/topics/mls/) 消息协议，运行于 [ContextVM](/zh/topics/contextvm/) 和 Nostr 之上，在 [Cordn 仓库](https://github.com/Cordn-msg/cordn)中开发。尽管名称相近，它与 Concord 是彼此独立的项目。用户可以在一个或多个协调器上发布兜底 KeyPackage，以便他人向其发起邀请。

## 跨设备的协调器声明

同一用户的设备共享一份加密元数据文档，其中记录了兜底 KeyPackage 以及当前发布该 KeyPackage 的协调器集合。[PR #12](https://github.com/Cordn-msg/cordn/pull/12) 于十月30日合并，将该集合从累积并集改为当前发布声明。采纳对等设备的集合会完整替换本地声明，使撤回同样生效，已关联设备由此不再复活已移除的协调器关系。

缺少 `coordinators` 字段表示旧版或未知条目，不得将其解读为撤回。显式空数组则说明该 KeyPackage 未发布在任何位置。完全取消发布时，设备保留同一个 KeyPackage 条目，并将其声明集合置空。较新的条目若带有声明，便构成显式轮换并取代旧条目，而单纯新生成且未发布的条目不会顶替当前的邀请入口。

存在未发布本地撤回或轮换的设备，在自身发布落地前会暂缓采纳较旧的对等设备声明集合。每次撤回都由前一个显式声明集合减去新集合得出，而非可变的本地标记。

无法访问的协调器仍可能保留着孤立的远程副本。撤回并不能证明该副本已被删除，自动消解也不得重新采纳它。后续可以通过显式重新添加使其恢复一致。客户端可以选择在采纳撤回时一并停用自动覆盖，这属于本地策略。

这项变更属于已合并的协议文本，不对应客户端版本发布。

---

**主要来源：**
- [实时群组信号草案](https://github.com/Cordn-msg/cordn/pull/19)
- [Cordn 仓库](https://github.com/Cordn-msg/cordn)
- [Cordn PR #12](https://github.com/Cordn-msg/cordn/pull/12) - 跨设备收敛的协调器声明集合

**提及于：**

- [简报 #55](/zh/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [简报 #53：Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [简报 #52：Cordn 协调器与临时 CVM](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [简报 #52：Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [简报 #52：Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**另见：**
- [MLS（消息层安全）](/zh/topics/mls/)
- [ContextVM](/zh/topics/contextvm/)
