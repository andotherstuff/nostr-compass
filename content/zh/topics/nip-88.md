---
title: "NIP-88：投票"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88 是一项处于草案阶段的可选 NIP，已合并至 nostr-protocol/nips 仓库。kind 1068 投票将其显示文本放在 `content` 中，并以 `option` 标签列出各个选项，每条标签都将字母数字 ID 与对应的显示文本配对。`relay` 标签指明响应发往何处。`polltype` 用于选择 `singlechoice`（默认值）或 `multiplechoice`，`endsAt` 则设定截止时间。

kind 1018 响应通过 `e` 标签引用该投票，并在 `response` 标签中列出所选 ID。客户端将其发布到该投票的中继。计票时每个公钥只计一票，以投票限制范围内的最新响应为准。证明一人一票或实现无记名投票需要独立机制。

主要来源：[NIP-88 正文](https://github.com/nostr-protocol/nips/blob/master/88.md)。第 45 期简报介绍了 Feather 的实现。第 48 期简报对比了 Amethyst、noStrudel、Coracle 和 Wisp for iOS 如何统计响应。

## 主要来源

- [NIP-88：投票](https://github.com/nostr-protocol/nips/blob/master/88.md)

## 相关提及

- [第 55 期简报](/zh/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [第 54 期简报](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [第 53 期简报：iris-kit 共享投票、举报、文章以及 Cashu 钱包桥接](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [第 49 期简报](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [第 45 期简报](/en/newsletters/2026-10-21-newsletter/#feather)
- [第 48 期简报](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
