---
title: "BUD-13: 경로 기반 Blossom 업로드"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13은 경로에 본문의 소문자 십육진수 해시를 담아 `PUT /<sha256>` 요청으로 블롭을 업로드하는 선택적 Blossom 명세입니다. 서버는 수신한 바이트를 그대로 해시합니다. 해시가 일치하지 않으면 `409 Conflict` 응답을 반환하고 해당 블롭을 폐기해야 합니다. 클라이언트는 `OPTIONS /<sha256>` 요청으로 서버를 탐색하며, 이때 `Allow` 및 `Access-Control-Allow-Methods` 모두에 `PUT` 값이 포함되면 지원됨을 나타냅니다. 이 명세는 원격 소스에서 가져오는 선택적 `POST /<sha256>` 미러링도 정의합니다. Route96은 PR #101을 통해 각 업로드를 커밋 전에 요청이 소유한 임시 파일에서 해시하고 레거시 엔드포인트를 유지하는 구현을 병합했습니다. 2026년 십일월 22일, [병합된 명세](https://github.com/hzrd149/blossom/pull/100) 풀 리퀘스트로 해시 주소 지정 업로드와 선택적 미러링을 위한 [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)이 Blossom 저장소에 추가되었으며, 클라이언트가 서버에서 지원하는 작업을 확인할 수 있도록 [메서드 탐색](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery)도 함께 포함되었습니다.

## 주요 출처

- [hzrd149/blossom PR #100: BUD-13 제안](https://github.com/hzrd149/blossom/pull/100)
- [병합된 BUD-13 명세](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: 경로 기반 업로드](https://github.com/v0l/route96/pull/101)

## 언급된 곳

- [뉴스레터 #55](/ko/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [뉴스레터 #45](/en/newsletters/2026-10-21-newsletter/#route96)
