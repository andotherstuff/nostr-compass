---
title: "BUD-13：基于路径的 Blossom 上传"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 是 Blossom 的一项可选规范，用于通过 `PUT /<sha256>` 上传 blob，其中路径携带请求体的小写十六进制哈希。服务器会对接收到的确切字节计算哈希。若哈希不匹配，服务器将返回 `409 Conflict`，并必须丢弃该 blob。客户端探测 `OPTIONS /<sha256>`，当 `Allow` 和 `Access-Control-Allow-Methods` 均包含 `PUT` 时，即表明服务器支持该方式。该规范还定义了从远程源进行的可选 `POST /<sha256>` 镜像。Route96 在其 PR #101 中合并了一项实现，提交前会在请求独占的临时文件中为每次上传计算哈希，并保留了旧版端点。2026年十一月22日，[已合并规范](https://github.com/hzrd149/blossom/pull/100)拉取请求向 Blossom 仓库添加了用于哈希寻址上传和可选镜像的 [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)，同时加入了[方法发现](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery)，使客户端能够检查服务器支持哪些操作。

## 主要来源

- [hzrd149/blossom PR #100：BUD-13 提案](https://github.com/hzrd149/blossom/pull/100)
- [BUD-13 已合并规范](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101：基于路径的上传](https://github.com/v0l/route96/pull/101)

## 提及于

- [第55期简报](/zh/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [第45期简报](/en/newsletters/2026-10-21-newsletter/#route96)
