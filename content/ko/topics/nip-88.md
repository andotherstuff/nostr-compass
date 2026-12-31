---
title: "NIP-88: 투표"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88은 nostr-protocol/nips 저장소에 병합된 초안 상태의 선택적 NIP이다. kind 1068 투표는 레이블을 `content`에 담고, 선택지는 각각 영숫자 ID와 레이블을 짝지은 `option` 태그로 나열한다. 응답을 보낼 곳은 `relay` 태그에 명시한다. `polltype`은 `singlechoice`(기본값) 또는 `multiplechoice`를 선택하며, `endsAt`은 마감 시점을 설정한다.

kind 1018 응답은 `e` 태그로 투표를 참조하고, 선택한 ID를 `response` 태그에 나열한다. 클라이언트는 이 응답을 투표의 릴레이에 게시한다. 집계할 때는 투표 제한 범위 안의 가장 최근 응답을 사용해 공개키당 한 표만 센다. 한 사람당 한 표임을 증명하거나 비밀 투표를 구현하려면 별도의 메커니즘이 필요하다.

주요 출처는 [NIP-88 원문](https://github.com/nostr-protocol/nips/blob/master/88.md)이다. 뉴스레터 45는 Feather 구현을 다룬다. 뉴스레터 48은 Amethyst, noStrudel, Coracle, Wisp for iOS가 응답을 집계하는 방식을 비교한다.

## 주요 출처

- [NIP-88: 투표](https://github.com/nostr-protocol/nips/blob/master/88.md)

## 언급된 곳

- [뉴스레터 #55](/ko/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [뉴스레터 #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [뉴스레터 #53: iris-kit, 투표·신고·아티클과 Cashu 지갑 브리지 공유](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [뉴스레터 #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [뉴스레터 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [뉴스레터 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
