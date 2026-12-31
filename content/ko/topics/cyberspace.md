---
title: "Cyberspace 프로토콜"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace는 공유 3D 공간을 위한 Nostr 프로토콜로, [arkin0x/cyberspace 저장소](https://github.com/arkin0x/cyberspace)에 명세되며 ONOSENDAI 클라이언트와 연관되어 있다. 서명된 Nostr 이벤트는 공간에 오브젝트를 배치하고 아바타 이동을 홉 체인으로 기록한다. 각 홉에는 검증자가 확인하는 증명이 담긴다.

## 오브젝트와 문

[운반 오브젝트 병합](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)은 SNO 오브젝트가 운반하는 오브젝트를 상위 페이로드의 일부로 편입한다. 루트 테이블은 릴레이 조회에 앞서 `a` 주소 배치를 해석한다. 각 항목이 운반 오브젝트 작성자의 키 아래에 색인되므로, 조회로 가져온 참조보다 루트 사본이 우선한다. 존재하되 유효하지 않은 항목은 플레이스홀더를 반환하며 조회를 유발하지 않는다. 운반 오브젝트는 가방 안에 봉인되며, 가방 속 오브젝트를 다시 게시할 때는 사용자가 달리 선택하지 않는 한 해당 테이블이 생략된다.

[문과 상자 외형 병합](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)은 kind `3341` 문을 추가한다. 각 문은 특정 높이의 방 하나를 식별하며, 방 키는 위치 키와 문 비밀값의 조합에서 파생된다. 방 가방은 봉인되며, 여러 문이나 중첩된 문도 지원된다. 잠금을 교체할 때는 비밀값도 함께 바꾸고 방을 다시 봉인하는 것이 권장된다(SHOULD). 상자는 닫힌 형태나 열린 형태에 맞게 올바르게 구성된 첫 번째 look 태그를 사용하며, 페이로드 처리에 실패하면 외형이 적용되지 않는다. 문 테스트 벡터는 첫 구현을 기다리고 있다.

두 변경 사항은 시월에는 열린 제안 상태였으나, 이제 규범적 명세 본문이 되었다.

## 이동 증명

[표본 잉여 개정](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)은 홉 증명 커밋먼트를 16개의 표본 오프닝을 갖춘 머클 봉인 모듈러 잉여로 변경한다. 검증자는 큰 루트를 재구성하지 않고도 워드 크기의 잉여를 확인한다. 트리와 위치 키는 바뀌지 않으며, 새 `proof`, `mn`, `mp` 태그는 필수다.

유일한 예외는 [정확한 ID 기반 레거시 홉 목록](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)으로, 프로젝트가 공개한 감사를 통과한 2658개의 버전 1 홉 ID를 담고 있으며 실패한 홉 8개는 제외되었다. 날짜 기준의 유예 기간은 없다. 해당 감사의 집계는 릴레이 하나만 읽고 피드 릴레이를 놓쳤으므로, 이 목록이 과거 이력 전체를 빠짐없이 포괄한다고 입증하지는 못한다.

[규범적 서명 체인 벡터](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)는 합성 이동 체인 158개(이식분 140개, 신규 18개)의 판정 결과, 위치, 실패 지점을 고정한다. 별도의 [비규범적 골든 홉 증명 벡터](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)는 증명자 홉 7개와 검증자 사례 26건을 다루어, 다른 언어로 이식한 구현체가 정확한 인코딩을 비교할 수 있게 한다. 서로 다를 때는 명세 본문이 우선한다.

이 병합들은 명세를 변경한다. 어느 클라이언트가 새 증명을 검증하거나 문을 렌더링하는지는 보여 주지 않으며, 하드웨어 성능에 대한 주장도 담고 있지 않다.

---

**주요 출처:**
- [영역 마커 초안](https://github.com/arkin0x/cyberspace/pull/159)
- [서명된 월드 데이터의 진입 규칙](https://github.com/arkin0x/cyberspace/pull/104)
- [필수 및 선택 월드 규칙](https://github.com/arkin0x/cyberspace/pull/105)
- [키 서비스와 암호화된 오브젝트 미리보기](https://github.com/arkin0x/cyberspace/pull/70)
- [Cyberspace 명세 저장소](https://github.com/arkin0x/cyberspace)
- [상위 페이로드의 운반 SNO 오브젝트](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [문과 상자 외형](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [표본 잉여 홉 증명](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [감사된 레거시 홉 ID 목록](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [규범적 서명 체인 벡터](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [이식 가능한 홉 증명 골든 벡터](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**언급된 뉴스레터:**

- [뉴스레터 55호](/ko/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [뉴스레터 54호](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [뉴스레터 53호: Cyberspace, 이동 및 빌더 이름 색인](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [뉴스레터 49호](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [뉴스레터 46호](/en/newsletters/2026-10-28-newsletter/)
