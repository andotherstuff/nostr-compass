---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn은 코디네이터 보조 [MLS](/ko/topics/mls/) 메시징 프로토콜로, [ContextVM](/ko/topics/contextvm/)과 Nostr 위에서 동작하며 [Cordn 저장소](https://github.com/Cordn-msg/cordn)에서 개발되고 있다. 이름은 비슷하지만 Concord와는 별개의 프로젝트다. 사용자는 다른 사람이 자신을 초대할 수 있도록 하나 이상의 코디네이터에 최후 수단 KeyPackage를 게시할 수 있다.

## 기기 간 코디네이터 선언

사용자의 기기들은 최후 수단 KeyPackage와 이 패키지가 현재 게시된 코디네이터 집합을 담은 암호화된 메타 문서를 공유한다. [PR #12](https://github.com/Cordn-msg/cordn/pull/12)는 시월 30일에 병합되었으며, 이 집합을 누적 합집합에서 현재 게시 선언으로 바꾼다. 피어의 집합을 채택하면 철회까지 반영해 로컬 선언을 대체하므로, 연결된 기기들이 제거된 코디네이터 관계를 되살리지 않게 된다.

`coordinators` 필드가 없으면 레거시이거나 알 수 없는 항목임을 나타내며, 이를 철회로 해석해서는 안 된다. 명시적인 빈 배열은 패키지가 어느 곳에도 게시되지 않았음을 뜻한다. 전체 게시를 취소할 때 기기는 동일한 KeyPackage 항목을 유지하되 선언 집합을 비워 둔다. 더 새로운 항목에 선언이 담겨 있으면 이는 명시적 교체로 기존 항목을 대체하지만, 게시하지 않고 새로 생성만 한 항목은 현재 초대 접점을 밀어내지 않는다.

아직 게시되지 않은 로컬 철회나 교체가 있는 기기는 자체 게시가 완료될 때까지 피어의 더 오래된 선언 집합 채택을 보류한다. 각 철회는 변경 가능한 로컬 표식이 아니라 이전의 명시적 선언 집합에서 새 집합을 뺀 차집합이다.

연결할 수 없는 코디네이터에는 고립된 원격 사본이 여전히 남아 있을 수 있다. 철회가 그 사본의 삭제를 증명하지는 않으며, 자동 해결 과정에서 이를 다시 채택해서는 안 된다. 나중에 명시적으로 다시 추가하면 이를 조정할 수 있다. 클라이언트는 채택한 철회와 함께 자동 커버리지를 종료할 수 있으며, 이는 로컬 정책이다.

이 변경 사항은 병합된 프로토콜 명세 문구이며, 클라이언트 릴리스에 해당하지 않는다.

---

**주요 출처:**
- [실시간 그룹 신호 초안](https://github.com/Cordn-msg/cordn/pull/19)
- [Cordn 저장소](https://github.com/Cordn-msg/cordn)
- [Cordn PR #12](https://github.com/Cordn-msg/cordn/pull/12) - 기기 간에 수렴하는 코디네이터 선언 집합

**언급된 곳:**

- [뉴스레터 #55](/ko/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [뉴스레터 #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [뉴스레터 #52: Cordn 코디네이터와 애드혹 CVM](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [뉴스레터 #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [뉴스레터 #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**함께 보기:**
- [MLS (Message Layer Security)](/ko/topics/mls/)
- [ContextVM](/ko/topics/contextvm/)
