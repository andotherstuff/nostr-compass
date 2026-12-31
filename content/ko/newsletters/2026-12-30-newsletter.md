---
title: "Nostr Compass #55"
date: 2026-12-30
publishDate: 2026-12-30
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-30-newsletter.md
translationDate: 2026-12-30
---

**이번 주:** [NAAN](#dergigi-naan)은 페이지를 캡처하는 첫 Linux 패키지를 공개했으며, 서명된 캡처 영수증을 Nostr에 게시하고 [Blossom](/ko/topics/blossom/)에 사본을 저장하는 선택 기능을 지원합니다. [Accanto](#detlev-funke-accanto)는 사용자가 선택한 Nostr 릴레이를 통한 비공개 채팅과 Android의 Bluetooth 탐색 기능을 제공합니다. [Polaroids](#polaroids)는 Nostr 게시물로 사진을 공유하고 Blossom으로 업로드하는 웹 스크랩북입니다.

## 주요 소식

### NAAN {#dergigi-naan}

NAAN은 x86-64 Linux 패키지를 십이월 27일([v0.20.0-rc.1](https://github.com/dergigi/naan/releases/tag/v0.20.0-rc.1))에 처음 선보인 뒤, 아카이빙 데몬과 CLI, 로컬 대시보드를 갖춘 안정 버전 [v0.26.0](https://github.com/dergigi/naan/releases/tag/v0.26.0)에 이르렀습니다. 로컬 전용으로 시작하는 노드는 페이지를 저장하거나, 직접 선택해 [Blossom](/ko/topics/blossom/) 사본과 Nostr 영수증을 게시할 수 있습니다(별도의 데몬 서명 키 사용, 가용성 보장 없음). 운영자는 [노드 맞춤 설정](https://github.com/dergigi/naan/blob/v0.26.0/README.md#customize-your-node)을 통해 공개 아카이빙 범위를 검토하면서 릴레이와 Blossom 서버를 선택합니다. 요청 정책은 소유자(단독이나 Nostr 팔로우 포함) 또는 모든 사용자를 허용합니다. 대시보드의 NIP-05 조회 기능은 소유자 공개 키를 미리 보여 주고 고정해 도메인 변경으로 정책이 몰래 바뀌는 일을 막습니다.

### Accanto {#detlev-funke-accanto}

[Accanto v0.2.0.204](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.204)는 직접 WebRTC 영상 통화의 송신 제어(해상도 및 압축)와 Android의 앱 간 화면 속 화면 기능을 추가했으며, 창을 닫아도 오디오는 계속 유지됩니다. 앞서 Android 백그라운드 수신 기능은 연결이 끊긴 뒤 온라인 대체 릴레이가 있더라도 [다른 릴레이를 확인](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.190)하기 시작했고, 꺼져 있던 경우에는 [한 번 자동 활성화](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.198)되지만 이후의 비활성화 선택은 존중합니다. [v0.2.0.182](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.182)는 웹과 Android의 비공개 채팅을 사용자가 선택한 Nostr 릴레이로 라우팅하고, Android에 [Bluetooth 근거리 탐색](https://github.com/detlev-funke/accanto/blob/v0.2.0.182/README.md#get-to-know-people-near-you) 기능을 추가했습니다. [v0.1.0.113](https://github.com/detlev-funke/accanto/releases/tag/v0.1.0.113)에는 같은 계정 키를 사용하는 기기 간에 암호화된 연락처와 그룹을 선택적으로 동기화하는 Android APK가 등록되어 있습니다. 개인 데이터도 함께 동기화됩니다. 오랫동안 오프라인 상태였던 뒤에는 실행 중인 다른 기기가 놓친 데이터를 보충해 주지만, 요청한 두 주간의 보관 기간은 릴레이에 따라 달라집니다.

### Polaroids {#polaroids}

웹 스크랩북 [Polaroids](https://njump.me/1aa439727d4c39d2a3dfebec03ed19f3c592f247960b11bc11b6e16190f97c5e)는 kind 20 사진 게시물을 발행하고 [Blossom](/ko/topics/blossom/) 업로드와 앨범 기능을 지원합니다. 선택적 공유 기능은 서로 팔로우한 사용자를 대상으로 하며, 호환되는 서명기가 필요합니다.

## 태그 릴리스

### Bookshelf {#decent-newsroom-bookshelf-app}

Bookshelf의 태그된 [v0.3.0](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.3.0) Android 프리릴리스 소스는 [EPUB 가져오기](https://github.com/decent-newsroom/bookshelf-app/commit/84d7e0ef9f103dfc2d329d889ed3208239629f02)와 [리더 제어](https://github.com/decent-newsroom/bookshelf-app/commit/cd8acf52662bda977ea3f2d10873c22fe58ca247) 기능을 다루며, 소스 아카이브 두 개만 올라와 있습니다. 확인된 Android 배포 파일과 [서명된 공지](https://njump.me/nevent1qqswuqwfgftcmjjlm0fx3du9dc83cefal2njfd8qnjp3eufg6tgfl4gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkwknhs)는 [v0.2.9](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.9)를 가리킵니다. 이 버전은 릴레이 기반 도서의 오프라인 열기와 새로고침을 개선하고, My Books 밖에서 연 도서를 설정 가능한 저장 공간 한도 내에서 캐시하며, 도서별 스냅샷 상한을 없앱니다. 앞서 [v0.2.7](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.7)에는 버전이 표기된 APK와 AAB가 등재되었으며, 서명된 [kind-1985 개인 라벨](https://github.com/decent-newsroom/bookshelf-app/commit/22d03ac87d2484f4937e58ac9c4391063f5f9cfa)이 기본 비활성 상태로 추가되어 게시자 메타데이터와 별개로 동일 키 클라이언트 간에 동기화됩니다. 또한 릴레이 기반 디렉터리를 통한 [커뮤니티 책장 탐색](https://github.com/decent-newsroom/bookshelf-app/commit/4b19c175a294e74457bdaa9aa3428f4a868b367b)과 함께 도서 및 챕터 릴레이 힌트를 따를지 선택하는 기능도 포함되었습니다. 이어진 v0.2.8과 v0.2.9 변경 사항은 처음 질의한 릴레이에서 누락된 레코드의 필터링과 조회를 다듬습니다. 별도로 병합된 웹/서버 소스인 [커밋 c7c84c7](https://github.com/decent-newsroom/newsroom/commit/c7c84c7600ddb05f5f009f6ef82fcd0392b2be03)과 [커밋 cae3961](https://github.com/decent-newsroom/newsroom/commit/cae3961b13169e4dbb07ad115dfd45069359f412)은 지원되는 kind를 로컬 Bookshelf 상태에 유지하고 브라우저가 누락된 리더 레코드를 다시 가져올 수 있게 합니다.

### Kinko-Desktop {#gitraijin-kinko-desktop}

Kinko Desktop [v0.1.0](https://github.com/gitraijin/Kinko-Desktop/releases/tag/v0.1.0)은 Linux와 macOS에서 Kinko Nostr 서명기와 함께 사용하는 베타 명령줄 보조 도구입니다. 원격 서명을 위한 앱별 규칙과 [NIP-46](/ko/topics/nip-46/) 승인을 지원합니다. 이번 릴리스에는 Android 백업 복원 기능도 포함됩니다.

### Alexandria {#humansinstitute-alexandria-android}

Alexandria는 자체 서명 및 공증을 거친 [Mac v0.2.0-build.18](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.18) 앱을 출시했습니다. [Build 19는 일회성 비공개 도서와 책장 스냅샷을 추가하며](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.19), 선택한 팔로우를 대상으로 합니다. 스냅샷에는 라이브러리도 포함됩니다. 공개된 [v0.2.0-build.20 유니버설 DMG](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.20)는 게시자가 독자별로 비공개 공유 내역을 검토할 수 있게 하고 실패한 배치 이후에도 팔로우한 프로필 조회를 이어 가지만, 서명은 독립적으로 검증되지 않았습니다. [서명된](https://njump.me/nevent1qqsq76lluvglyc6tfx0csmxu26prq3ejl0ce4yehp92ggv8kp36lr6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8ppyrr) Android [v0.7.2 릴리스](https://github.com/humansinstitute/alexandria-android/releases/tag/v0.7.2)는 Nostr 팔로우에게 비공개 일회성 EPUB을 전송하며, 알려진 프로필 이름이나 공개 키를 검색해 수신자를 확인합니다.

### Kyrn {#libro-society-kyrn-android}

[Kyrn v1.2.0](https://github.com/LiBro-Society/kyrn-android/releases/tag/v1.2.0)은 출처 증명이 포함된 아키텍처별 Android APK, 로컬에서 순위를 매기는 Nostr 피드, 업데이트된 메시징 전송 계층, 옵트인 Tor 라우팅을 제공합니다. 비공개 확장 기능의 상호운용성과 익명성 주장은 검증되지 않은 상태입니다.

### nokandro {#betonetojp-nokandro}

[v0.35.0](https://github.com/betonetojp/nokandro/releases/tag/v0.35.0)과 [v0.35.1](https://github.com/betonetojp/nokandro/releases/tag/v0.35.1)에서 내장 탭 브라우저에 사이트별 [NIP-07](/ko/topics/nip-07/) 서명 권한이 추가되었습니다. [NIP-46](/ko/topics/nip-46/) 로그아웃 시 저장된 페어링이 제거되며, 서명기는 들어오는 요청을 검증하고 기존에 승인된 권한을 유지합니다.

### Nostr Vault {#btcforplebs-nostr-vault}

Nostr Vault [v3.5.3-linux](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-linux)와 Android [v3.5.3-b169](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-b169)는 비공개 북마크와 [신뢰 웹](/ko/topics/web-of-trust/) 실시간 활동을 추가합니다. Linux 버전은 느린 릴레이를 건너뛰고 내장 창 원격 서명기를 필요로 합니다(브라우저에 저장된 키는 수동으로 이전해야 합니다). `release/v3.5`에서 진행 중인 개발은 아직 `master`에 통합되지 않았으며, 선택적 추가 릴레이 확인, [연결 전 Never Connect](https://github.com/btcforplebs/nostr-vault/pull/4440), [범위 지정 릴레이 가드](https://github.com/btcforplebs/nostr-vault/pull/4493)를 추가합니다. 여기에 [별도의 웹 복원 보호 장치](https://github.com/btcforplebs/nostr-vault/pull/4498)가 병합되면서 Recently Deleted는 저장된 사본을 유지하되, 선택한 릴레이로 이전 전송 이력이 표시된 노트의 경우 웹 Un-delete가 서명되거나 게시되지 않도록 막습니다. 표시가 없는 일반 게시물은 그대로 복원됩니다(이 표시는 도입 이전의 과거 전송분에는 적용되지 않습니다). 같은 브랜치에서 웹/Apple/Android는 [임베드되지 않은 이벤트 코드를 링크로 연결하고](https://github.com/btcforplebs/nostr-vault/pull/4494) 음소거 단어가 포함된 하위 스레드를 접습니다(음소거한 작성자는 숨깁니다). 에뮬레이터로 확인된 Android Amber 수정 사항은 서명기 권한을 표시하고 [대기 중인 메시지를 재시도 가능하게 유지하여](https://github.com/btcforplebs/nostr-vault/pull/4497), 복호화 거부 이후에도 오래된 텍스트 암호화 메시지가 막히지 않게 합니다. Apple/Android의 Groups 피드는 한 번에 선택한 릴레이 하나만 읽고, 작성한 게시물도 그 릴레이로만 전송합니다([#4484](https://github.com/btcforplebs/nostr-vault/pull/4484), [#4485](https://github.com/btcforplebs/nostr-vault/pull/4485)). 내장 메시는 어드버타이징이 꺼져 있고 설정된 피어가 없을 때 [공개 릴레이 목록 공지를 중단합니다](https://github.com/btcforplebs/nostr-vault/pull/4469). 네이티브 FIPS는 80번 외의 포트에서도 .fips 사이트를 엽니다([#4462](https://github.com/btcforplebs/nostr-vault/pull/4462), [#4464](https://github.com/btcforplebs/nostr-vault/pull/4464), [#4465](https://github.com/btcforplebs/nostr-vault/pull/4465)). [목록 저장](https://github.com/btcforplebs/nostr-vault/pull/4513)은 Never Connect 모드가 아닐 때 인덱스 릴레이 게시를 시도하며(거부 응답만으로는 성공 여부를 판정할 수 없음), 마지막 로컬 저장보다 이전 사본으로 조회가 조기에 완료되는 것을 막습니다. 백포트를 통해 [Apple에서 열려 있는 게시물이 스레드 재구성 후에도 유지](https://github.com/btcforplebs/nostr-vault/pull/4514)됩니다.

### Groundhog / nostrc {#chebizarro-nostrc}

Groundhog [v0.15.0-alpha1](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.15.0-alpha1)은 옵트인 [NIP-17](/ko/topics/nip-17/) DM 에이전트 활동(메모리 내 실시간 추론과 [Marmot](/ko/topics/marmot/) 그룹 기록)을 추가하며, 단일 릴레이에서 거부되더라도 Grotto 서명을 계속 유지합니다. 업그레이드하면 0.14.x 저장소 호환성이 깨지므로 기존 저장소를 백업해야 합니다. 소스 코드에서 Signet은 일회성 페어링 비밀값을 사용할 때만 [옵트인 권한을 저장하며](https://github.com/chebizarro/nostrc/pull/74), 이후 연결은 제외합니다. `master`에서는 페어링된 NIP-46 클라이언트가 설정된 [리플레이 캐시 할당량](https://github.com/chebizarro/nostrc/pull/79)을 부여받으며, 페어링되지 않은 호출자의 할당량을 소진하지 않습니다.

### swarmstr {#chebizarro-swarmstr}

에이전트 플랫폼 Metiq은 원격 서명기를 거치는 경우를 포함해 Nostr를 통해 페어링된 기기로 메모리 그래프를 복제할 수 있으며, 서명되지 않은 Linux 전용 프리릴리스 [v0.1.0-alpha.13](https://github.com/chebizarro/swarmstr/releases/tag/v0.1.0-alpha.13)에서 데스크톱 페어링과 탐색 기능을 제공한다. 태그된 소스는 [NIP-46](/ko/topics/nip-46/) 서명기 상호운용성을 개선하고, 피어 투 피어 네트워크 전송 방식인 [FIPS](/ko/topics/fips/)용 인터페이스 바인딩 게이트웨이를 추가한다([소스 diff](https://github.com/chebizarro/swarmstr/compare/v0.1.0-alpha.11...v0.1.0-alpha.13)). 이 게이트웨이는 패키지에서 검증되지 않았다.

### ngit {#danconwaydev-ngit-cli}

[v3.3.1](https://github.com/DanConwayDev/ngit-cli/releases/tag/v3.3.1)의 작성자 확인과 메인테이너 권한 검사는 ngit이 적용된 Git 제안을 인식하는 방식을 보호하며, 인증된 릴레이를 통한 원격 서명기도 다시 작동한다.

### Nevermore {#derekross-nevermore}

[Nevermore v1.0.23](https://github.com/derekross/nevermore/releases/tag/v1.0.23)은 낯선 작성자를 위한 사용자 관점의 TrustR 랭킹과 선택적 [NIP-85](/ko/topics/nip-85/) 폴백을 추가한다. 취소 가능한 새로고침은 기존 커버리지를 유지한다. [v1.0.24](https://github.com/derekross/nevermore/releases/tag/v1.0.24)–[v1.0.25](https://github.com/derekross/nevermore/releases/tag/v1.0.25)는 소수 형태 점수와 0–100 점수를 구분하고 유효하지 않은 범위를 거부한다. 저장된 랭킹은 실행 시 연락처 목록이 반환되기 전에 로드된다. v1.0.25 이후 main 커밋은 아직 팔로우하지 않은 작성자를 위한 [개인 TrustR 탐색 칼럼](https://github.com/derekross/nevermore/commit/76b03b7c03169593533f90ad4d89ff6e2239de38)과, 사람이나 노트에 대해 TrustR로 서명되어 게시된 완전한 랭킹을 읽는 [데스크톱/Android 칼럼](https://github.com/derekross/nevermore/commit/385e66e99b20544d7185428bc7df284862ed44bc)을 추가한다. 게시된 각 랭킹은 해당 칼럼에만 적용되어 그 사람들의 게시물이나 해당 노트를 제공한다.

### Feather {#dergigi-feather-desktop}

Feather Desktop [v0.172.0](https://github.com/dergigi/feather-desktop/releases/tag/v0.172.0)과 Feather Android의 [서명된 릴리스](https://njump.me/nevent1qqsdwl790k54jhjm49m6vulcrs4nfqfrg8lga8z9cvg226hgtfz7ahgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkdl47y2) 모두 연결된 [Nostr Wallet Connect](/ko/topics/nip-47/) 지갑으로 노트 안의 고정 금액 Lightning 인보이스를 결제하기 전에 별도 확인을 요구한다. 두 버전 모두 다시 결제하지 않고도 결과를 알 수 없는 결제의 상태를 조회할 수 있으며, 스레드와 알림에서 스팸으로 의심되는 답글을 하나씩 열어볼 수 있다.

### Sidecar {#dmnyc-sidecar}

Sidecar [v1.22.0](https://github.com/dmnyc/sidecar/releases/tag/v1.22.0)과 [v1.22.2](https://github.com/dmnyc/sidecar/releases/tag/v1.22.2)는 계정 릴레이 전반에서 초안에 저장되는 [NIP-36](/ko/topics/nip-36/) 경고와 태그, 그리고 리다이렉트 없는 [NIP-05](/ko/topics/nip-05/) 검사를 제공한다. 이 확장 프로그램은 지갑과 복구 승인을 명시적으로 유지하고 사용자 개입 없는 삭제 서명을 제한한다. 미출시 `main` ([#939](https://github.com/dmnyc/sidecar/pull/939), [#940](https://github.com/dmnyc/sidecar/pull/940), [#941](https://github.com/dmnyc/sidecar/pull/941), [#942](https://github.com/dmnyc/sidecar/pull/942))에서는 암호화된 Zap Cooking 초안과 식별 가능한 잽 발신자에 대한 이모지 반응을 추가한다. 또한 별도로 붙여넣은 인용이 있는 답글을 제외하고, [붙여넣은 링크를 포함해 해석된 게시물을 답글과 인용 사이에서 전환](https://github.com/dmnyc/sidecar/commit/aeb38e1641b3b6660a7484a784d7b02c9acbbbda)한다.

### NosTube {#flox1an-nostube}

데스크톱 [v0.0.11](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.11)은 로컬 폴더와 Nostr 오디오를 연동한다. 로컬 릴레이 기반 [Negentropy](/ko/topics/negentropy/) 오디오 동기화는 재생 대기열과 재생 위치를 유지한다. [v0.0.12](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.12)는 미리듣기 전용 및 유료 장벽이 적용된 발췌본을 제외한다. 서명된 [nostube BETA](https://nostu.be) [0.0.7](https://njump.me/nevent1qqs9d0jpqm5tz9kc3rtsy35n070yvxymd56y6wqyal5l9atrd8l7xhcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkz7waez)은 라이브 엣지 스트림 재생과 채널 라이브 표시기를 담아 [Android 네이티브 패키지](https://github.com/flox1an/nostube-android/commit/e4bfc3735734c2a0f0218706df0c8b0d57770555)를 업데이트한다. 잽이 강조 표시되는 릴레이 채팅도 추가한다. [dev에 병합](https://github.com/flox1an/nostube/commit/b3139ba49868ca163c6f8bcdfba069d6c1a6977a)되고 git 태그 [v0.2.115](https://github.com/flox1an/nostube/tree/v0.2.115)가 붙은 웹 소스에는 [NIP-65](/ko/topics/nip-65/) 아웃박스 라우팅이 추가되었으나, 게시된 릴리스나 검증된 배포는 없다. 해당 소스에는 게시물 전달 추적기와 인라인 채팅 미디어도 포함된다.

### Cambium {#forgesworn-cambium}

Cambium은 Heartwood 하드웨어 서명기의 Android 컴패니언 앱이다. [v0.9.2](https://github.com/forgesworn/cambium/releases/tag/v0.9.2)는 페어링된 릴레이 전반에 요청을 동시에 전송하고, 승인 화면이 웹사이트의 현재 요청을 따르도록 업데이트한다.

### Kithmoot {#forgesworn-kithmoot}

데스크톱 Kithmoot [v0.1.294](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.294)는 링크나 스냅샷 없이 다른 npub 셋을 위한 방을 추가하며, [v0.1.295](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.295)는 Soapbox [Blossom](/ko/topics/blossom/) 업로드를 기본값으로 사용한다. 소유자가 직접 운영하는 Wildbloom 온보딩이 [v0.1.298](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.298)에 추가된다. [v0.1.304](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.304)–[v0.1.307](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.307)은 이전 방에 기본 릴레이를 지정하고, 업데이트와 정리 과정에서 무응답 릴레이를 허용한다. 소유자 키로 노드 접근 권한을 갱신한다. Android [v0.6.268](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.268)은 노드 방 봉인 키를 유지해 백그라운드 갱신 전에도 새 방이 열리도록 하고, 다시 열거나 자격 증명을 갱신할 때 누락된 키를 복구한다. [v0.6.269](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.269)는 공개 채팅 릴레이 폭주에 속도 제한을 적용하고, 차단된 연락처의 새 프로필이나 첨부 파일 가져오기를 중단한다. 이미 캐시된 파일은 계속 사용할 수 있다. [v0.6.270](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.270)은 공개 Blossom 기본값을 Android에 도입하며, 방이 열린 상태에서 승인 전용 입장으로 전환하는 중 확인되지 않은 방 키 재설정을 재시도할 때 동일한 서명 이벤트를 재사용한다. 기기별 승인을 포함한 자체 호스팅 Wildbloom 업로드 설정이 [v0.6.273](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.273)에서 Android에 제공되며, [v0.6.276](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.276)은 방을 나가거나 제거할 때 휴대전화에서 업로드한 항목의 저장소 삭제를 요청하는 옵트인 설정을 추가한다. 삭제 재시도는 다시 열어도 이어지며, 대기 중인 메시지는 방을 나갈 때도 첨부 파일을 유지한다. 그룹 모드 저장소는 단위 테스트만 거쳤다. [v0.6.280](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.280)은 새로 추가된 방 릴레이를 알리며, 방이 이미 사용 중인 릴레이에서 확인 응답을 받은 뒤에야 이 알림을 확정한다. 방별 릴레이 상태와 어느 기존 릴레이가 확인하지 않았는지도 표시한다. [서명된 Android](https://njump.me/nevent1qqs240vjejahtyedse5t8aee5z7tzc79lsp6kx9t3yvccatt3ayc3rqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwxjgzv) [v0.6.282](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.282)는 기록이 남아 있는 종료된 근거리 및 인터넷 방에 대해 키퍼가 온라인일 때 초대 폐기를 재시도한다. 이전에 제거된 방은 복구할 수 없다. [v0.6.284](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.284)는 키퍼가 링크와 함께 근거리 코드를 공유할 수 있게 하며, Bluetooth로 제한된 참여와 삼 분간의 호스트 승인을 지원한다. 해당 릴리스는 휴대전화 간에 테스트되지 않았다. [PR #661](https://github.com/forgesworn/kithmoot-android/pull/661)은 십이월 30일 미출시 Android `main` 브랜치에 병합되었으며, 키 변경, 구성원 제거 또는 방 종료 도중 Bluetooth가 재시작될 때 근거리 방 호스팅을 복구한다. 메인테이너는 서명된 빌드로 실제 휴대전화 두 대에서 해당 흐름을 테스트했다고 보고했다. 구성원이 종료를 전달받으려면 키퍼가 나가기 전에 연결해야 하며, 프로덕션 v0.6.285 태그는 관측되지 않았다.

### Amber {#greenart7c3-amber}

Amber Android 서명기는 [v7.3.0](https://github.com/greenart7c3/Amber/releases/tag/v7.3.0)에서 온보딩 기본값을 수동 승인으로 설정하고 APK 인증서로 [NIP-55](/ko/topics/nip-55/) 호출자를 식별합니다. 포괄적 신뢰보다 kind별 규칙을 우선 적용하며, 사용자가 전체 신뢰를 철회할 수 있도록 지원합니다. 대기 중인 bunker 요청은 십 분 후 만료되며 [NIP-40](/ko/topics/nip-40/) 만료 태그도 따릅니다. 데스크톱 버전에는 샌드박스 처리된 Linux Flatpak 패키지가 추가됩니다.

### Hushroom {#hivetalk-hushroom}

Hushroom [v0.1.5](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.5)~[v0.1.6](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.6)은 로그아웃 없이 각 신원을 암호화된 저장소에 격리하고, 설정 가능한 [NIP-50](/ko/topics/nip-50/) 검색과 직접 참여 검사를 추가합니다. [v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.7) 릴리스는 백그라운드 동기화와 릴레이 정보를 담은 Amber QR URI를 지원하는 서명된 arm64 [Android 알파](https://github.com/HiveTalk/hushroom/pull/62)를 배포합니다(실제 기기에서의 음성 통화는 검증되지 않음). 한편 [ios-v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/ios-v0.1.7)은 iOS 16+ iPhone 프리뷰 IPA를 미서명 [빌드 2](https://github.com/HiveTalk/hushroom/commit/8043074fb48b91f5740f29a3861bd2168f25e449)로 업데이트합니다. 이 빌드는 AltStore Classic 또는 SideStore용 [프로젝트 피드](https://github.com/HiveTalk/hushroom/blob/8043074fb48b91f5740f29a3861bd2168f25e449/ios/source.json)에 등재되어 있으며 통화 오디오 수정 사항을 포함합니다(메인테이너가 USB 설치로 확인). 데스크톱 [v0.1.8-rc.1](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.8-rc.1)은 첨부 파일이 포함된 그룹 전달 기능을 추가하지만, 종단 간 테스트는 거치지 않았습니다.

### Ambulando {#humansinstitute-ambulando-android}

Ambulando [v0.9.215](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.215)는 설치된 nsite가 [NIP-44](/ko/topics/nip-44/) 기반으로 피어와 암호화하거나 복호화할 때마다 승인을 요구하며, 자신과의 암호화 권한은 별도로 유지합니다.

### Iris Market {#irislib-iris-market}

Iris Market [v0.1.5-alpha.2](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.2)는 에스크로와 배송원 역할을 갖춘 단계별 알파 주문 워크플로를 추가합니다. 이 워크플로는 동기화된 상태와 암호화된 첨부 파일을 포함합니다. [v0.1.5-alpha.3](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.3)은 읽을 수 없는 매물이 있어도 정상 시작되도록 복구하고, 응답 없는 릴레이를 기다리지 않고 매물을 렌더링합니다.

### Nosnya {#kojira-nosnya}

[0.9.0까지의 Android 릴리스](https://github.com/kojira/nosnya/releases/tag/android-v0.9.0)는 푸시 알림 없이 스레드, 고정 기능, 검증된 zap 영수증, [NIP-42](/ko/topics/nip-42/) 인증을 지원합니다. arm64 Android 10+용 [메인테이너 운영 F-Droid 저장소](https://kojira.github.io/nosnya-fdroid/)는 지문과 함께 저장소 추가 링크와 QR 코드를 제공하며, 사진 그리드 패치 0.10.0을 최신 버전으로 표시합니다. UnifiedPush와 관련해 병합된 [서버 PR #180](https://github.com/kojira/nosnya/pull/180)은 변경되지 않은 등록을 다시 서명하지 않고 Web Push를 추가합니다(프로덕션 제공 여부는 미검증). 한편 열려 있는 [Android PR #181](https://github.com/kojira/nosnya/pull/181)은 Google 푸시 없이 동작하는 수신기를 제안합니다. 작성자가 보고한 테스트 범위는 Android 13 에뮬레이터의 ntfy에 한정됩니다. 메인테이너가 밝힌 iOS TestFlight 0.57.6(250)의 소스 코드에서는 512 MiB의 80%를 초과할 때 60%까지 [LRU 캐시 게시물을 정리](https://github.com/kojira/nosnya/pull/176)하며 활성 계정 필드는 유지합니다. 공개 TestFlight 제공 여부는 검증되지 않았습니다.

### lawalletio/lawallet-nwc {#lawalletio-lawallet-nwc}

[v2.13.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.0) 릴리스는 기본적으로 사설 주소 NWC 릴레이를 거부하고, 설정된 로그인 오리진의 보안을 강화하며, 기존 페어링 카드 토큰을 교체하고 누락된 지갑 릴레이 이벤트를 복구합니다. [v2.13.1](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.1) 패치는 최초 실행 설정을 수정하고 잔액이 있거나 읽을 수 없는 지갑의 계정 삭제 시 확인 절차를 거치도록 합니다.

### Noscat {#letdown2491-noscat}

Noscat [v0.12.0](https://github.com/Letdown2491/noscat/releases/tag/v0.12.0)은 업데이트된 피어가 공개 릴레이를 거치지 않는 암호화된 피어 투 피어 전송으로 Wayland 데스크톱과 Android 기기를 보거나 제어할 수 있게 하며, 별도의 선택적 동의 권한을 요구합니다. 업그레이드된 피어는 서비스 이름 역시 승인된 기기로만 제한합니다([데스크톱](https://github.com/Letdown2491/noscat-desktop/releases/tag/v0.12.0), [Android](https://github.com/Letdown2491/noscat-android/releases/tag/v0.12.0)).

### Satori Android {#letdown2491-satori-android}

Satori Android [v1.11.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.0)은 앱이 닫혀 있는 동안 도착한 공개 Scruple eCash 팁을 다시 열릴 때 수령합니다. [v1.11.1](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.1)은 원 발신자 귀속을 수정하고 응답 없는 민트가 다른 민트를 막지 않도록 합니다. [v1.10.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.10.0)은 지원되는 이미지와 MP4/MOV 업로드에서 위치 및 식별 메타데이터를 제거합니다. 이 릴리스는 비공개 메시지에 대해 릴레이 수신 확인을 요구하며, 받은편지함 릴레이별로 독립적으로 동기화를 따라잡습니다.

### Satori Desktop {#letdown2491-satori-desktop}

Satori Desktop [v0.22.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.22.0) 릴리스는 Lightning과 함께 실험적인 Scruple eCash 팁 기능을 추가하며, 앱이 다시 열릴 때 수령 처리할 수 있도록 팁을 대기열에 보관합니다.

### lava89 {#lkjsxc-lava89}

[v0.4.283](https://github.com/lkjsxc/lava89/releases/tag/v0.4.283)까지의 릴리스는 집계가 포함된 [NIP-88](/ko/topics/nip-88/) 투표와 유형별 릴레이/로컬 검색을 제공하며, 포인터 릴레이 인용 폴백과 게시물 로드 전 zap 대상 확인 기능도 추가합니다. [v0.4.287](https://github.com/lkjsxc/lava89/releases/tag/v0.4.287)에서는 작성기가 그룹화된 오류와 함께 [실패한 Blossom 첨부 파일을 유지](https://github.com/lkjsxc/lava89/commit/1c684a517bd4a449187c1858e4f54388e5763c27)하며, 재시도할 수 있게 하거나 전환이 도움이 되는 경우 사용 가능한 대체 서버를 제안합니다. Android 버전은 기존 앱과 나란히 설치되며 비밀번호로 보호된 내보내기/가져오기를 지원합니다. 데스크톱 버전은 첫 실행 시 이전 데이터를 복사하며, 브라우저 저장소는 그대로 유지됩니다.

### lava89lib {#lkjsxc-lava89lib}

읽기 전용 페이지는 [`lava89lib/read`](https://github.com/lkjsxc/lava89lib/pull/7)([v0.6.0](https://github.com/lkjsxc/lava89lib/releases/tag/v0.6.0))만으로 게시나 릴레이 로그인 없이 모든 이벤트를 검증할 수 있습니다. 릴리스 노트에 따르면 gzip 압축된 시작 파일 크기는 약 314 kB이며, 전체 진입점은 463 kB입니다.

### ehagaki {#lokuyow-ehagaki}

ehagaki [v1.38.0](https://github.com/Lokuyow/ehagaki/releases/tag/v1.38.0)은 재연결 시 릴레이에 보관된 로그인 및 서명 응답을 복구합니다. 이후 npm의 [keytten](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten)과 [keytten-core](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten-core) 0.6.0은 서명자 릴레이 옵션 이름을 바꾸고 서명 기능을 노출합니다. 양쪽 모두 구조화된 오류를 추가합니다. 병합된 소스에서는 내장 AnyZap이 화면에 표시되는 Nosskey 승인을 거쳐 kind-9734 잽 요청에 [조건에 맞는 로그인을 재사용](https://github.com/Lokuyow/ehagaki/pull/868)할 수 있게 하며, 릴레이와 시간 제한 안에서 배치 상한을 넘어 [반응 수를 페이지 단위로 집계](https://github.com/Lokuyow/ehagaki/pull/865)합니다(게시 기록은 그대로 유지됩니다).

### NostrShot {#mariusschober-nostrshot}

NostrShot [v2.0.0](https://github.com/mariusschober/NostrShot/releases/tag/v2.0.0)은 설정된 모든 릴레이에 게시하며 릴레이별 수신 확인을 제공합니다. 또한 게시 전 선택적 기기 인증을 추가하고, 키를 백업하기 전 확인 절차를 요구합니다.

### Marmot Agents {#marmot-protocol-marmot-agents}

[v0.2.0 릴리스](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.2.0)는 MDK 0.25를 채택하고 소유자가 그룹 라우팅과 가시성을 필터링할 수 있게 하며, Codex 파일과 인용된 첨부 파일을 지원합니다. [OpenClaw v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/openclaw-v0.2.0) 옵션과 리마인더도 추가하며, [Hermes v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/hermes-v0.2.0)과 OpenClaw의 채팅 간 조회는 소유자 DM으로 제한합니다. `master`에 병합된 변경 사항은 [저장된 상태를 암호화](https://github.com/marmot-protocol/marmot-agents/pull/664)하고 [반응을 포함](https://github.com/marmot-protocol/marmot-agents/pull/580)합니다. [열려 있는 Pi 첨부 파일 제안](https://github.com/marmot-protocol/marmot-agents/pull/679)은 Pi 에이전트가 지원 이미지를 인라인으로 수신하고 별도로 스테이징된 채팅 첨부 파일을 열 수 있게 하고, 각 컨테이너에는 해당 채팅의 파일만 읽기 전용으로 마운트하는 방안을 담고 있습니다.

### Marmot Protocol (mdk) {#marmot-protocol-mdk}

안정판 [MDK v0.25.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.25.0)은 릴레이별 복구와 도달성 진단을 제공하며, [바인딩·바이너리 및 데이터베이스 마이그레이션 업그레이드](https://github.com/marmot-protocol/mdk/blob/v0.25.0/docs/integration/0.25.0.md)를 함께 맞춰 적용해야 합니다. 스테이징 버전 [v0.26.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.2)는 [v0.26.0-rc.1](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.1)([NIP-77](/ko/topics/nip-77/) 연결 끊김 중단이 포함된 범위 제한 이력과 미열람 초대의 네트워크 요청 전 미디어 차단 기능)을 확장해, 요청 전 연결 끊김에 따른 도달 불가 처리와 통합 KeyPackage 삭제를 더하고 일시 중지된 커밋은 지연 처리합니다([PR #5141](https://github.com/marmot-protocol/mdk/pull/5141) 및 [PR #5238](https://github.com/marmot-protocol/mdk/pull/5238)·[PR #5239](https://github.com/marmot-protocol/mdk/pull/5239)). 여기에 [지연 도착 복구](https://github.com/marmot-protocol/mdk/pull/5251)(가져온 이력은 건너뜀)와 [연결 기기 복구 기반 작업](https://github.com/marmot-protocol/mdk/pull/5282)도 추가합니다. [제한이 적용된 설정 재개](https://github.com/marmot-protocol/mdk/pull/5243)는 현재 계정의 릴레이 제한을 조회, 승인된 복구, 자동 수신함 재시도, 대상 미리보기에 적용하며, 이후 캐시된 부트스트랩 경로에서 암묵적 인덱서를 제외합니다. 미출시 상태인 `master`의 `rc.2` 이후 변경분(클라이언트 및 White Noise UI와 `rc.2` 전달 여부는 미검증)에는 신뢰 기기 기반 [그룹 복구](https://github.com/marmot-protocol/mdk/pull/5294)와 기본 HTTPS [아바타 정책](https://github.com/marmot-protocol/mdk/pull/5289)이 추가됩니다. 이 정책은 수락된 채팅과 팔로우한 프로필 또는 캐시된 탭 승인 대상을 포함하며, 암호화 첨부 파일 및 HTTPS 안전장치를 그대로 유지한 채 팔로우하지 않은 대기·종료 대상은 제한합니다. `master`에서는 [PR #5298](https://github.com/marmot-protocol/mdk/pull/5298)과 [PR #5300](https://github.com/marmot-protocol/mdk/pull/5300)이 일반 에포크 격차 복구가 소진된 뒤 정상 연결 기기로부터 동의·속도 제한 아래 범위를 제한해 실행하는 자동 복구를 추가합니다. Swift/Kotlin UniFFI와 C ABI는 수동 요청과 복구 상태를 노출합니다. CLI 명령도 이를 지원하며, 실행 중인 `wnd` 데몬이 필요합니다. 연결 기기 그룹으로 한정된 초안 단계의 열린 [kind-479 복구 제안](https://github.com/marmot-protocol/marmot/pull/574)은 정상 상태의 동료 기기가 정체된 사본의 복구를 승인할 수 있게 하고, 확립된 준수 기준을 두지 않은 채 시점과 UI는 구현체에 맡기는 내용을 담고 있습니다.

### earthly {#moogmodular-earthly}

Earthly [v0.2.3](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.3)은 [NIP-32](/ko/topics/nip-32/) 분류 체계 필터와 지도 프레젠테이션용 프로젝트 자체 정의 Time Map 이벤트 kind를 추가합니다. [v0.2.4](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.4)는 네이티브 Story와 Time Map 프레이밍을 개선하고 오버레이 적용 범위를 각 단계로 한정합니다.

### worms {#negr087-worms}

Wormstr [v1.0.28](https://github.com/Negr087/worms/releases/tag/v1.0.28)은 기기 간 캠페인 진행 상황을 동기화하기 위한 선택적 kind-30078 데이터를 추가하고, 게시된 결과에 모든 플레이어를 멘션합니다.

### iolite {#nogringo-iolite}

[v0.2.0](https://github.com/nogringo/iolite/releases/tag/v0.2.0)까지의 Android·데스크톱 빌드는 [NIP-17](/ko/topics/nip-17/) 이력과 초안·읽음 상태 키를 분리하고, 인보이스·이캐시 카드와 로컬 서명자 핸드오프, 일회성 벙커 프롬프트를 제공합니다. [v0.3.0](https://github.com/nogringo/iolite/releases/tag/v0.3.0)은 [동기화 및 암호화 파일 수정 사항](https://github.com/nogringo/iolite/commit/fab149bc503195a1b2956889fddef97fc7b21876)을 포함하고, 도메인으로 확인된 주소와 함께 Agate보다 알려진 채팅 및 팔로우를 먼저 검색합니다. 새 기기는 사라지는 메시지와 수락되지 않은 요청을 제외하고 두 운영자로부터 독립적으로 암호화된 첨부 파일을 복원합니다(주간 데이터 손실 점검). 패키지 릴리스와 별개로 웹 빌드 49([십이월 30일 11:18 UTC](https://github.com/nogringo/iolite/actions/runs/52735365082/job/163225750989))는 [Flutter 렌더러와 대체 글꼴을 자체 호스팅](https://github.com/nogringo/iolite/commit/ab9ab357ddd701b9893587afc0ea17f929dcd237)해 키를 다루는 클라이언트의 Google CDN 의존도를 낮춥니다. 또한 [DM 내 공개 Nostr 참조를 카드로 렌더링](https://github.com/nogringo/iolite/commit/1e6678094ad04c9db9d2750d7dbc61de443ccb00)합니다(발신자 제공 릴레이에서의 자동 가져오기 없음, 알려진 이름 조회는 인덱서만 사용). 명시적 조작 시 지원 앱이나 njump를 통해 카드가 열립니다.

### NostrFace {#nostrface-nostrface}

NostrFace [v0.7.0](https://github.com/nostrface/nostrface/releases/tag/v0.7.0)은 Blossom으로 에셋을 제공하는 정적 Hugging Face Space 미러를 위한 [디렉터리](https://nostrface.co/spaces)와 [NIP-5A](/ko/topics/nip-5a/) 게시 경로를 추가하고, Smol Training Playbook의 [서명된 NIP-5A 레코드](https://njump.me/efb63894773078711ba6d258ff80930c78b3f63e42ceb62c7791652cc3c07038)도 함께 포함합니다.

### Nostur {#nostur-com-nostur-ios-public}

Nostur [1.37.0](https://github.com/nostur-com/nostur-ios-public/releases/tag/1.37.0)은 제한된 게시물을 로컬에만 유지하고 비공개 답글은 옵트인 방식으로 두는 기기 내 스냅샷과, 선택적 신뢰망 필터링을 갖춘 다중 태그 칼럼을 추가합니다. 다시 표시된 게시물은 이미 읽은 곳을 포함해 여러 기기와 계정에서 읽지 않은 상태로 집계됩니다. 아직 출시되지 않은 `main`에서는 조회한 릴레이가 목록이 없음을 확인해 주지 않는 한 여러 게시 작업에 앞서 팔로우 목록을 기다립니다([#99](https://github.com/nostur-com/nostur-ios-public/pull/99), [#97](https://github.com/nostur-com/nostur-ios-public/pull/97)). 앞선 릴레이 힌트 해석에 실패하면 [2a421fd](https://github.com/nostur-com/nostur-ios-public/commit/2a421fdad01d468d34f1d229c9e336034ecf638f)에서는 저장된 연결 통계를 활용해 로컬 또는 인증 릴레이와 함께 오류가 발생하는 쓰기 릴레이도 제외합니다. 정상 작동이 관찰된 릴레이를 우선하며, 힌트를 생략할 수도 있습니다.

### PhantomBot {#phantomyard-phantombot}

PhantomBot [v1.1.563](https://github.com/phantomyard/phantombot/releases/tag/v1.1.563)–[v1.1.566](https://github.com/phantomyard/phantombot/releases/tag/v1.1.566)은 TypeScript 엔진을 Rust로 이전하고 데스크톱 PhantomChat의 로그인과 채팅을 가져오며, 동일한 키로 검증되지 않는 한 기존 상태를 유지합니다. 데스크톱 및 CLI 사전 출시 버전인 [v1.1.572](https://github.com/phantomyard/phantombot/releases/tag/v1.1.572)에서는 예약 작업과 루프가 @멘션으로 작업을 위임하고, 기존 작업 인계 한도 내에서 지정된 Nostr 기반 그룹의 팀원을 관리할 수 있습니다. PhantomBot [v1.1.574](https://github.com/phantomyard/phantombot/releases/tag/v1.1.574)는 플랫폼별 공개 바이너리를 배포하며, 진행 중인 백그라운드 에이전트 실행을 알리는 릴레이 기반 그룹 입력 중 상태 표시를 함께 제공합니다.

### Vector {#vectorprivacy-vector}

Vector는 [v0.6.0-19](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-19)에서 메시지 검색과 Forum Channels를 갖춘 재작성 버전의 공개 베타 프리뷰를 시작합니다. [v0.6.0-22](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-22)까지의 후속 베타 빌드는 포럼 투표와 게임 오버레이를 추가합니다. 응답이 느린 서명기를 대상으로 읽을 수 없는 메시지를 보존하는 재시도 기능도 포함합니다.

### cordn-kmp {#vitorpamplona-cordn-kmp}

[v1.9.0](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.9.0)의 Wasm 타깃 지원으로 Amethyst 웹 앱이 [Cordn](/ko/topics/cordn/) 그룹을 사용할 수 있게 됩니다. [v1.8.1](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.8.1) 릴리스는 봉인 전에 밀린 상태를 먼저 따라잡고, 순서가 보장되는 그룹별 발신함을 추가합니다. 해당 기능을 지원하는 코디네이터와 입력 표시 및 접속 상태도 협상합니다.

### Marmot KMP {#vitorpamplona-marmot-kmp}

[v3.9.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.0) 릴리스는 White Noise 스티커 참조를 읽으며, MDK 0.24의 투표 철회와 같은 초에 이루어진 투표 수정을 처리합니다. 시스템 행과 다이렉트 채팅 분류 기준도 정비하며, [v3.9.1](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.1)은 Quartz 2.41.0과 조합됩니다. 앞서 나온 [v3.8.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.8.0)은 발신함 업데이트를 노출하고, KeyPackages를 반복 발급하거나 받아야 할 이전 기록을 포기하지 않은 채 보류된 기기 그룹 작업을 재개합니다.

### Quartz {#vitorpamplona-quartz}

[v2.40.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.40.1)–[v2.43.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.0)은 개인 받은함, 비공개, [NIP-17](/ko/topics/nip-17/), 인증 [Blossom](/ko/topics/blossom/) 정책과 함께 Kotlin/Wasm [NIP-07](/ko/topics/nip-07/) 서명, 그리고 재전송 및 유휴 연결 종료 수정이 포함된 [NIP-70](/ko/topics/nip-70/) 릴레이 서버 보호 기능을 추가합니다. v2.42.0부터 원격 서명이 [응답 구독을 기다리기](https://github.com/vitorpamplona/quartz/pull/234) 시작했고, [v2.43.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.1)에서 Quartz는 리스너가 시작되기 전에 도착하는 [조기 저장 이벤트 종료 알림을 보존해](https://github.com/vitorpamplona/quartz/pull/242) 초기 폴백 지연을 방지합니다. 태그된 [v2.44.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.44.0)은 grantless.org, canvasstr.org 및 참조 클라이언트와의 상호운용을 위해 Quartz에 [Catallax kind 33400–33402](https://github.com/vitorpamplona/quartz/pull/245)를 구현합니다. 새 크라우드펀딩 목표 및 중재자 수수료와 함께 외부 필드를 유지하며, 원 후원자의 조건 제어 권한과 승인된 중재자·작업자 사본의 역할 상태도 지원합니다.

### Ditto {#soapbox-pub-ditto}

Ditto [v2.46.16](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.16)은 작동하는 서명기 없이도 Android가 콜드 스타트할 수 있게 하며, 하이라이트 댓글의 피드 및 멘션 태그를 게시합니다. [v2.46.17](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.17)은 [파일당 한 번만 확인을 요청하는](https://github.com/soapbox-pub/ditto/commit/c4cf21179f4ba1f4edb01141b343d9433270de4b) 방식을 여러 [Blossom](/ko/topics/blossom/) 서버에 걸쳐 적용하고 Primal 미디어를 개선하며, 초기 이모지 팩과 복사한 이벤트 ID의 릴레이 힌트를 추가합니다. 배포 여부가 확인되지 않은 [v2.46.17 이후 소스](https://gitlab.com/soapbox-pub/ditto/-/commit/b52ca3e9ce5417515158da3d72cf03424efb5256)는 빈 kind-30078 레코드와 프로필 주소 제거를 통해 삭제된 Monero 지갑을 정리하며, 릴레이가 암호화된 사본을 계속 보관할 수 있다고 경고합니다.

### BLOCK 21 Launcher {#block-21-launcher}

[BLOCK 21 Launcher](https://gitworkshop.dev/npub1game7p6056vxdqc8vvtcs69fn9mytxye8u4yv4w44629pltmht5qv5956k/relay.ngit.dev/block21-launcher) 1.3.3은 서명된 [NIP-82](/ko/topics/nip-82/) 레코드 및 별도의 게임 배포 레코드와 함께 초기 Linux 및 Windows 릴리스를 공개합니다([1](https://njump.me/nevent1qqs0hpxnuxldt0rhmlpwayvyx6mw8cslfl73ad5qadp7dkhurr7grqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgw9e7vy), [2](https://njump.me/nevent1qqsxjr73qhzrtgy9xs0ldzcky45eccff6mz3ff7cqandvu7wj66rgqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgh6jhkq)). 소스에서는 설치나 업데이트 전에 파트 해시를 검증합니다.

### Fire Wisp {#mptfire-firewisp-web}

Fire Wisp 웹 `main` 소스는 [Marmot 그룹 채팅](https://github.com/mptfire/firewisp-web/commit/aa7cc41a60d74fee59fc7bfe4c50cab8275b21ad)(다중 참여자 기록 보존, Cordn 진입점)과 [라이브 이벤트 레이드 및 잽 목표](https://github.com/mptfire/firewisp-web/commit/7a600d7f1471c961f02ca4eeadd66025d765a836)를 추가하며, 스트림 댓글 스레드 오류를 수정하고 릴레이 ACK 시간 초과 이후에도 NWC가 계속 대기하도록 합니다. Android용으로 배포된 [v1.3.18 APK](https://github.com/mptfire/wisp/releases/tag/v1.3.18)는 Forums를 통해 DM 및 채팅방을 NIP-7D kind-11 포럼 스레드와 NIP-22 kind-1111 답글에서 분리합니다. 선택 가능한 사전 탑재 릴레이나 사용자 지정 릴레이에서 릴레이 인증과 제한적 게시를 지원하며, 옵트인 NIP-85 제공자 어서션을 문서화합니다. [v1.3.19까지의 릴리스](https://github.com/mptfire/wisp/releases/tag/v1.3.19)는 선택적 Scruple eCash 팁과 오프라인 [Blossom](/ko/topics/blossom/) 캐싱을 지원하는 아케이드 번들을 추가합니다. 최신 피어 릴레이 팔로우 목록을 우선 적용하는 규칙으로 오래된 kind-3 쓰기도 방지합니다. [v1.3.20](https://github.com/mptfire/wisp/releases/tag/v1.3.20)은 Scruple 팁 오프라인 검증과 팁 알림 UI를 추가합니다. 아울러 피드 및 프로필의 kind-16 리포스트를 인식하고, 전용 DM 릴레이에서 피드를 배제하며, 읽기 전용 설정을 준수합니다.

### Lievik {#jooray-lievik}

Lievik [android-v1.2.0](https://github.com/jooray/lievik/releases/tag/android-v1.2.0)([서명된 릴리스](https://njump.me/nevent1qqsps3vdl5e49vx2j3zypu9av30fe9y8ht0q7z8u2ta6nhvckkt4ecsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkc5xenq))은 같은 원본 항목을 다룬 Nostr 노트와 RSS 항목을 하나의 카드로 통합해 평점과 상태를 공유합니다. 해당 항목의 채팅 공지도 같은 카드에 병합됩니다.

### Tansu {#oluengo-tansu}

[Tansu v0.5.0](https://github.com/oluengo/tansu/releases/tag/v0.5.0)은 읽기 전용 계정을 포함해 계정 활동 검사 기능과 서명된 이벤트의 JSONL 내보내기를 추가합니다. 또한 설정된 릴레이 중 어느 곳이 이벤트를 보관하는지 표시하며, Android 릴리스에서는 지원되는 로컬 및 Tailscale 구성을 포함한 사설 주소 릴레이를 허용합니다. [v0.5.5 릴리스](https://github.com/oluengo/tansu/releases/tag/v0.5.5)는 서명된 팔로우 목록의 로컬 내보내기와 전체 또는 누락분만 복원하는 기능을 추가합니다. [v0.5.7 릴리스](https://github.com/oluengo/tansu/releases/tag/v0.5.7)는 세트 ID 기반 Usus 멀티파트 백업을 읽고 씁니다. 저장 도중 중단된 작업은 미완료로 보고하며, 잔여 데이터는 표시되는 백업 목록에서 제외합니다. 교체된 사본은 먼저 휴지통으로 이동합니다. [Usus v3.19.0](https://github.com/oluengo/usus/releases/tag/v3.19.0)은 중단에 강한 Nostr 백업 형식을 제공하며, Tansu v0.5.7이 이 형식을 사용합니다. 쓰기가 중단되어도 이전의 완전한 백업은 그대로 유지되고, v3.19.0 이전의 Usus 버전은 새 형식을 읽지 못합니다. [Tansu v0.5.9](https://github.com/oluengo/tansu/releases/tag/v0.5.9)에서는 공개 잽 페이지에 원본 노트와 함께 송금자와 수신자가 표시됩니다. 합계를 계산할 때는 추가 릴레이와 잽에서 참조된 릴레이도 조회하며, 집계 범위가 완전하지 않을 수 있다는 안내를 덧붙입니다.

### grain {#0ceanslim-grain}

Grain [v0.9.0](https://github.com/0ceanSlim/grain/releases/tag/v0.9.0)은 요청 유실로 발생하는 이력 동기화 누락을 수정하고, 중복된 교체 가능 이벤트가 저장된 사본을 삭제하는 문제를 막습니다. 데이터 보존 기능은 도메인 장애 중에도 캐시된 권한 목록을 유지하며, 불러온 목록이 없으면 보호가 적용된 정리 작업을 건너뜁니다.

### nosvelte {#akiomik-nosvelte}

nosvelte [v0.6.2](https://github.com/akiomik/nosvelte/releases/tag/v0.6.2)는 ID가 일치하지 않는 이벤트를 거부하고, 요청 기반 훅과 컴포넌트가 릴레이 구독을 발행하도록 수정하며, 릴레이 연결 상태 훅에서는 키마다 최신 값만 유지합니다.

### Cashu.me {#cashubtc-cashu-me}

Cashu.me는 [0.4](https://github.com/cashubtc/cashu.me/releases/tag/0.4)에서 끊어진 NWC 연결과 동시 요청을 처리하고, npub.cash의 Lightning Address 연동을 통합하며, 실시간 잽 업데이트를 추가합니다.

### diVine {#divinevideo-divine-mobile}

[diVine 1.0.50](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.50)은 시리즈를 Android 갤러리로 내보내고, 태그가 지정된 Android 소스에서는 [큐레이션 목록 설명](https://github.com/divinevideo/divine-mobile/pull/12640)을 이벤트 본문에 중복 저장하지 않고 [NIP-51](/ko/topics/nip-51/) 태그에 유지하며 게시된 시리즈 에피소드에 [크리에이터 증명](https://github.com/divinevideo/divine-mobile/pull/12258)을 추가합니다. 미출시 `main`에서는 기본 비활성화 상태인 `privateVideos` 기능(개발 환경 테스트만 완료, 프로덕션 미검증)을 도입해 크리에이터 전용 업로드와 [복원 가능한 클립](https://github.com/divinevideo/divine-mobile/pull/12772)을 지원하고, [초기 로딩 중 프로필 및 NIP-05 편집](https://github.com/divinevideo/divine-mobile/pull/12827)을 보호하며, [프로필 저장](https://github.com/divinevideo/divine-mobile/pull/12786)을 모든 릴레이 기준으로 보류해 오래된 kind-0에 대비합니다. 또한 [분할 Blossom 재시도·재개 및 삭제 시 취소](https://github.com/divinevideo/divine-mobile/pull/12816)를 수정하고 [동영상보다 삭제 이벤트를 먼저](https://github.com/divinevideo/divine-mobile/pull/12820) 가져옵니다. 재시작 후 온라인 상태에서는 [미게시 팔로우·언팔로우를 재시도](https://github.com/divinevideo/divine-mobile/pull/12807)하고, 릴레이 조회와 삭제를 통해 [기기 간 리포스트 정합성을 맞춥니다](https://github.com/divinevideo/divine-mobile/pull/12787). 다만 조회 결과가 불확실하면 중복이 발생할 수 있습니다. 실행 중이고 온라인 상태일 때는 [사용자 목록 릴레이를 재시도](https://github.com/divinevideo/divine-mobile/pull/12780)하며 재연결 시 실시간 구독을 유지합니다. [기기 신원 전환](https://github.com/divinevideo/divine-mobile/pull/12750) 시에는 읽을 수 있는 기존 키를 먼저 보존하고, [원격 서명자 전환](https://github.com/divinevideo/divine-mobile/pull/12753) 시에는 로컬 키를 유지합니다. 새로 예약된 동영상은 해당 기능을 지원하는 릴레이에서만(프로덕션 미검증) 게시 시점까지 [사운드와 자막이 보류](https://github.com/divinevideo/divine-mobile/pull/12777)되며, 그렇지 않은 경우에는 공개된 뒤 다시 열 때 전송됩니다.

### njump {#fiatjaf-njump}

njump [v0.3.1](https://github.com/fiatjaf/njump/releases/tag/v0.3.1)은 존재하지 않는 프로필의 캐싱 시간을 여섯 시간에서 일 분으로 줄이고, 운영자가 설정한 릴레이의 접근성은 유지하면서 방문자가 지정한 미디어 및 릴레이 대상을 공인 주소로 제한합니다. 패키징 문제는 [v0.3.2](https://github.com/fiatjaf/njump/releases/tag/v0.3.2)에서 수정되었습니다.

### Avestruz {#glima-avestruz}

[v0.1.9](https://github.com/glima/avestruz/releases/tag/v0.1.9)의 프로필 화면에서는 독자가 노트를 선택하지 않고도 사용자 단위 잽을 시작할 수 있으며, 키 공유를 위해 해당 프로필의 Nostr URI를 인코딩한 QR 코드가 표시됩니다.

### Citrine {#greenart7c3-citrine}

안정판 Citrine [v3.4.2](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.2)는 새로 추가된 정적 웹 클라이언트를 즉시 제공하며 재실행 후에도 유지합니다. 이 릴리스는 저장 및 정리 과정에서의 이벤트 만료 처리도 수정합니다. 미출시 `master`에서는 데이터베이스 백업을 매일 실행하며 주간 또는 월간 대안과 선택적 보존 설정을 지원하는 [백업 제어 기능](https://github.com/greenart7c3/Citrine/commit/c970846bfd9a669203a4992f4562a4b01df77d90)을 추가합니다.

### Nalgorithm {#jooray-nalgorithm}

Nalgorithm Android [1.0.5](https://github.com/jooray/nalgorithm/releases/tag/android-v1.0.5)는 형식이 잘못된 팔로우 목록 항목을 무시하면서 정상 항목은 유지합니다. 또한 개별적으로 유효하지 않은 상호작용도 건너뜁니다.

### XMRadar {#kyc-rip-xmradar}

XMRadar [v0.6.27](https://github.com/KYC-rip/xmradar/releases/tag/v0.6.27)은 작성기에서 [Blossom](/ko/topics/blossom/)을 통해 MP4와 WebM 동영상뿐 아니라 MOV 파일도 첨부할 수 있도록 지원합니다. 패키징된 릴리스에는 인용 참조도 포함됩니다.

### Hanami {#letdown2491-hanami}

Hanami가 공개한 [v0.14.1 릴리스](https://github.com/Letdown2491/hanami/releases/tag/v0.14.1)는 [Blossom](/ko/topics/blossom/) 서버가 URL-safe 및 표준 base64 인증 토큰을 모두 수용하도록 업데이트한다. [Hanami v0.14.2](https://github.com/Letdown2491/hanami/releases/tag/v0.14.2)는 해당 디코더를 유지하면서 업로드와 백업의 권한 검증을 별도로 강화하고, 다른 소유자가 자신의 사본을 삭제하더라도 사용자의 미러 사본을 보존한다.

### Linky {#linky-fit-linky}

[linky-v26.12.4](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.4)는 연락처 멘션, 그룹 목록 공유, 인용 원문 이동, 그리고 릴레이 재량에 따라 처리되는 서명된 계정 삭제 요청을 추가한다. [main에 병합된](https://github.com/linky-fit/linky/pull/1032) 변경 사항은 수신함 따라잡기 페이지를 유지하고 단일 ack만으로 전송을 진행하게 한다. 아울러 오래된 소켓을 교체하고 뒤늦게 도착한 Lightning 주소를 적용하며, 네이티브 iOS 서명 및 검증 기능도 더한다. [열린 PR](https://github.com/linky-fit/linky/pull/1038)은 Nostr 프록시 결제를 위한 초안 kind 24141을 제안한다. 이 방식에서는 연락처들이 제안을 검토하고 수락한 뒤, 선택된 연락처만 비공개 은행 송금 안내를 받는다. 로컬 모의 테스트만 제시되었을 뿐 실제 자금을 사용한 실행이나 도입은 주장되지 않았으며, [업스트림 접수](https://github.com/linky-fit/linky/issues/1039)는 별도로 추적되고 있다.

### Transponder {#marmot-protocol-transponder}

[transponder-v0.4.0](https://github.com/marmot-protocol/transponder/releases/tag/transponder-v0.4.0) 릴리스는 실패한 APNs 및 FCM 전달을 최대 오 분간 재시도한다. 부하나 중단 상황에서도 인그레스와 프로바이더 큐가 유효한 트리거를 계속 처리하도록 유지하며, 시작 시 릴레이 URL도 검증한다. 업그레이드하는 운영자는 이전에 릴레이 URL에 포함했던 비밀번호를 교체해야 한다.

### Haps {#mmalmi-haps}

Haps [v0.1.45](https://github.com/mmalmi/haps/releases/tag/v0.1.45)는 기본적으로 암호화되고 압축된 카탈로그 업로드를 도입하며 작성자 스크린샷을 16장까지 허용한다. 후속 [v0.1.46](https://github.com/mmalmi/haps/releases/tag/v0.1.46) 데스크톱 바이너리는 이미 설치된 무감사 릴리스가 기본 임곗값 조건에서 업데이트하거나 롤백할 수 있게 한다. 이때 신규 설치, 감사 완료 설치, 더 엄격한 임곗값, 경고, 뮤트된 게시자에 대한 검사는 그대로 유지된다.

### Equinox {#newrizen-equinox}

[v2.1.2](https://github.com/newrizen/equinox/releases/tag/v2.1.2)까지 Equinox는 읽지 않음 표시와 원본 게시물 링크를 포함한 알림 피드와 앱 내부 및 외부 알림을 추가한다. [v2.1.4](https://github.com/newrizen/equinox/releases/tag/v2.1.4) 릴리스는 재설치에 대비해 암호화된 앱 전용 게시자 팔로우를 Nostr에 동기화하되 릴레이 항목은 삭제하지 않는다. 누락된 즐겨찾기를 재시도하고 동기화 도중 이루어진 변경 사항도 보존한다.

### Readstr Desktop {#privkeyio-readstr-desktop}

데스크톱 릴리스 [v0.5.1](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.1)과 [v0.5.2](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.2)는 이벤트 kind 중 하나가 거부되면 지원되는 kind를 재시도하고, 릴레이가 상한을 두면 큰 필터를 분할해 클라이언트 간 상태 동기화를 유지한다.

### Granary {#snarfed-granary}

Nostr 연동에는 `nostr` 엑스트라(extra)가 필수이며, 이는 [v13.0](https://github.com/snarfed/granary/releases/tag/v13.0)에서 적용된다. 변환 과정에서는 인용 게시물 링크를 보존하고 Nostr 프록시 태그를 ActivityStreams 정규 프록시 링크로 매핑한다. 팔로우 이벤트는 빈 content를 사용하며 일관되게 직렬화된다.

### Tender {#tajava2006-tender}

Tender는 [android/v0.3.1](https://github.com/tajava2006/tender/releases/tag/android/v0.3.1)부터 [v0.4.0](https://github.com/tajava2006/tender/releases/tag/android/v0.4.0)까지 잽 기능을 개선하고 전송 재개를 지원하며 Lightning 인보이스 및 주소 결제도 함께 제공한다. 다만 인보이스를 수신하려면 앱이 실행 중이어야 한다. [v0.4.1](https://github.com/tajava2006/tender/releases/tag/android/v0.4.1) APK는 메인테이너 테스트에서 NWC 잽 준비 시간을 약 4초에서 0.4초로 줄였으며, Lightning 전달은 변함이 없다. 이전 빌드로는 마이그레이션된 지갑을 열 수 없다.

### Staircase {#tools-relay-staircase}

Staircase 포지(forge) 릴리스 [v0.1.64](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.64)는 원본 로컬 사본이 없더라도 Cordn이 여러 코디네이터에 걸쳐 채팅을 해산할 수 있게 하며, 키 마커로 npub 바인딩이 확인된 구성원을 식별한다. 십이월 29일 릴리스 [v0.1.65](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.65)는 Android와 데스크톱에서 다운로드한 암호화 첨부 파일을 기본 30일간 보관하고 만료 기간 설정과 삭제 제어 기능을 제공한다. 웹 버전은 여전히 열람 시점에 첨부 파일을 불러온다. 십이월 30일 릴리스 [v0.1.66](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.66)은 초기 동기화에 앞서 로컬 채팅을 먼저 열고, 게시된 연결 기기 상태를 기다린 뒤 로컬 상태를 폐기한다. 이 업데이트는 Amber 승인을 일괄 처리하고 중복되거나 진행 중인 승인 프롬프트가 나타나지 않게 한다.

### LibreTag {#jooray-libretag}

태그 추적 앱인 LibreTag는 [v0.19.0](https://github.com/jooray/libretag/releases/tag/v0.19.0)에서 릴레이 및 브리지 보고와 알림 타이밍의 신뢰성을 높이고, 키가 변경되어도 추적기 이력을 보존한다. [서명된 0.19.1 릴리스](https://njump.me/nevent1qqszq6c3rph9f4mngmexr5ahdcpdjm5uvug4zdkmrvekkmzv4l569jqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkl0gvq6)에서는 펌웨어가 페어링 해제 전에 태그 데이터를 삭제한다. 다만 메인테이너는 이 새 페어링 해제 동작을 시뮬레이션에서만 테스트했다.

### Wavestr {#oluengo-wavestr}

라이브스트림 앱 [Wavestr v0.17.1](https://github.com/oluengo/wavestr/releases/tag/v0.17.1)은 수신하는 라이브 이벤트의 서명 검증과 브라우저 세션 전용 지갑 옵션을 추가한다. 해당 [서명된 릴리스](https://njump.me/nevent1qqsdc95rwe4y8l2ztawuefsqjwhukqrypn5ukczuux5qdmk9qp955ncprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjacd0)는 웹과 함께 Android 및 데스크톱 지원도 명시한다. Android 백업에는 지갑과 원격 서명기 연결 정보가 포함되지 않는다. 기기 간 덮어쓰기를 막기 위해 Nostr 기반 즐겨찾기를 동기화할 때는 릴레이 사본을 먼저 가져온 뒤 마지막 동기화 사본을 기준으로 삼방향 병합한다. 이를 통해 독립적인 편집과 의도적인 삭제가 보존될 수 있다. 웹 동기화 상태는 현재 Nostr 계정을 따른다.

### NYM {#spl0itable-nym}

NYM은 GitHub에 바이너리를 업로드하지 않은 채 [v3.76.545+1188](https://github.com/Spl0itable/NYM/releases/tag/v3.76.545%2B1188) 태그를 지정했습니다. 소스 변경 사항에는 선택적 Tor/onion 릴레이와 함께 근거리 폰 메시의 저장 후 전달 메시지와 온라인 휴대전화로의 봉인된 핸드오프가 포함됩니다. 별도의 십이월 30일 [서명된 Zapstore 릴리스](https://nostr.at/nevent1qqsrvf5ake6q9wanzf50y05gjynzwa4ekk45kswms8v2cca9fkd58mcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfcp9g8)는 일치하는 서명된 패키지 이벤트 및 이용 가능한 APK와 함께 Android 3.76.545를 배포합니다. 스토어 버전 코드는 1193으로, GitHub 태그 레이블과 다릅니다. 이 출처들만으로는 GitHub 빌드와의 바이트 단위 일치 여부나 다른 플랫폼에서의 배포 여부가 입증되지 않습니다.

### Amethyst {#vitorpamplona-amethyst}

Amethyst의 `main` [브라우저 클라이언트](https://github.com/vitorpamplona/amethyst/pull/5235)(DM, 그룹, 통화, 업로드)는 [app.amethyst.social에서 운영 중](https://github.com/vitorpamplona/amethyst/pull/5274)이며 로그인은 테스트되지 않았습니다. 아직 출시되지 않은 `main`에서는 사용자 호스팅 [Blossom 및 분할 경로 릴레이](https://github.com/vitorpamplona/amethyst/pull/5246)와 [편집 안전 릴레이 설정 및 재개 가능한 동기화](https://github.com/vitorpamplona/amethyst/pull/5230)가 추가되며, 신규 DM 수신함의 relay.nostr.com은 [relay.nostrcheck.me](https://github.com/vitorpamplona/amethyst/pull/5275)로 대체됩니다. 여기에는 [`amy` 스크립팅 및 원격 서명자 페어링 제어](https://github.com/vitorpamplona/amethyst/pull/5240), 플래그로 제어되는 [`amy mcp --app`](https://github.com/vitorpamplona/amethyst/pull/5276), 그리고 일치하는 계정의 캐시된 데이터만 사용하는 [사전 승인 원격 서명 동의 미리보기](https://github.com/vitorpamplona/amethyst/pull/5259)도 포함됩니다. 아울러 [Iris Games NIP-82 매니페스트](https://github.com/vitorpamplona/amethyst/pull/5224)를 렌더링하고, NIP-75 목표가 결합된 [Catallax 호환 바운티](https://github.com/vitorpamplona/amethyst/pull/5286)를 지원합니다. NIP-34에서는 승인이 필요한 [번역 PR](https://github.com/vitorpamplona/amethyst/pull/5280)을 추가하며, 서명이 거부되거나 시간 초과되어도 유지되고 중복 제출을 막는 [NIP-37 Git 이슈 초안](https://github.com/vitorpamplona/amethyst/pull/5262)을 저장합니다. zap.stream의 [표준 HLS 폴백](https://github.com/vitorpamplona/amethyst/pull/5283)은 iOS/macOS 소스에만 포함되어 있으며 Apple 릴리스는 확인되지 않았습니다. 개인용 Android 사전 릴리스 [v1.23.0-personal2](https://github.com/vitorpamplona/amethyst/releases/tag/v1.23.0-personal2)는 응답성 개선 작업(#53에서 다룬 병합 소스)을 패키지에 담아, 하트비트 없이도 최근 응답한 DVM을 표시하고 길게 눌러 보내는 맞춤 잽을 추가합니다.

### Zap Cooking {#zapcooking-frontend}

태그가 붙지 않은 프론트엔드 `main`(프로덕션 배포 미확인)에서는 [통합 작성기](https://github.com/zapcooking/frontend/pull/1296)가 추가되어, 미서명 초안의 [Recipe/Read 미리보기](https://github.com/zapcooking/frontend/pull/1373)와 내용을 유지하는 [답글/인용 전환](https://github.com/zapcooking/frontend/pull/1382)을 지원합니다. [일 분 서명 시간 초과](https://github.com/zapcooking/frontend/pull/1345) 기능은 편집 잠금을 해제하고 늦게 도착한 서명을 무시합니다. [Pantry 전용 게시물과 재시도는 수신함 릴레이를 건너뜁니다](https://github.com/zapcooking/frontend/pull/1297). 클라이언트 간 작성자 서명 기반 [레시피 댓글 삭제](https://github.com/zapcooking/frontend/pull/1346)는 답글을 유지합니다. [편집 충돌 방지 기능](https://github.com/zapcooking/frontend/pull/1356)은 열기와 게시 시점(외부 서명 이후 포함)에 상태를 확인해 더 새로운 레시피 버전이나 삭제가 발견되면 안내 창을 띄웁니다. 다만 동시 쓰기를 막지는 못하며, 건너뛰었거나 연결할 수 없는 릴레이에만 존재하는 이벤트도 확인하지 못합니다. 암호화된 kind-30078 [지갑 백업](https://github.com/zapcooking/frontend/pull/1363)은 [Sidecar/Wisp 복원](https://github.com/zapcooking/frontend/pull/1274)을 지원하며, 릴레이 두 곳의 확인을 요구하고 미확인 릴레이를 보고합니다. 결과가 불확실한 원탭 NWC/Spark 잽은 [다시 묻지 않고 대기 상태로 유지](https://github.com/zapcooking/frontend/pull/1383)됩니다. 현재 열려 있는 [다중 지갑 제안](https://github.com/zapcooking/frontend/pull/1377)은 브라우저 지갑과 함께 NWC와 Spark 연결을 유지하고, 계정 및 브라우저별 결제 주체 선택을 기억하는 방안을 담고 있습니다. 이 제안에 따르면 팝업 없이 Sidecar와 Coaster를 탐색하게 됩니다. 별도로 [PR #1281](https://github.com/zapcooking/frontend/pull/1281)과 [커밋 2693d5f](https://github.com/zapcooking/frontend/commit/2693d5f342962eba62c86578a261dbde0a72a1f3)는 자격을 갖춘 Lightning 결제 회원을 대상으로 예약된 Nostr DM 갱신 알림(멤버십 및 만료일당 한 건 발송, 실행 실패 알림 포함)을 다룹니다. 소스에는 릴레이 네 곳이 기재되어 있습니다. 프로덕션 마이그레이션 기록에 따르면 십이월 29일 15:03 UTC에 알림 기능이 활성화되었으나, 첫 DM 전달은 독립적으로 확인되지 않았습니다. [Android](https://github.com/zapcooking/zap_cooking_android)에서는 [서명된 1.10.3](https://njump.me/nevent1qqsxr98p8x204ametw2amq70d98pqeu44z298h8nlqrrdnuj035ku3qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetklegqtt) 버전이 Amber 같은 외부 서명자를 사용할 때의 비공개 메시지 불러오기 기능을 복구합니다.

### Armada {#armada}

[Armada](https://armada.buzz)는 스레드, 읽지 않음 표시, 하위 채널, 가입 요청을 추가한 [서명된 릴리스](https://njump.me/nevent1qqs25424qcq904temdf0pv8aa6565wy844vrknapj3hjcg04fj7rc8cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk63v6rk)를 출시했으며, 각 기능은 릴레이 기반 서버에만 적용됩니다.

### NoorNote {#77elements-noornote}

NoorNote의 [서명된 릴리스](https://njump.me/nevent1qqs8vcd3c2vhf04x7kxtx4lg3vhzx83ctelhhungg4h6z6jmyd4u3vsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcqxn8t)는 기기 간 전자책 라이브러리와 구절을 노트에 직접 인용하는 기능을 추가합니다. 해당 릴리스에는 nostr.build 대시보드도 포함되며, 2.3.2에서는 요건을 충족하는 계정 요금제에 전자책 직접 업로드 기능이 추가됩니다. 십이월 29일에 올라온 두 건의 서명된 노트([한 게시물](https://nostr.at/nevent1qqs95k0vt9l0l8melka0rtl03aqmzrnf6km3dpk5v2vrgu5tuyshn0qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknp0zdf)과 [별도 게시물](https://nostr.at/nevent1qqsqdlxy5ny9reg0u6r2thu7hwuv9kpt8jypz42e97rm8k8l0ftm9rcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk7j93d4))는 Android 2.3.3과 2.3.4를 다룹니다. Android 2.3.3은 팔로우, 북마크, 뮤트, 트라이브에 삼방향 병합을 사용합니다. 이 병합 방식은 삭제 내역과 해당하는 비공개 메타데이터를 유지하며, 동기화 도중 이루어진 편집 내용을 대기열에 저장합니다. Android 2.3.4는 기기 내에서 답글을 필터링합니다. 팔로우한 작성자와 명시적으로 Not spam으로 표시된 작성자의 답글은 계속 표시되며, 사용자는 숨겨진 답글을 펼쳐 보고 숨김 상태를 재정의할 수 있습니다. GitHub에는 2.3.3이나 2.3.4에 해당하는 공개 릴리스 태그가 없으며, 다른 플랫폼은 확인되지 않은 상태입니다.

### GitWorkshop {#gitworkshop}

Nostr 네이티브 git을 위한 GitWorkshop의 [서명된 릴리스](https://njump.me/nevent1qqsdxz8tvew6u0jjzcms6fwm2gpvm2wn79xq5kdjn2n0rptm9jtx92cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkymclfl)에서는 사용자가 풀 리퀘스트 리비전을 비교하고 리뷰어가 확인했던 diff를 다시 열 수 있습니다. 이번 릴리스는 저장소 간 리뷰와 에이전트 답글도 수신함으로 가져옵니다.

### Imwald Android {#git-imwald-eu-silberengel-imwald-android}

Imwald Android의 이전 [서명 릴리스](https://njump.me/nevent1qqsqfrd4j2hwxww65z6d45jtwskxz2qshpdvuw4zh3ysuan5qc4k0agprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8e70ns)는 Amber 사용 기능을 복원하고 임시 노트 검색과 임베딩, 그리고 게시된 kind 30030 이모지 팩을 추가합니다. 버전 0.5.28은 기존 비공개 DM 인터페이스를 제거합니다. 십이월 29일자 Android [v0.5.31](https://git.imwald.eu/silberengel/imwald-android/releases/tag/v0.5.31)은 E/e 이벤트 태그가 생략된 Zapstore 댓글을 포함해 A/a 좌표에서 주소 지정 가능한 스레드 루트를 해석합니다. 이 릴리스는 기본적으로 공개 검색 릴레이를 검색과 ID 조회로만 제한하며, 피드와 스레드는 인박스와 아웃박스 라우팅을 따릅니다. 해당 라우팅에서도 명시적으로 나열된 릴레이는 계속 사용할 수 있습니다. [서명 노트](https://nostr.at/nevent1qqs23f2n67zsg9nuv4gpvdmur0kqea9ecnu2fm75w4zw9kdagjkj9ksprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfrhm06)와 Zapstore 등록 정보는 포지 릴리스와 일치하며, 런타임 동작은 아직 검증되지 않았습니다.

### SkateSpots {#skatespots}

[SkateSpots](https://skate-spots.org)는 111개 빌드에 걸친 Android [릴리스 시리즈](https://njump.me/nevent1qqs868w0mavnx9xtm76gh0tq9ydgv73xg8cm7uutu27g4y5nlhmn38gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkenngxp)에서 백그라운드 상태의 Nostr 그룹 통화 수신 확인과 부재중 통화 처리를 개선합니다. 이 시리즈는 암호화 대화방 복구도 향상하며 기존 [NIP-17](/ko/topics/nip-17/) 메타데이터 폴링을 폐기합니다.

### Hopp {#gitlab-com-nodesignal-hopp}

[서명 릴리스](https://njump.me/nevent1qqswe890tdz8qdf9ekmtwd2cnmzxzh45980wv2pmshxu4qq9y6mauesprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk9apx65)를 통해 [Hopp](https://gitlab.com/nodesignal/hopp)은 팟캐스트 청취자가 Nostr의 해당 에피소드 아래에 클립을 게시할 수 있게 합니다. 다시보기에는 원래 라이브 채팅을 타임라인과 별도 보기로 포함할 수 있습니다.

### Agora Spot {#gitlab-com-soapbox-pub-agora}

[Agora Spot](https://agora.spot)은 Nostr 비트코인 후원 앱([공식 프로젝트](https://gitlab.com/soapbox-pub/agora))이며, [서명 릴리스 2.12.3](https://njump.me/nevent1qqsqtts93y02kjswsg4t3h39lnlzqysmu3n9uf77aqheh7v9w50s22sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8a0p67)을 출시합니다. 이 앱은 결제 전에 잽 수령인을 식별하고, 결제를 찾아낸 뒤에만 캠페인 후원과 비트코인 잽을 집계합니다.

### Magnetar {#awake-devel-magnetar}

프리릴리스 [v0.4.0](https://github.com/awake-devel/magnetar/releases/tag/v0.4.0)은 같은 초에 몰린 이벤트 버스트를 기록의 끝으로 간주하지 않고 중단된 Nostr 크롤링 순회를 재개합니다. 이 버전은 Nostr 이벤트와 릴레이 설정을 새 데이터베이스로 복사하며, 기존 데이터베이스에서는 시작할 수 없습니다.

### Dogfight '44 {#smartalb-dogfight-44}

브라우저 게임 [Dogfight '44](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/README.md)는 [Nostr 로비](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/docs/MULTIPLAYER.md)를 통해 아레나를 탐색하며, 기본으로 WebRTC를 사용하고 실험적인 Nostr 릴레이 게임플레이도 지원합니다. 태그된 [v2.7.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.7.0)은 서명된 편대 멤버십 워크플로와 옵트인 방식의 암호화 비행일지 동기화를 제공하며, 이는 [v2.13.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.13.0)에서 최초 로그인 복원과 기체 도색으로 확장됩니다. [v2.9.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.9.0)은 보호된 Nostr 및 편대 대상을 위한 경기 중 텍스트 무전을 추가합니다. 이어서 [v2.11.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.11.0)은 공개 Ready Room(게스트 읽기, 로그인 게시)과 비공개 NIP-17 아레나 초대를 도입합니다. [v2.14.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.14.0)은 아레나를 확장하고 기존 [nsite](/ko/topics/nip-5a/) 미러를 연결합니다. 프로덕션 배포에는 양쪽 Blossom 제공자에 대해 상한이 설정된 서버별 단일 워커 재시도([v2.15.2](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.2))와 일일 복제본 검증 및 복구([v2.15.3](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.3))가 추가됩니다. 태그된 게임플레이와 프로덕션 미러 외에, 병합된 `main` CI([PR #144](https://github.com/SmartALB/dogfight-44/pull/144), [PR #149](https://github.com/SmartALB/dogfight-44/pull/149))는 검사가 통과하면 적격 기능/버그수정 브랜치마다 Blossom nsite 미리보기 하나를 프로비저닝하고 마지막으로 통과한 미리보기를 유지합니다.

### nostrface-relay-startos {#bitcoinismoral-nostrface-relay-startos}

nostrface-relay-startos [v0.4.0_10](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_10)(패키지만 점검, 실제 StartOS 설치 미확인)은 Gitea 탐색을 연결된 계정의 저장소로 제한합니다. 공개 미러링은 기본값이 꺼짐이며, 비공개 게시는 옵트인과 토픽 지정이 필요합니다(업그레이드 시 이벤트를 철회하지 않고 두 설정을 모두 꺼짐으로 초기화합니다). [v0.4.0_9](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_9)는 게시된 항목만 기록하고 헬스체크 오류 보고를 적용해, 실패가 발생해도 중단하지 않고 동기화를 이어 갔습니다.

### relayscout {#jxck-s-relayscout}

릴리스 [v0.1.5](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.5)는 느린 소스가 시간 초과되어도 완료된 탐색 읽기 결과를 보존합니다. 이에 앞선 [v0.1.4](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.4)는 각 소스에 연결 하나와 자체 메모리 예산을 부여합니다.

### iris-kit {#mmalmi-iris-kit}

Hashtree는 [runtime-v0.2.62](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.62)와 [runtime-v0.2.64](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.64)에서 교체 가능 이벤트 보관과 Negentropy 동기화를 지원하는 기본 릴레이 두 개를 추가합니다. 공유 Nostr 헬퍼는 아티클 이미지 URL을 정제하며, Hashtree 도구는 잠재적 활성 콘텐츠를 다운로드 형태로 제공합니다.

### nostr-pubsub {#mmalmi-nostr-pubsub}

TypeScript 전송 릴리스 [nostr-pubsub-ts-v0.5.56](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.56)은 릴레이가 보고한 시각까지 릴레이 읽기를 중단하며, Damus 릴레이가 사용하는 문구도 인식합니다.

### Plebeian Signer {#plebeianapp-plebeian-signer-v3}

Plebeian Signer [v1.6.0](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.6.0)은 쉬운 문구의 승인 프롬프트와 저장된 권한에 사이트나 릴레이 이름을 명시합니다. 또한 인가된 Plebeian 노드가 상태 경고를 발생시키고 복구를 보고할 때 이를 종료할 수 있게 합니다.

### Bouquet for Android {#kengirie-bouquet-android}

Bouquet for Android는 [NIP-5A](/ko/topics/nip-5a/) 사이트를 읽으며, Nostr 릴레이에서 서명된 매니페스트를 가져오고 [Blossom](/ko/topics/blossom/) 서버에서 파일을 직접 받아옵니다. [v0.3.0](https://github.com/kengirie/bouquet-android/releases/tag/v0.3.0) 업데이트([Zapstore에서 서명](https://njump.me/nevent1qqsy4a07g6qxmhzkl7dkk05lmw63m4gc98r9h9dknlhl8ldejlw4fegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkt52tkv), 십이월 30일)는 10분간 활동이 없으면 종료되는 포그라운드 서비스를 통해 시스템 브라우저에서 웹사이트에 계속 접근할 수 있게 유지합니다.

### Voca {#zapstore-voca}

Voca는 패키징된 Android [v1.10.0](https://njump.me/47403782a94f89a3af2126b04eaa15d7bd8e059a555ab3e9df99b0f460191cae)을 Zapstore에 배포하며, RSS 및 Atom과 함께 [Nostr 글](/ko/topics/nip-23/) 전문 구독 수신함을 저장하는 암호화된 로컬 데이터베이스를 추가했다. 이번 릴리스에는 Nostr 릴레이 처리 수정 사항도 포함된다.

### Nix Relay {#satstack-nix-relay}

Nix Relay의 태그된 [v0.2.0](https://github.com/satstack/nix-relay/releases/tag/v0.2.0) 릴리스는 NixOS strfry 운영자 플레이크를 공개한다.

### Nymbot {#spl0itable-nymbot}

Nymbot의 [개발자 서명 Android 1.0.11](https://nostr.at/nevent1qqsplpn05hettl5r4d8p63hzz5l0ft2e3kz2lt7paflyhplxvf0fzpsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkxavy0a)은 기기 간 편집 내용을 동기화한다. 두 경로로 들어오는 응답의 중복을 제거하고 중복 예약도 방지한다. 비활성화하지 않는 한 앱이 닫힌 뒤에도 저장소 및 조사 작업이 서비스에서 계속 실행된다. 팀 작업도 마찬가지다.

### OnlyBoosts Radio {#reedbtc-onlyboosts-radio}

OnlyBoosts Radio 알파 [1.0.0-rc30](https://github.com/ReedBTC/onlyboosts-radio/releases/tag/1.0.0-rc30) Android APK는 웹 클라이언트와 호환되는 Nostr 부스트 노트의 수동 전송을 지원한다. 지갑 자금을 사용하는 선택적 자동 부스트 설정도 포함하며, 이 설정은 Nostr에 동기화된다.

### Randooom {#sixcy-26-randooom}

Randooom의 공개 [Android v2.4.1](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.1) APK는 채팅 신고/차단 기능과 오디오 메시지를 제공한다. 로컬/전송/백업 메시지 만료 기능도 추가하지만, 제삼자 릴레이의 보장은 없다. [v2.4.0](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.0)은 선택적 공개 피드 내 어시스턴트가 보내는 서명된 kind-1 답글을 추가한다. Firebase 계정과 LiveKit 통화는 Nostr 메시징과 분리된 상태를 유지한다.

### rIRC {#sixcy-26-rirc}

Android용 [rIRC v1.0.4](https://github.com/Sixcy-26/rIRC/releases/tag/v1.0.4)는 수신자의 공개 키를 알고 있을 때 레거시 [NIP-04](/ko/topics/nip-04/) 다이렉트 메시지를 지원한다. 이번 릴리스는 릴레이 확인 응답 이후 메시지 전송 상태를 표시하며 명시적인 릴레이 관리 기능도 추가한다.

### Nek.uno {#iami-earth-nekuno}

[Nek.uno](https://nek.uno/) [v7.2.0](https://github.com/iami-earth/nekuno/releases/tag/v7.2.0)은 [소스](https://github.com/iami-earth/nekuno/commit/c876205b92e97e576adf1f5db4313cc441aebe81)에서 브라우저 HTML과 Android APK 애셋을 별도로 패키징한다. 초대 코드 매칭과 기본 그룹 전용 공개 설정을 갖추었으며, 공개 게시판이 차단된 환경에서 피어 탐색에 쓰는 독립형 제한 Nostr 게시판 릴레이도 선택적으로 포함한다. 이전 [v7.0.0](https://github.com/iami-earth/nekuno/releases/tag/v7.0.0)은 MQTT 및 직접 피어 연결과 함께 HTML/Android 공유 조명 임시 릴레이 동기화를 선보였다. Android [v3.0.0](https://github.com/iami-earth/nekuno/releases/tag/v3.0.0)~[v4.0.0](https://github.com/iami-earth/nekuno/releases/tag/v4.0.0)은 서명된 Nostr 탐색과 MQTT, WebRTC를 사용했으며, [v3.0.1](https://github.com/iami-earth/nekuno/releases/tag/v3.0.1)은 영구 프로필을 추가했다.

### PosterChan {#posterchan}

[Zapstore 앱 목록](https://zapstore.dev/apps/place.poster.chan)의 Android 1.0.2800 릴리스 노트에 따르면, 트렌딩 및 게시물 조회는 선택된 릴레이에서만 이루어지며 탐색 기능은 재연결 이후에도 선택한 릴레이를 유지한다. [서명된 릴리스 이벤트](https://njump.me/nevent1qqs8f30v3ghpv5gpnhzk4h9jerft3u94ww3xsxdwwg2rpzgths68lygprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsyk44m7swf9evxazyj0t9h3qmwkj0jkxzqs8hc2f39eautul2kh4strfmfl)는 해당 릴리스를 정확히 식별한다.

### Brezn {#dabena-brezn}

Brezn Android [빌드 146](https://github.com/DaBena/Brezn/releases/tag/build-146)은 [공유된 Nostr 노트 링크를 열고](https://github.com/DaBena/Brezn/compare/build-145...build-146) [안전한 릴레이 힌트를 사용해](https://github.com/DaBena/Brezn/commit/3dfdee60ca78da76733471f8920704adb4aba25c) 해당 노트나 스레드를 찾는다. [빌드 150](https://github.com/DaBena/Brezn/releases/tag/build-150)은 설정된 업로드 서버의 하위 도메인에 있는 [NIP-96](/ko/topics/nip-96/) 업로드 파일 URL을 [스킴과 포트가 일치할 때만](https://github.com/DaBena/Brezn/commit/ef4199a425f8366b4d49e8a8fdd0980de08c7afa) 허용한다.

### Scroop {#scruple-money-scroop}

Scroop의 태그된 [v0.2.1](https://github.com/scruple-money/scroop/releases/tag/v0.2.1) arm64 Android APK는 포럼 Scruple 잽([#34](https://github.com/scruple-money/scroop/pull/34) 포함)을 제공하고 v0.2.0에서 시작된 메인넷 eCash 지원을 유지한다. SeedQR 가져오기/내보내기와 함께 24단어 문구로 eCash 잔액과 내역을 복원하며, 옵트인 방식의 [암호화 릴레이 시드 백업](https://github.com/scruple-money/scroop/pull/40) 기능도 추가한다. 이 백업은 요청 시에만 사용자의 Nostr 릴레이에 게시되며, 저장된 사본 확인과 계정 키 복호화를 제공한다. 릴레이는 교체된 사본을 계속 보관할 수 있다.

### FolioSteward {#lonniev-foliosteward-mcp}

[FolioSteward v0.1.0](https://github.com/lonniev/foliosteward-mcp/releases/tag/v0.1.0)은 십이월 29일에 태그된 상속 재산 관리용 MCP 서버다. [이 릴리스의 README](https://github.com/lonniev/foliosteward-mcp/blob/229b76ef328df35e56242bd66df18b48e82e8b05/README.md)는 Nostr npub 로그인과 함께 npub을 키로 삼고 NIP-05를 선택적으로 포함하는 연락처 명단을 설명한다. Secure Courier로 전송되는 서명된 결정 사항도 문서화하며, 이때 응답 이벤트 ID가 보존된다.

### Witchat {#barefootjoey-witchat}

[Witchat v0.2.0](https://github.com/BarefootJoey/witchat/releases/tag/v0.2.0)은 iPhone Bitchat과 상호 운용되며 Bluetooth 피어가 범위를 벗어나면 Nostr 릴레이를 사용할 수 있는 비공개 그룹을 제공한다. 메인테이너는 Witchat과 iPhone 간 그룹 생성을 테스트했지만, 릴리스 노트 기준 범위 이탈 시 Nostr 경로는 테스트되지 않았다. Windows 실행 파일에는 서명이 없다.

### Streets {#eyemono-moe-streets}

[Streets v1.30.0](https://github.com/eyemono-moe/streets/releases/tag/v1.30.0)의 게시물 메뉴는 Nostr 게시물을 다른 웹사이트에 임베드하기 위한 복사 가능한 HTML을 제공한다. 해당 릴리스 태그와 일치하는 [십이월 29일 프로덕션 배포](https://github.com/eyemono-moe/streets/actions/runs/52556331280/job/162612091209)를 통해 이 업데이트가 [streets.eyemono.moe](https://streets.eyemono.moe) 운영 사이트에 반영되었다.

### Postilla {#isolabellart-postilla}

Postilla [v2.5.0](https://github.com/isolabellart/Postilla/releases/tag/v2.5.0)은 서명된 Android APK를 제공합니다. 설정된 릴레이를 넘어 Nostr 참조 힌트와 작성자가 공개한 릴레이 목록까지 따라갑니다. All을 통한 계정별 선택형 마켓플레이스 검색은 저장된 릴레이를 바꾸지 않은 채 임시 연결로 조회하며, 유용한 외부 소스를 제한된 시간 동안 기억합니다. 항목이 발견된다고 해서 결제 지원까지 확인되는 것은 아닙니다. Android에서는 익명 모드와 NIP-29 커뮤니티 인터페이스가 제거되었습니다. Tor는 별도 설정으로 유지됩니다.

### Disgus {#carlitoplatanito-disgus}

웹사이트용 Nostr 댓글 위젯 업데이트인 [Disgus v0.2.6](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.6)은 새로 붙여넣은 서명 키를 메모리에 유지하고, 로드 시 이전에 영구 저장된 붙여넣기 키를 제거합니다. 이제 NIP-05 배지가 인정되려면 주장한 도메인에서 댓글 작성자의 키를 확인해야 합니다.

### ClipRelay {#tajava2006-cliprelay}

Nostr 클립보드 동기화 도구인 [ClipRelay Android v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/android/v0.3.2)는 재시작 후에도 bunker(원격 서명기) 로그인 상태를 유지하며, Google Play 서비스 없이도 페어링 QR 코드를 스캔합니다. 이 Android 업데이트와 [ClipRelay 데스크톱 v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/desktop/v0.3.2) 모두 진행이 멈춘 로그인을 60초 뒤에 종료합니다.

### nostr-login {#tsukemonogit-nostr-login}

npm에 배포된 [`@konemono/nostr-login` 1.18.0](https://registry.npmjs.org/@konemono%2fnostr-login/1.18.0)([`v1.18.0` 태그](https://github.com/TsukemonoGit/nostr-login/releases/tag/v1.18.0))에서는 사용자가 bunker 승인 시 요청 앱을 알아볼 수 있도록 [NIP-46](/ko/topics/nip-46/) 연결 메타데이터에 사이트 출처(origin)와 아이콘을 전송합니다. 또한 연동 개발자가 별도로 설정하지 않으면 호스트명을 기본값으로 하는 앱 이름도 함께 보내며, 이는 Nostr Connect URL에 적용됩니다.

### Kilowallet {#kilombino-kilowallet}

안정 릴리스 [v1.8.6](https://github.com/Kilombino/kilowallet/releases/tag/v1.8.6)은 GitHub에 Android APK를 등재했으며, Nostr 릴레이로 조율되는 Kilojoin 라운드에 안전장치를 추가했습니다. 이제 서명은 검토한 트랜잭션과 서명 허용 시간으로 제한됩니다. 또한 비정상 종료 후 복구 과정에서도 예약 상태를 지키도록 v6 참여자 서명 기록을 즉시 영구 저장합니다. 공개된 노트에 따르면 기존 Kilojoin 프로토콜은 그대로 유지됩니다.

### tendrl {#limina1-tendrl-engine}

[Tendrl Engine v0.28.0](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.0)에서는 작성기가 kind별 `d` 및 `published_at` 기본값을 생성하고, 명시적으로 수정하기 전까지 이를 잠급니다. 새 NIP-54 위키 식별자는 위키링크를 해석하며, 게시된 주소의 이름을 바꾸더라도 기존 이벤트는 그대로 남습니다. [v0.28.1 릴리스](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.1)는 기본적으로 프로필이 있는 작성자로 발행 피드를 필터링합니다. 현재 사용자와 어시스턴트, 그리고 설정된 작성자는 항상 표시됩니다. 사용자는 이 설정을 바꿀 수 있으며, 로컬 타임라인에는 필터가 적용되지 않습니다. 두 릴리스 모두 공개 Android 빌드와 서버 빌드를 포함합니다.

### Hashtree {#mmalmi-hashtree}

[Hashtree v0.5.39](https://github.com/mmalmi/hashtree/releases/tag/v0.5.39)는 크로스 플랫폼 바이너리를 배포하고 구버전 Haps 호환성을 업데이트했으며, 기본 감사 임곗값은 유지합니다. 폴백 동작은 감사되지 않은 설치 버전과 대상 버전이 고정된 게시자 및 버전과 일치해야 진행되며, 의존성, 경고, 뮤트 또는 누락된 데이터가 있으면 중단됩니다. 적격 여부는 최신 클라이언트가 판별합니다. 패키징된 `git-remote-htree`에서는 다중 ref 푸시 시 [기존 브랜치를 유지](https://github.com/mmalmi/hashtree/commit/d6552228d16159ce3454ad253c1c89a14f75947e)하고, 동시 브랜치 변경이 발생하면 재시도합니다. [실시간 Nostr 미러링](https://github.com/mmalmi/hashtree/commit/ff9aee5ef84c98799006c402535d8f0a84ac3c12)은 프로필 트랜잭션 잠금 경합 중에도 이벤트를 대기열에 유지한 채 활성 상태를 이어가며, 설정된 시작 이력 순회에 앞서 초기 스냅샷이 성공할 때까지 대기합니다.

### ApiForge {#zer-0ne-apiforge}

데스크톱 API 클라이언트 ApiForge는 첫 안정 릴리스 [v0.1.0](https://github.com/Zer-0ne/apiforge/releases/tag/v0.1.0)을 십이월 28일에 공개했습니다. GitHub에는 이 릴리스의 x86_64 Linux tarball과 x86_64 Windows ZIP이 올라와 있습니다. [v0.1.0 README](https://github.com/Zer-0ne/apiforge/blob/v0.1.0/README.md)에 따르면 이 클라이언트는 서명된 [NIP-78](/ko/topics/nip-78/) kind-30078 이벤트 형태로 작업 공간을 공개 Nostr 릴레이에 공유할 수 있습니다. 수신자 암호화가 없는 공유는 공개 평문입니다.

### Postr {#app-postr}

Android Nostr 작성기 [Postr](https://gitworkshop.dev/npub1qwkd5wzftcxquuhtkcg0xn9ed7evksluuppf7qdmdh34ywe9uncs5uqfvl/postr)는 서명된 [1.4.0](https://nostr.at/nevent1qqsw00f4uruc68cyf53sc7z8vggke686pykzqta8am7naeaqk9h9frsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkf0dcty) 릴리스를 십이월 29일에 공개했으며, 커밋 949d5de0d3863ec624202a224b847f47f0031584를 참조합니다. 이번 버전은 Amber가 승인을 요청하는 동안 릴레이 연결을 엽니다. 릴레이는 연결 주소를 볼 수 있지만 클라이언트는 사전에 노트 데이터를 보내지 않습니다. Postr는 첫 릴레이가 반환한 서명 게시물이 정확히 일치하는지 검증한 뒤 성공을 알립니다. 다른 릴레이로의 전송은 백그라운드에서 계속 진행되며, Last post에는 릴레이별 결과가 나열됩니다. 실제 게시는 테스트되지 않았습니다.

### Allod {#allodme-allod}

[NIP-47](/ko/topics/nip-47/) 수수료 상한 제안은 팔월 26일 호에서 다뤘습니다. [PR #2444](https://github.com/nostr-protocol/nips/pull/2444)의 NIP 초안은 아직 열려 있지만, Allod는 [nightly-20261230-1039](https://github.com/allodme/allod/releases/tag/nightly)에서 지갑 측 지원을 내놓았습니다. 이 빌드는 십이월 30일에 [master 병합 4450381](https://github.com/allodme/allod/commit/44503816c339f6f375b4b8b87b5cfc53cf573aad)을 바탕으로 게시된 사전 릴리스로, 포지에는 테스트되지 않은 상태로 표시되어 있습니다. 해당 빌드에서 지갑은 선택적 `max_fee` 값을 Nostr Wallet Connect `pay_invoice`에서 준수하며, 경로 탐색 결과 요청된 상한 내 경로를 찾지 못하면 `FEE_LIMIT_EXCEEDED` 오류를 보고합니다. 안정 버전 [v0.8.5](https://github.com/allodme/allod/releases/tag/v0.8.5)는 `fe45893` 지점을 가리키며 이 변경 사항을 포함하지 않습니다.

### Mado {#oluengo-mado}

[Mado](https://github.com/oluengo/mado/blob/v0.14.0/README.md)는 작성자의 [Nostr 글](/ko/topics/nip-23/)과 노트로 자체 호스팅할 수 있는 정적 웹사이트를 생성합니다. 십이월 28일에 태그된 [v0.13.0](https://github.com/oluengo/mado/releases/tag/v0.13.0) 릴리스는 각 릴레이를 독립적으로 페이징하고, 작성자의 Lightning 서버가 서명한 [NIP-57](/ko/topics/nip-57/) 영수증을 집계합니다. [v0.14.0](https://github.com/oluengo/mado/releases/tag/v0.14.0) 릴리스에서는 프로필 멘션을 해당 Nostr 프로필로 연결되는 이름으로 렌더링합니다. GitHub에는 미리 빌드된 정적 사이트 ZIP 파일이 등록되어 있으며, 내려받은 바이트는 게시된 다이제스트와 일치합니다.

## 개발 중

### Sovereign Podcaster {#sovereign-podcaster}

[sovereign-podcaster](https://gitworkshop.dev/npub1v25jqj332n630klwtqeqxgyrjl4alw4phmluhu2x6lcxzwy9m03suqexw3/nostr.sprovoost.nl/sovereign-podcaster)는 라이브 RSS와 [Blossom](/ko/topics/blossom/) 리디렉션을 유지한 채 두 프로그램을 Castopod에서 Nostr로 이전했다는 운영자 보고를 문서화합니다. [NIP-F4](/ko/topics/nip-f4/)를 사용하는 초안 에피소드 이벤트는 아직 공개 릴레이에 없으며, 프로덕션 에이전트 게시도 테스트되지 않았습니다.

### YourSpace {#yourspace}

[YourSpace](https://yourspace.live)는 Nostr 기반 위젯 홈페이지에서 [휴대폰과 데스크톱 레이아웃](https://gitlab.com/soapbox-pub/yourspace/-/commit/26abf4fee4cc42c45df1ab49bde3c7b6471257f8)을 분리합니다. 게시하면 사용자 키 아래에 이름이 지정된 [NIP-5A](/ko/topics/nip-5a/) nsite와 뷰어를 기록하므로 호환 게이트웨이가 이를 독립적으로 제공할 수 있습니다. 별도의 main 브랜치 커밋은 [방문자 위젯](https://github.com/soapbox-pub/yourspace/commit/519ebb328a8f1b316c0f1e6086a95191679d9a28)을 추가해 로그인 없이 이용하는 [NIP-5D](/ko/topics/nip-5d/) 미니 앱과 [NIP-88](/ko/topics/nip-88/) 투표를 소유자의 [NIP-99](/ko/topics/nip-99/) 리스팅과 함께 지원합니다. 확인한 소스만으로는 현재 라이브 위젯의 리비전을 특정할 수 없습니다.

### nostr-vpn {#mmalmi-nostr-vpn}

[dev에 병합된](https://github.com/mmalmi/nostr-vpn/commit/5898a3cfc16ddf1799711ba3f2d13df1a6748e6d) 소스는 DNS 설정과 사용자 지정 IP를 더해 v2 로스터를 확장하고, FIPS를 거쳐 라우팅되는 트래픽에 서브넷 경로와 크로스플랫폼 접근 제어를 추가합니다. 서명된 Nostr VPN [4.2.0](https://njump.me/nevent1qqsqqzd3l6cky9ag9h0kadxfkj8emq82myee68hdyuennuwjr7ep0scprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk2n8fsn)은 피어 탐색과 시그널링에 Nostr를 사용하는 메시용 Android ARM64 바이너리를 제공합니다.

### Edufeed {#edufeed-app}

병합된 [edufeed-app](https://njump.me/nevent1qqsgr4pkwwjwzv849v9pnt4j6g6g99930wfqsrz7gdssnpclv9tfkjqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcg8fmf6) 소스는 kind 16 [NIP-18](/ko/topics/nip-18/) 리포스트에 릴레이 힌트를 추가하고, 복사한 이모지 팩 URL을 트리밍하며, 캘린더 이벤트에서는 커뮤니티당 하나의 h 태그를 사용합니다. 아울러 registry-of-kinds 태그 빌더 테스트도 포함합니다.

### Bigbrotr {#bigbrotr-bigbrotr}

미출시 `dev`에서 Bigbrotr는 인증된 읽기 전용 아카이브 WebSocket, [HTTP 및 CLI 감사 쿼리](https://github.com/BigBrotr/bigbrotr/pull/2781), 재시작 없는 큐잉을 추가하며, [관측 확인](https://github.com/BigBrotr/bigbrotr/pull/3040)은 이벤트 본문보다 먼저 실행됩니다. 탐색은 [크기 제한 배치](https://github.com/BigBrotr/bigbrotr/pull/3042)와 탐색 누락 상태를 사용하며, CLI와 HTTP 상태는 탐색 실패와 별개로 [실패한 아카이브 통계와 대기 중인 재시도를 보고합니다](https://github.com/BigBrotr/bigbrotr/pull/3018). 센서스 읽기는 [메모리 상한을 두며](https://github.com/BigBrotr/bigbrotr/pull/3044), 뷰, 정책 또는 한도 설정을 수정할 때는 [재수집을 건너뜁니다](https://github.com/BigBrotr/bigbrotr/pull/3039). [스토리지 레이아웃 업데이트](https://github.com/BigBrotr/bigbrotr/pull/3006)는 새 `dev` 레코드가 필요하며, NIP-77 부재 시점을 기록하고 감사 도중 세션 종료를 구분합니다. 이 브랜치는 [센서스 재시도의 중복을 제거](https://github.com/BigBrotr/bigbrotr/pull/3009)하고, [더 저렴한 알려진 이벤트 ID 조회](https://github.com/BigBrotr/bigbrotr/pull/3049) 기능을 NIP-77 동기화에 제공합니다. 또한 새 릴레이 프로브에 이벤트 ID가 없고 출처 추적이 켜져 있으면 [매시간 수집기 재프로브](https://github.com/BigBrotr/bigbrotr/pull/3032)를 실행하며, 그 밖의 경우에는 매주 재시도를 유지합니다.

### nostream {#cameri-nostream}

`rewrite/main`에서 진행 중인 개발은 설정된 피어에게 [NIP-77](/ko/topics/nip-77/) negentropy를 제공하되 [NIP-42](/ko/topics/nip-42/) 인증 이후에만 허용하며, 읽기 전용 판매자 원장 검사기도 추가합니다. 또한 이후 삭제 요청의 대상이 된 삭제 요청도 보존하며, 같은 작성자의 게시 작업과 활성 [소멸 요청](https://github.com/cameri/nostream/pull/1717)을 조율해 소멸에 따른 거부가 지속되도록 합니다. 대체 [DVM 워커](https://github.com/cameri/nostream/pull/1699)는 크기 제한이 있는 디스패치 및 복구 큐를 사용하면서 정리 작업과 자식 프로세스 종료를 기다립니다. 이와 별도로 `main` 소스는 삽입이 없는 교체 가능 쓰기에 확인 응답하기 전에 [저장된 슬롯을 확인](https://github.com/cameri/nostream/pull/1607)합니다.

### Matrix Nostr Appservice {#haven-organization-matrix-appservice-nostr}

dev에 병합된 Matrix Nostr Appservice는 노트와 답글에 이미지가 포함된 [NIP-30](/ko/topics/nip-30/) 이모지 태그를 첨부합니다. 기본값이 꺼짐이며 기존 프로필에는 관리자가 적용하는 Matrix 프로필 연결 스위치를 통해 고스트의 검증된 Nostr 이름이나 npub도 노출합니다([294792a](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/294792a7362df93e5ee76e54b53141ae20e620f1), [4251806](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/4251806439fb11aa636ab4d89e4b392b20d1b024), [72b0785](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/72b078500385d46ad753bce5450557b0c64a35ea)).

### Nostru {#i2dor-nostru}

Nostru의 GitHub Chrome ZIP [v0.1.16](https://github.com/i2dor/nostru/releases/tag/v0.1.16)(웹 스토어 제공 여부 미확인)은 DM 인용, 게시물 공유, 관련 릴레이 전반에서의 이전 프로필 및 팔로잉 복구, 선택적 관찰 전용 Silent Payments를 추가합니다. [v0.1.15](https://github.com/i2dor/nostru/releases/tag/v0.1.15)는 [NIP-46](/ko/topics/nip-46/) [휴대폰 서명](https://github.com/i2dor/nostru/commit/339e0ccccb8356996cbc6d14b00656b04091f694)을 릴레이 인증과 명시적 DM 처리로 확장했습니다(확장 프로그램 키 미보관, 잠금 전까지 메모리에 평문 유지). 그보다 앞선 릴리스에서는 NIP-84 [하이라이트](https://github.com/i2dor/nostru/releases/tag/v0.1.14)(자동 하이라이트 꺼짐)와 노출 위험이 따르는 옵트인 방식의 NIP-22 [페이지 댓글](https://github.com/i2dor/nostru/releases/tag/v0.1.10)을 추가했습니다. [v0.1.8](https://github.com/i2dor/nostru/releases/tag/v0.1.8)은 전송 시 업로드에 앞서 사진 메타데이터를 제거하며(제거가 불가능한 파일은 거부), 다중 서버 Blossom 복제를 허용했습니다. [v0.1.7](https://github.com/i2dor/nostru/releases/tag/v0.1.7)은 계정별 릴레이 설정(잽 영수증 목록 분리)을 구성하고, 가져온 계정을 게시된 릴레이 목록으로 초기화할 수 있게 했습니다. 이전 커밋에서는 로컬 계정 마이그레이션과 서명된 nostru.net 이름 해제 청구를 추가했습니다.

### nostr-double-ratchet {#irislib-nostr-double-ratchet}

[dev에 병합된](https://github.com/irislib/nostr-double-ratchet/commit/a195090d5e73c12bb5e737ff0ea243787ca7a825) 동기화 변경 사항을 통해 기기가 같은 사용자의 다른 기기에서 보낸 메시지를 복구하고, 수신되는 쓰기 작업으로부터 발신 기기 구독을 설정할 수 있습니다. 또한 동기화된 기록과 새 활동을 구분합니다.

### Nostr Emanator {#jooray-nostr-emanator}

dev에 병합된 백엔드 코드에서 nostr-emanator는 게시 API와 MCP 서버를 통해 계정의 [Blossom](/ko/topics/blossom/) 서버로 이미지와 동영상을 업로드하는 기능을 추가하고, 독립적인 다중 계정 재페어링을 지원합니다([`14c1597`](https://github.com/jooray/nostr-emanator/commit/14c1597401bdf6a72fdc2434983f64ef5158659d), [`9eb77b3`](https://github.com/jooray/nostr-emanator/commit/9eb77b31d5c9605abc97fc4a45ff1bd8abadc7fe)). 페어링 세션은 목적과 더불어 사용자와 계정에도 바인딩됩니다([`89206c5`](https://github.com/jooray/nostr-emanator/commit/89206c53202cd321efd4b69e0d69caa44e2ba565)).

### web {#kernlize-web}

main에 병합된 kernlize/web [#197](https://github.com/kernlize/web/pull/197)은 Nostr 쓰기 작업 시 기본적으로 승인 프롬프트를 띄우며, 일반 쓰기에는 창을 닫거나 계정을 전환하면 해제되는 한시적 권한을 부여합니다. 삭제와 주소 교체에는 별도 승인이 필요합니다.

### Elixir Echo {#leag1234-elixirecho}

Elixir Echo는 [기본 브랜치](https://github.com/leag1234/elixirecho/commit/503753cd5fe0593ab94d779ebdba4754349c61d0)([커밋 5e4b9b2](https://github.com/leag1234/elixirecho/commit/5e4b9b23e09d1c4dadb5be08d74ebc1715aa6f7a))에 소유자와 중재자 역할을 갖춘 정보 채널을 병합하고, 초대 링크와 공개 디렉터리 및 검색 업데이트를 추가했습니다. 이 브랜치에서는 연결된 개인 기기가 Elixir Echo의 비공개 Nostr 릴레이 채널을 통해 채팅과 채널의 고정 및 보관 상태를 동기화하며, 재시작 후에도 [채널 보관 상태가 유지됩니다](https://github.com/leag1234/elixirecho/commit/8d0c9918bd8dd511edd922246c6766f4228d0216). main 브랜치의 추가 커밋([커밋 0a62472](https://github.com/leag1234/elixirecho/commit/0a624722f0292474907ff69de0c286e95f20fd44), [커밋 51435f8](https://github.com/leag1234/elixirecho/commit/51435f8936a6c26031b858bf7fe4fc9c586693f4), [커밋 44b7dd4](https://github.com/leag1234/elixirecho/commit/44b7dd4dab6877631b9892983686bb8ae1a80c88))은 안정성 업데이트를 더했습니다. 새로 연결된 기기는 보낸 메시지가 수신 측을 깨울 수 있도록 대화의 푸시 대상을 전달받으며, Echo는 Android에서 앱이 재개될 때 오래된 릴레이 소켓을 점검해 교체합니다. 대화별 저장소는 이전의 읽기 가능한 사본을 보존하고 이후 메시지는 릴레이에서 다시 채워 넣을 수 있지만, 배포와 릴리스 여부는 확인되지 않았습니다.

### Nostra Desktop {#lontivero-nostra}

미출시 `master` 브랜치는 북마크, 릴레이 재연결, [NIP-17](/ko/topics/nip-17/) DM([NIP-42](/ko/topics/nip-42/) 인증 지원), [팔로우한 아티클](https://github.com/lontivero/Nostra/pull/81)([NIP-23](/ko/topics/nip-23/))을 추가합니다. 릴레이에 따라 달라지는 [아웃박스 라우팅 상호작용 수](https://github.com/lontivero/Nostra/pull/95)를 추적하고, 대상 이벤트를 가져오지 않아도 [유효한 내장 이벤트 리포스트](https://github.com/lontivero/Nostra/pull/93)를 렌더링합니다. 이 미출시 브랜치는 [실시간 릴레이 트래픽 패널](https://github.com/lontivero/Nostra/pull/96), 편집할 수 있지만 클라이언트 간 공용 형식은 없는 [로컬 CEL 스팸 규칙](https://github.com/lontivero/Nostra/pull/97), 그리고 피드, 스레드, 작성자, 사이드바 페이지를 위한 [드래그로 순서를 바꿀 수 있는 병렬 컬럼](https://github.com/lontivero/Nostra/pull/99)도 함께 추가합니다. 새 공개 이벤트에는 기본적으로 [NIP-89 클라이언트 태그](https://github.com/lontivero/Nostra/pull/100)가 포함되며, 계정별로 비활성화할 수 있고 DM과 릴레이 인증은 제외됩니다.

### White Noise Android {#marmot-protocol-whitenoise-android}

White Noise Android의 [빌드 33 병합](https://github.com/marmot-protocol/whitenoise-android/pull/6513)은 선별된 `develop` 코드를 `master`에서의 개발 작업으로 가져왔으며, 아직 `develop`에는 통합되지 않았습니다(공개 릴리스 미확인). 이 병합은 [Blossom](/ko/topics/blossom/) 백업과 복구 단어 복원을 제거하고(업로드는 유지), 일괄 멤버 제거와 진행 중인 투표 수정 기능을 추가합니다. 미출시 `develop` [병합](https://github.com/marmot-protocol/whitenoise-android/pull/6466)은 Orbot/Tor/SOCKS5 라우팅(Firebase 푸시는 라우팅을 우회할 수 있음), 로컬 수신자 입력, 릴레이 복구 미리보기, 모바일 데이터 설정으로 제어되는 [수신 시점 미디어 다운로드](https://github.com/marmot-protocol/whitenoise-android/pull/6584), [활발한 그룹 따라잡기](https://github.com/marmot-protocol/whitenoise-android/pull/6568) 재시도, 그리고 새로 연결된 휴대폰을 위한 [백그라운드 유지 관리](https://github.com/marmot-protocol/whitenoise-android/pull/6566)를 추가합니다. HTML은 스크립트, 네트워크, 파일 접근이나 외부 열기 및 전달 없이 [정제된 인앱 텍스트](https://github.com/marmot-protocol/whitenoise-android/pull/6547)로 열립니다. [Marmot 에이전트 설정](https://github.com/marmot-protocol/whitenoise-android/pull/6550)에는 상시 가동되는 Linux 또는 Apple silicon 호스트가 필요합니다. 열려 있는 [PR #6603](https://github.com/marmot-protocol/whitenoise-android/pull/6603)은 계정이나 서명기 설정 전에 선택적 디렉터리 릴레이를 표시하고 제한하는 변경을 제안하며, 이로 인해 레코드가 누락될 위험이 있습니다. 미병합 [PR #6592](https://github.com/marmot-protocol/whitenoise-android/pull/6592)는 공유 채팅 에이전트가 자체 보고한 권한, 전체 키 비교, 그리고 권한을 변경하지 않으며 동기화되지 않는 로컬 본인 에이전트 표시를 담은 AI 에이전트 설정을 제안합니다.

### White Noise macOS {#marmot-protocol-whitenoise-mac}

미출시 `develop`(설치된 버전 미확인)에서 White Noise macOS는 비공개 대화용 [소리 내어 읽기](https://github.com/marmot-protocol/whitenoise-mac/pull/1579) 접근성 기능, 차단 모드에서의 수신 미디어 자동 처리 억제, Touch ID 또는 Mac 암호 기반 앱 잠금, 프로필 간 사라지는 메시지 정리, 그리고 로컬 [Marmot](/ko/topics/marmot/) 채팅 교체 상태 업데이트를 병합했습니다([#1431](https://github.com/marmot-protocol/whitenoise-mac/pull/1431), [#1428](https://github.com/marmot-protocol/whitenoise-mac/pull/1428), [#1469](https://github.com/marmot-protocol/whitenoise-mac/pull/1469), [#1464](https://github.com/marmot-protocol/whitenoise-mac/pull/1464), [#1525](https://github.com/marmot-protocol/whitenoise-mac/pull/1525)). 열려 있는 제안들은 새 채팅, 새 그룹, 멤버 추가에서 입력이나 붙여넣기 중이 아니라 명시적으로 요청할 때만 베어 도메인 및 `name@domain` NIP-05 조회를 실행하도록 하고([#1576](https://github.com/marmot-protocol/whitenoise-mac/pull/1576)), 시간 제한 음소거 이후에도 유지되는 채팅별 '모든 메시지' 또는 '직접 멘션만' 모드를 추가하는 내용을 담고 있습니다([#1575](https://github.com/marmot-protocol/whitenoise-mac/pull/1575)).

### Agora 그룹 클라이언트 {#maxgfr-agora}

Agora 그룹 클라이언트 프로토타입(Agora Spot과는 별개)은 Nostr 릴레이 연결이 복구되면 그룹과 보증은 물론 가입 승인까지 게시하는 오프라인 대기열과, 두 번째 기기를 위해 선택한 저장소에 보관하는 옵트인 암호화 그룹 백업을 기본 브랜치에 병합했습니다(PR [#47](https://github.com/maxgfr/agora/pull/47), [#48](https://github.com/maxgfr/agora/pull/48)).

### NostrPC {#mnpezz-nostrpc}

NostrPC는 [dev에 병합된](https://github.com/Mnpezz/NostrPC/commit/13a3e38b455c6e0236a98edd8c4c13e43e69b8a0) 변경 사항으로 저장된 벙커 재연결을 지원하는 [NIP-46](/ko/topics/nip-46/) 및 QR 원격 로그인과, 암호화 저장소와 분리된 공개 PC URL을 갖춘 명시적 공개 드라이브 및 폴더 모드를 추가합니다([`359cc05`](https://github.com/Mnpezz/NostrPC/commit/359cc05f116aa1bb3249ff92820cdf4ad709a8a3), [`404ded2`](https://github.com/Mnpezz/NostrPC/commit/404ded20d024dbde325d582ea3df62aae199c305)).

### nostr-push-server {#nogringo-nostr-push-server}

[dev에 병합된](https://github.com/nogringo/nostr-push-server/commit/76e79e054b3e6810f3db8368c47c1548691339cb) 변경 사항은 구독 앱이 기기 키를 제공하면 푸시 알림을 암호화하며, 키가 없는 기존 구독은 이전 동작을 그대로 유지합니다.

### Bitchat {#permissionlesstech-bitchat}

미출시 `main`의 [보안 강화](https://github.com/permissionlesstech/bitchat/pull/3097)는 스텔스 모드의 자동 위치 표시를 숨기고 위치 동작을 전체 서명 신원에 결합하며, 기프트랩 발행용과 수신함용 Tor 회로를 분리하고 DM의 기본 릴레이를 번들 Tor 릴레이로 설정한다. 스텔스 모드에서는 Tor [지오해시 구독](https://github.com/permissionlesstech/bitchat/pull/3122)이 중단되지만 명시적 채널은 그대로 유지된다. [차단](https://github.com/permissionlesstech/bitchat/pull/2756) 시 대기열의 DM을 삭제하고 읽음 확인을 억제하며, 이미 전송 중인 메시지는 재시도하지 않는다. [브리징 중단](https://github.com/permissionlesstech/bitchat/pull/3107)은 퍼블릭 메시에서 Nostr로 향하는 대기열을 비운다. [그룹 자동 미디어 및 Nostr 시작](https://github.com/permissionlesstech/bitchat/pull/2979)에는 초대 발신자 인증이 필요하고 기존 그룹은 수동으로 유지되며, iPad에는 [네이티브 분할 보기와 키보드 단축키](https://github.com/permissionlesstech/bitchat/pull/3129)가 추가된다.

### Grimoire {#purrgrammer-grimoire}

Grimoire의 `main`에서는 각각 구분된 Scruple P2P 주문 및 영수증 이벤트 카드와 함께 리뷰 카드, 읽기 쉬운 kind 10022 초안 팁 설정 카드를 추가한다([#548](https://github.com/purrgrammer/grimoire/pull/548), [#549](https://github.com/purrgrammer/grimoire/pull/549), [#550](https://github.com/purrgrammer/grimoire/pull/550)).

### Scruple Talk {#scruple-money-scruple-talk}

`main`에 병합된 변경에서 Scruple Talk는 포럼 게시물의 보호된 팁을 위한 포럼 서버 지원을 추가하고, 포럼 코드베이스에서 메인넷 eCash 입장을 활성화한다([#18](https://github.com/scruple-money/scruple-talk/pull/18), [#19](https://github.com/scruple-money/scruple-talk/pull/19)). 두 변경 사항 모두 병합된 `main` 소스에 해당하며 실제 라이브 배포는 확인되지 않았다.

### @twig 앱 {#tami1a84-message}

@twig Message PR [#28](https://github.com/tami1A84/message/pull/28)은 알 수 없는 상대의 자동 NIP-05 검증 조회와 커스텀 이모지 이미지 불러오기를 연락처에 추가하거나 답장할 때까지 미루며, 사용자 본인의 신원과 기존 연락처에 대해서는 이를 계속 활성화한다. `main`에서는 네 개의 @twig 저장소가 숨겨진 [NIP-07](/ko/topics/nip-07/) 또는 [NIP-46](/ko/topics/nip-46/) 최초 로그인 옵션과 릴레이 기반 kind-10000 차단 목록을 추가한다. 이 가운데 [Message](https://github.com/tami1A84/message/pull/18)는 차단 목록을 발행하고 소비하며, [Calendar](https://github.com/tami1A84/calendar/pull/16)와 [Invitation](https://github.com/tami1A84/invitation/pull/16)은 요청을 필터링하고 [Emoji](https://github.com/tami1A84/emoji/pull/12)는 탐색 결과를 필터링한다. [Twig Post](https://github.com/tami1A84/post/pull/96)는 `main`의 시작 시 14일치 조회를 릴레이별 증분 팔로우 피드 이어받기로 대체해, 마지막 커서 구간을 겹쳐 조회하고 저장된 이벤트 종료 이후에만 커서를 전진시킨다.

### @twig Invitation {#tami1a84-invitation}

@twig Invitation은 주최자가 [NIP-88](/ko/topics/nip-88/) 투표를 첨부할 수 있는 소스 변경을 병합했다([#7](https://github.com/tami1A84/invitation/pull/7)). 이 투표 변경 사항은 소스 테스트로만 검증되었다. 배포된 빌드가 확인되지 않은 별도의 main 병합에서 PR [#23](https://github.com/tami1A84/invitation/pull/23)은 [Calendar #25](https://github.com/tami1A84/calendar/pull/25)와 동일한 저장된 이벤트 종료 기준 커서 전진 및 이틀 중첩 방식을 채택해, 초대, RSVP, 삭제에 각각 별도의 릴레이·쿼리 커서를 적용한다.

### @twig Photo {#tami1a84-photo}

미출시 `main`에서 Photo의 새 링크 열람형 공유 앨범 항목은 Invitation과 호환되는 공개 Nostr 이벤트를 사용하되 추가는 멤버로 제한하며, 기존 암호화 앨범은 비공개로 유지한다([#15](https://github.com/tami1A84/photo/pull/15)). [Invitation #17](https://github.com/tami1A84/invitation/pull/17)은 주최자와 자격이 있는 응답자에게 해당 앨범을 Photo에서 표시한다. 목록에 있는 호스트를 사용할 수 없으면 업로드 시 기본 [Blossom](/ko/topics/blossom/) 호스트를 사용한다([#21](https://github.com/tami1A84/photo/pull/21), [#23](https://github.com/tami1A84/photo/pull/23), [#26](https://github.com/tami1A84/photo/pull/26), [#28](https://github.com/tami1A84/photo/pull/28)). 앨범 및 라이브러리 리더는 증분 읽기를 위해 릴레이별 저장된 이벤트 종료 커서를 추적하고 삭제를 반영한다([#30](https://github.com/tami1A84/photo/pull/30)).

### @twig Post {#tami1a84-post}

main 브랜치에서 @twig Post는 kind 30023 아티클의 작성, 미리보기, 발행 및 다른 태그를 유지하는 편집 기능과 함께 전송 전 내장 촬영 메타데이터를 제거하는 동영상 업로드를 추가한다([#93](https://github.com/tami1A84/post/pull/93), [#94](https://github.com/tami1A84/post/pull/94), [#95](https://github.com/tami1A84/post/pull/95), [#75](https://github.com/tami1A84/post/pull/75), [#81](https://github.com/tami1A84/post/pull/81)). 한 main 병합은 #96의 릴레이별 읽기 커서와는 별개로 개별 읽기 필터를 릴레이당 하나의 WebSocket으로 풀링하며, 요청을 대기열에 넣고 릴레이가 구독을 거부하면 백오프한다([#97](https://github.com/tami1A84/post/pull/97)). 유지관리자가 단위 테스트와 시뮬레이션 릴레이만으로 수행한 팔로우 200명·릴레이 15개 환경 실행에서 풀링은 연결 열기 횟수를 재연결 시 32회에서 15회로, 신규 연결 시 34회에서 15회로 줄였다. 또 다른 main 병합은 제시된 잽 인보이스 금액을 확인하고 결제 상태가 불확실할 때 즉시 재시도하지 않도록 처리한다([#98](https://github.com/tami1A84/post/pull/98)).

### @twig Relay {#tami1a84-relay}

@twig Relay는 서명된 공개 이벤트를 로컬에 JSONL 형식으로 백업하고 릴레이 목록을 변경하기 전에 새 릴레이로 선택적으로 재발행하는 소스 업데이트를 병합했다. 또한 통합 아카이브 탐색 기능을 삭제 요청까지 확장하고 보조 벙커나 브라우저 확장 프로그램 로그인을 추가한다([#22](https://github.com/tami1A84/relay/pull/22), [#26](https://github.com/tami1A84/relay/pull/26), [#30](https://github.com/tami1A84/relay/pull/30)).

### Nostr Spring Boot Starter {#theborakompanioni-nostr-spring-boot-starter}

태그되지 않은 `devel` 브랜치 작업은 PostgreSQL 프로세스 간 실시간 전달을 지원하는 설정 가능한 SQLite·PostgreSQL 이벤트 저장소를 추가한다. 이와 함께 예제 릴레이 및 허용 목록용 [NIP-62](/ko/topics/nip-62/) 소멸 요청 처리([#275](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/275))도 포함하며, 활성화하면 [처리된 이벤트의 구독자 전달을 건너뛴다](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/ecea25ceb00cd4958a219e778ed79fc2d94a85e0). 결정, 발행, 사용자 정의 명령, 읽기를 지원하는 실험적 [릴레이 플러그인 API](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/284), 예제 릴레이 [속도 제한](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/286), 플러그인이 식별할 수 있는 옵트인 [운영자 전용 루프백 커넥터](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/5983414d5483213e71cb924a6ffe12a2090529e3)도 제공한다. 데이터베이스를 백엔드로 사용할 때 옵트인 공개키 허용·차단 플러그인은 인메모리 새로고침 없이 [프로세스 간 변경 사항을 적용](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/f8855b4499ad6579fb9aa27f53ebef6c95046f92)하지만, 테이블 마이그레이션 시 기존 허용 목록 항목을 다시 추가해야 한다. 릴레이는 Spring 컨텍스트 경로 아래에서 [NIP-11 메타데이터를 제공](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/82126c00b2c5b175e5e2e15b2bd3a9ecb87aba76)하며, 릴레이 AUTH는 이후 애플리케이션 리스너가 실패하더라도 [단일 NIP-42 성공 응답을 유지한다](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/fcfe7b76254df949e19d172c199a5b3323dad03a).

### Safebox Acorn {#trbouma-safebox-acorn}

[dev에 병합된](https://github.com/trbouma/safebox-acorn/commit/5fe862eda9358ad10f40e9c416ed241407a2fccd) 변경 사항([`64ae210`](https://github.com/trbouma/safebox-acorn/commit/64ae2103056b9d8fd27f1924c6a0786644c0a004))을 통해 Safebox Acorn은 인덱스를 갱신하기 전에 독립형 애플리케이션 레코드를 검증하고 이전 스냅샷에서의 마이그레이션을 지원합니다. 저장이 중단되더라도 마지막 정상 버전은 유지됩니다. 기본 main 브랜치에서는 [미배포 커밋](https://github.com/trbouma/safebox-acorn/commit/daf0c06b87110f2b41886683835450e674f21315)이 결제 후 조건에 맞는 Clear 레코드를 통합하면서도 sat 잔액과 고객 거스름돈을 보존합니다. 이 커밋은 암호화된 릴레이 기반 체크포인트를 기록하고 기존 레코드를 폐기하기 전에 대체 레코드를 검증합니다.

### BitBlik {#bit-blik-bitblik}

[dev에 병합된](https://github.com/bit-blik/bitblik/commit/60ee49e2f35f262db8cf11407dffbf906f6cef26) 변경 사항으로 분쟁 및 입금 채팅은 [NIP-17](/ko/topics/nip-17/) 타임스탬프 오프셋에 대비해 더 이전 시점까지 조회하고 수동 새로고침 시 릴레이에 질의합니다. 또한 dev 브랜치는 메이커 환불이 이루어질 때까지 분쟁 중인 오퍼에 계속 접근할 수 있게 유지하며 Nostr 빌드 게시 도구를 추가합니다([`08bc8b9`](https://github.com/bit-blik/bitblik/commit/08bc8b938eb6bf0652a4e59742a564bd8ce9f518), [`bfe13bf`](https://github.com/bit-blik/bitblik/commit/bfe13bf54ca98f5d04a3a4b484c6dbdd812c7640), [`16ed2a7`](https://github.com/bit-blik/bitblik/commit/16ed2a79f421c5043540d2f77c9b9efe1bb86add)). 이와 별도로 BitBlik은 서명된 Linux x86_64 코디네이터 및 대시보드 릴리스 네 건을 공개했습니다. [0.14.1](https://njump.me/nevent1qqsyxpl267nml29ltdwg3c7ht9uql2t3jc536e0zjyy4npthajhwd0spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq9v09hs)과 [0.14.2](https://njump.me/nevent1qqs0gm56ruu5g4v79hxhdarg9ctdwgfmakad5tyugka36l34qhhqhwspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq640z94)는 공지된 릴레이 목록을 변경하지 않고 코디네이터와 NWC 릴레이 도달성 폴백을 추가합니다. [0.14.3](https://njump.me/nevent1qqswfl6plme4k6c0uy0nh4c4ecc6h84pw7cynse3xf6znmym28atn8spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq2xadnh)은 지연된 BOLT12 지급을 대조해 정산하고 멈춘 오퍼를 재개하며, [0.14.4](https://njump.me/nevent1qqs0dthv0x5kdqsx8aaag28yp3ynvhg20ps4n4tv7y0e8xhy2ksdyhspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtquya97f)는 지원 지갑이 BOLT11 수수료 상한을 열려 있는 NIP-47 수수료 상한 확장으로 적용하도록 요청합니다. 수수료 상한 적용에는 지갑 지원이 필요합니다.

### Buzz {#block-buzz}

Buzz는 GitHub Release 없이 [relay-v0.5.0](https://github.com/block/buzz/tree/relay-v0.5.0) 태그를 생성했지만, [Compose/Helm 기본 설정](https://github.com/block/buzz/pull/10695)을 통해 게시된 GHCR 릴레이 이미지가 확인됩니다(호스팅 게이트웨이와 프로덕션 배포는 미확인). [릴리스 이력](https://github.com/block/buzz/pull/10694)은 Compose는 테스트되었으나 Helm은 미테스트 상태이며, 0.3.0에서의 업그레이드는 먼저 0.4.0을 거쳐야 하고, 한 번이라도 0.3.0 미만이었던 저장소에는 업그레이드 전 정리가 필요하다고 밝힙니다. 이 태그는 OpenSearch Serverless를 제거하고, [HTTP 검색](https://github.com/block/buzz/pull/10682)이 접근할 수 없는 결과를 건너뛰어 페이징하도록 하며, 기한이 제한된 ID 공급자 재시도와 함께 [삭제 계획](https://github.com/block/buzz/pull/10577)을 배포 전체로 확장합니다. 또한 소스로만 제공되는 NIP-98 [운영자 CLI](https://github.com/block/buzz/pull/10684), 마지막 소유자 이전을 지원하는 소유자 역할 기반 [에이전트 제거](https://github.com/block/buzz/pull/10561), 웹훅 [`p` 태그와 스레드 키](https://github.com/block/buzz/pull/10467), 그리고 콜드 바인딩 시 조건에 맞는 목록 등재 채널을 위한 [인증된 인덱스 이름 조회](https://github.com/block/buzz/pull/10675)를 추가합니다(구버전 릴레이에서는 재시도가 필요할 수 있음). NIP-98 [서명된 본인 역할 조회](https://github.com/block/buzz/pull/10671) (NIP-SR)는 권한을 부여하거나 스태프 목록을 열거하지 않고 호출자의 kind 39012 스태프 역할을 반환합니다. 함께 제공되는 [Buzz App v1.0.24-preview.5](https://github.com/block/buzz-app/releases/tag/v1.0.24-preview.5)는 프리릴리스입니다. 이와 별도로 `main`에서는 옵트인 웹훅에서 [해석된 채널을 고정하고](https://github.com/block/buzz/pull/10630), [그룹 DM 스레드 답글의 읽지 않은 상태를 추적하며](https://github.com/block/buzz/pull/10648), 에이전트가 중계한 게시물에서 [소유자의 읽기 위치를 유지하고](https://github.com/block/buzz/pull/10655), 멤버 알림에 앞서 [그룹 탐색 정보를 게시합니다](https://github.com/block/buzz/pull/10649). 한편 `fix/put-user-discovery-before-notice`에서 진행 중인 개발 작업은 아직 `main`에 통합되지 않았으며, [각 알림이 이후 참여보다 먼저 오도록 정렬합니다](https://github.com/block/buzz/pull/10659).

### ContextVM SDK {#contextvm-sdk}

[ContextVM](/ko/topics/contextvm/) SDK는 수신 요청이 인가된 발신자로부터 왔는지 검증하고 응답이 예상된 수신자를 대상으로 하는지 확인하는 소스 업데이트를 Nostr 전송 계층에 병합했습니다([#137](https://github.com/ContextVM/sdk/pull/137), [#138](https://github.com/ContextVM/sdk/pull/138)).

### Swarm {#hivetalk-swarm}

main 브랜치에 병합된 서버 변경 사항([#96](https://github.com/HiveTalk/swarm/pull/96), [#103](https://github.com/HiveTalk/swarm/pull/103))은 업로드 지원을 공지하고 업로드 경로 전반의 권한 검사를 일관되게 맞춥니다. 또한 현행 base64url 인코딩과 레거시 인코딩을 모두 수용합니다.

### Iris Chat {#irislib-iris-chat-rs}

[dev에 병합된](https://github.com/irislib/iris-chat-rs/commit/9ad219a8ba58321b612bbe9cbfecdb3926179666) 프로토콜 엔진 소스에서는 본인 기기 전송이 도달할 수 없는 수신처를 위해 대기열에 쌓지 않고 한 기기만 대상으로 이루어지며, 승인되지 않은 자매 기기는 더 이상 해당 동기화 응답을 받을 필요가 없습니다.

### White Noise iOS {#marmot-protocol-whitenoise-ios}

White Noise iOS는 설정 화면에 릴레이 도달성 및 정보 경고를 복구 제안과 함께 표시하는 소스 업데이트를 병합했습니다. 이 업데이트는 보존 여부 보장 없이 관련 릴레이에 KeyPackage 삭제 요청을 전송하고, 캐시 정리 시 모두에게서 삭제된 메시지를 제거합니다([#1640](https://github.com/marmot-protocol/whitenoise-ios/pull/1640), [#1698](https://github.com/marmot-protocol/whitenoise-ios/pull/1698), [#1692](https://github.com/marmot-protocol/whitenoise-ios/pull/1692)). 열려 있는 제안 [#1800](https://github.com/marmot-protocol/whitenoise-ios/pull/1800)은 채팅에 공유된 공개 Nostr 노트와 아티클을 해석하고, 원격 이미지가 사용자의 명시적 동의를 기다리는 인라인 리더에서 네이티브 미리보기 카드를 여는 방안을 담고 있습니다.

### MiniPod {#minipodnet-minipod}

클립 앱 MiniPod의 dev 브랜치에 병합된 소스는 Android와 iOS는 물론 웹 전반에서 비공개 메시지 업데이트와 함께 [기기에 로그인된 모든 Nostr 계정에 대한 알림](https://github.com/MiniPodNet/MiniPod/commit/4f8dd9e049eaf9eedb91a86ab5250724bcd37a9e)을 활성화합니다. 여기에는 나만 보기 클립과 자신의 비공개 클립 삭제 기능도 포함됩니다([커밋 47a9679](https://github.com/MiniPodNet/MiniPod/commit/47a9679c08c13e6f3dd27d396fe77edc96779c79)).

### Mostro {#mostrop2p-mostro}

메이커 본드를 활성화한 Mostro 운영자는 [main에 병합된 변경 사항](https://github.com/MostroP2P/mostro/pull/1198)을 통해 메이커가 신원을 교체해도 본드 연결을 유지합니다. 이와 별개로 [열려 있는 시작 점검 풀 리퀘스트](https://github.com/MostroP2P/mostro/pull/1217)는 루프백이 아닌 주소에서 관리자 RPC를 활성화할 때 설정된 토큰을 요구하도록 제안합니다. 로컬 루프백과 비활성화된 RPC는 계속 지원됩니다.

### nostr-tools {#nbd-wtf-nostr-tools}

패키지 배포와 클라이언트 적용 여부가 확인되지 않은 `master`의 병합 사항에서 [PR #619](https://github.com/nbd-wtf/nostr-tools/pull/619)는 [NIP-29](/ko/topics/nip-29/) 그룹 메타데이터 구독이 요청을 전송하도록 수정하며, [PR #620](https://github.com/nbd-wtf/nostr-tools/pull/620)은 릴레이 정보 조회 시 앱이 제공한 `fetch` 사용이 반영되도록 합니다. 별도의 변경 사항은 [주소 식별자의 콜론을 보존](https://github.com/nbd-wtf/nostr-tools/pull/621)하고 [병합된 필터에서 호환되는 검색어를 유지](https://github.com/nbd-wtf/nostr-tools/pull/623)하며, [PR #625](https://github.com/nbd-wtf/nostr-tools/pull/625)는 기존 [NIP-40](/ko/topics/nip-40/), [NIP-47](/ko/topics/nip-47/), [NIP-55](/ko/topics/nip-55/), [NIP-77](/ko/topics/nip-77/) 모듈의 내보내기 경로를 선언합니다. 다른 `master` 병합 사항은 릴레이 전환 이후에도 [대기 중인 NIP-46 서명](https://github.com/nbd-wtf/nostr-tools/pull/627)이 완료되도록 하며, 공유 연결을 끊지 않고 여러 릴레이에 걸친 [중단된 풀 구독을 닫습니다](https://github.com/nbd-wtf/nostr-tools/pull/628). 열려 있는 [PR #630](https://github.com/nbd-wtf/nostr-tools/pull/630)은 릴레이 구독이 닫힐 때 남아 있는 저장 이벤트 완료 타이머를 해제해 종료 후 타이머가 실행되는 문제를 막고, 서명이 지연된 뒤에도 NIP-42 AUTH 재시도가 유지되도록 합니다. [회귀 테스트 두 건](https://github.com/nbd-wtf/nostr-tools/pull/630/files)이 양쪽 분기를 모두 검증하지만, 전혀 응답하지 않는 서명자의 경우에는 여전히 호출 측에서 명시적으로 취소해야 할 수 있습니다.

### Nostr Mail Client {#nogringo-nostr-mail-client}

미출시 `main`(실서비스 배포 여부 미확인)에서 Nostr Mail Client는 신규 계정을 대상으로 설정 추천 항목과 [게시 기본값을 분리](https://github.com/nogringo/nostr-mail-client/commit/636cbaee18c81c49a3f7742cb57e5547d4989607)합니다. 각 계정은 공개 릴레이, DM 릴레이, [Blossom](/ko/topics/blossom/) 목록마다 기본 서버 세 곳을 배정받습니다. 기존 계정의 경우 시작 시 [목록 재전송](https://github.com/nogringo/nostr-mail-client/commit/42728fe24e6e9800e5e8d6b9a271e4dc6d774457)이 동작해, 서명된 상태로 캐시된 DM·비공개 릴레이 목록과 Blossom 목록 중 아웃박스 릴레이에 누락된 항목을 다시 게시합니다. 커밋 [9f03316](https://github.com/nogringo/nostr-mail-client/commit/9f03316e2b24bb941137a55f418efff3471dec66)과 [f0c7158](https://github.com/nogringo/nostr-mail-client/commit/f0c71583a0160663ddb793c8f97f95287fee0bd8)은 불러올 수 없는 프로필 사진의 경우 다른 Blossom 서버로 폴백합니다.

### Keep {#privkeyio-keep-android}

Android 소스는 연결 해제 시 서명 정책을 초기화하고, [승인 철회 후 권한 및 신뢰 복원을 차단](https://github.com/privkeyio/keep-android/pull/715)하는 동작을 `main`에 적용하며, 읽을 수 있는 [마이그레이션된 사본](https://github.com/privkeyio/keep-android/pull/712)이 일치할 때까지 기존 공유분을 유지합니다. 병합된 `main`에서는 [NIP-46 벙커 URL당 하나의 앱을 페어링](https://github.com/privkeyio/keep-android/pull/720)하며(영향을 받는 앱은 개별적으로 페어링), 활성 계정의 [권한 및 신뢰 바인딩](https://github.com/privkeyio/keep-android/pull/716)을 추가해 소유권이 누락되었거나 일치하지 않으면 거부합니다. 백그라운드 [앱/유형 알림](https://github.com/privkeyio/keep-android/pull/721)은 페이로드를 그대로 유지한 채 콘텐츠를 생략하고, [단일 요청 승인](https://github.com/privkeyio/keep-android/pull/723)에서는 kind와 콘텐츠, 수신자를 복원합니다.

### MyEditor {#rinbal-my-editor}

[MyEditor](https://github.com/rinbal/my_editor/pull/78)의 `dev` 개발 작업(아직 `main`에 통합되지 않음)에서는 클라이언트가 로컬 텍스트를 비공개 또는 공개 게시 상태로 표시하며, Markdown과 암호화된 초안에 게시 식별 정보를 담아 새 기기에서 릴레이 일치 항목이 없어도 교체 경고가 작동하도록 합니다([#74](https://github.com/rinbal/my_editor/pull/74)).

### rust-nostr {#rust-nostr-nostr}

미출시 rust-nostr `master` 소스는 동기화 조정이 멈춘 동안 [새 릴레이와 요청의 차단을 해제](https://github.com/nostrdevkit/nostr/pull/1555)하고, 초기 설정 중 패닉이 발생한 뒤 [릴레이를 종료 상태로 표시](https://github.com/nostrdevkit/nostr/pull/1552)하며, 디코딩은 바꾸지 않은 채 [NIP-19](/ko/topics/nip-19/) TLV를 [유형 오름차순으로 정렬](https://github.com/nostrdevkit/nostr/pull/1554)합니다. LMDB, SQLite, 인메모리 백엔드는 NIP-62 vanish 이후 해당 키로 향하는 [기프트 랩을 거부](https://github.com/nostrdevkit/nostr/pull/1559)하며 재제출도 차단합니다. 같은 미출시 소스에 병합된 상호운용성 업데이트는 NIP-A3 결제 대상 노드 URI 문법과 파싱을 [#1562](https://github.com/nostrdevkit/nostr/pull/1562)에서 추가하고(SDK 내 결제 흐름은 미포함), NIP-47 NWC `UNSUPPORTED_ENCRYPTION`에 대한 처리를 [#1561](https://github.com/nostrdevkit/nostr/pull/1561)에 반영하며, NIP-53과 NIP-60의 경계 사례를 [#1560](https://github.com/nostrdevkit/nostr/pull/1560)에서 다룹니다. 추가 맥락은 [#1467](https://github.com/nostrdevkit/nostr/pull/1467)에 담겨 있습니다.

### Nostr.watch {#sandwichfarm-nostr-watch}

Nostr.watch는 NIP와 국가 필터를 갖춘 통합 웹사이트 검색 기능을 소스에 병합했습니다. 이 검색은 소프트웨어뿐 아니라 릴레이 주소와 운영자까지 포괄합니다. 상태 API 역시 알 수 없는 짧은 네트워크 이름을 보고서 누락 없이 받아들이며, 읽기 전용 Napplet은 Live 릴레이 시각화를 셸로 가져옵니다([#1095](https://github.com/sandwichfarm/nostr-watch/pull/1095), [#1093](https://github.com/sandwichfarm/nostr-watch/pull/1093), [#1091](https://github.com/sandwichfarm/nostr-watch/pull/1091)).

### Shopstr {#shopstr-eng-shopstr}

[병합된 소스](https://github.com/shopstr-eng/shopstr/pull/1095)는 새 등록 상품에 고유 주소를 부여하고 수정과 재시도 과정에서도 ID와 알 수 없는 태그를 보존합니다. 또한 릴레이에 사본이 남아 있더라도 피드 삭제를 반영하며, 서명된 읽기 전용 또는 쓰기 전용 릴레이 목록을 유지합니다. `main`에서는 결제, 장바구니, MCP 가격 책정이 기존 수량 폴백과 함께 [Gamma/NIP-99 재고를 강제 적용](https://github.com/shopstr-eng/shopstr/pull/1142)해 품절 시 결제 가능한 견적을 차단합니다. 한편 [My Listings](https://github.com/shopstr-eng/shopstr/pull/1096)에는 마켓플레이스 필터로 걸러진 항목도 포함되어 수정하거나 삭제할 수 있습니다.

### @twig Calendar {#tami1a84-calendar}

`main`(메인테이너 소스 테스트 기준, 실서비스 배포 여부 미확인)에서 @twig Calendar PR [#26](https://github.com/tami1A84/calendar/pull/26)은 구독 쿼리를 승인된 공개 릴레이로 제한합니다. 일반적인 16개 릴레이 상한 아래에서 URL 이벤트 주소의 승인된 릴레이 힌트를 최대 세 개까지 수용하므로, 제외된 릴레이에만 존재하는 이벤트는 누락될 수 있습니다. [Invitation #23](https://github.com/tami1A84/invitation/pull/23)과 함께 PR [#25](https://github.com/tami1A84/calendar/pull/25)는 저장된 이벤트 종료 시점에만 분리된 릴레이/쿼리 커서를 전진시키며, 늦게 도착하는 과거 이벤트를 위해 이틀간의 중첩 구간과 주기적인 전체 새로고침을 사용합니다. Calendar는 MP4/MOV 위치 메타데이터를 [Blossom](/ko/topics/blossom/) 및 릴레이 기반 공유에 앞서 제거하며, PR [#20](https://github.com/tami1A84/calendar/pull/20)은 메타데이터 제거가 지원되지 않거나 실패할 때 원본이 올라가지 않도록 업로드를 거부하는 동작을 설명합니다.

### Snort {#v0l-snort}

main에서 Snort는 아직 읽지 않은 게시된 목록을 덮어쓰지 않고 편집 중에도 다른 릴레이를 유지합니다([41e3f88](https://github.com/v0l/snort/commit/41e3f88d56cf2f2ff184a127a17b131c0e4351de), [97ccb35](https://github.com/v0l/snort/commit/97ccb356364e297d74a2bfb2247e098993778d69), [3f3f63b](https://github.com/v0l/snort/commit/3f3f63b48d8fe0afc8786b9c64ccb65c335fa30f)). 이 커밋들은 유효하지 않은 기프트 랩이 채팅 목록에 도달하기 전에 걸러내기도 합니다. [04d5ffc](https://github.com/v0l/snort/commit/04d5ffc03772ab52f871b8af864d58d39ca1ed88)에서 Snort는 재시작 후 외부 기프트 랩 타임스탬프가 더 오래된 암호화 메시지를 따라잡으며, 이는 main의 소스와 회귀 테스트 커버리지로 확인됩니다. 네 커밋 모두 snort-prod 프로덕션 브랜치에는 포함되지 않은 상태이며, v0.5.7은 소스 변경 로그상의 표기일 뿐입니다.

### DTAN {#v0l-dtan-server}

기존 [DTAN 소스](https://github.com/v0l/dtan-server/commit/fa16e22c89476f84404e6bdbf4cebdd7d63ae01d)는 Nostr 토렌트 메타데이터 동기화를 업데이트해 Negentropy 사용 여부와 관계없이 누락 구간을 페이지 단위로 따라잡고 릴레이 제한 시 백오프하도록 합니다. 태그된 릴리스나 인스턴스 배포는 확인되지 않았습니다.

### kili {#jodobear-kili}

[#55](https://github.com/jodobear/kili/pull/55)에서 master에 병합된 변경 사항은 소켓을 전혀 열지 않고도 공개 nevent와 naddr 포인터를 정확한 조회 필터와 순서가 정해진 릴레이 힌트로 해석합니다.

### Iris Games {#mmalmi-iris-games}

미출시 Iris Games [소스](https://github.com/mmalmi/iris-games/commit/57404a8619defd107e79dea9c4739fdc27ef5217)는 미리보기를 로컬에 유지하면서 로그인한 사용자가 확인을 거쳐 3D GLB 파일을 소셜 그래프 탐색용 공개 Nostr [kind 30402 리스팅](https://github.com/mmalmi/iris-games/blob/57404a8619defd107e79dea9c4739fdc27ef5217/docs/items.md)으로 공유할 수 있게 합니다. [후속 커밋](https://github.com/mmalmi/iris-games/commit/eb1b52acc4785a6ad58f4b1e7af760aeb28c75b4)은 성공을 알리기 전에 Hashtree 저장 여부를 검증합니다.

### openfrost {#open-frost-openfrost}

main에 병합된 [macOS 통합](https://github.com/Open-FROST/openfrost/pull/82) 코드에서는 지갑 네트워킹 계층이 제한된 수의 워커와 재연결 로직을 바탕으로 설정된 보안 WebSocket 릴레이의 Nostr 릴레이 세션에서 실시간 조정을 수행합니다. 이 통합과 별도의 타이밍 변경([#85](https://github.com/Open-FROST/openfrost/pull/85)) 모두 지갑 화면은 추가하지 않습니다.

### Manifest (nostrig) {#manifest-nostrig}

Manifest (nostrig)는 Gitea와 함께 [NIP-34](/ko/topics/nip-34/) 이슈, PR, 패치를 Beads 호환 작업 항목으로 투영합니다. 개발 커밋은 [릴레이 기반 보드 명령](https://github.com/chebizarro/nostrig/commit/bcdade808bb3ab190dffc08f1b9223de6556fa7a)과 [에스컬레이션 목록 조회 및 게시](https://github.com/chebizarro/nostrig/commit/d043227fd66592a395b2bdf63607b1c305fdc5b6) 기능을 추가했지만, 검증된 서명 릴리스는 없습니다.

### Hibiki {#chiefmonkeyart-torii-hibiki}

로컬에서 순위를 매기는 브라우저 Nostr 피드인 Hibiki에는 [서명된 NIP-34 저장소 공지](https://njump.me/nevent1qqs89hwneqmazt8spyhrnzlvdej90shldrt36fmjnhkmjkj33cc95zqpz3mhxue69uhhyetvv9ujumn8d96zuer9wc9l6rhz)와 앞서 병합된 [NIP-46 원격 서명기 소스](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/22)가 있습니다(메인테이너가 Chromium에서 대체 서명기로 확인, 실제 서명기 앱은 미검증). 병합된 소스는 전체 프로필 창을 추가하고 대형 프로필의 메모리 사용량을 줄였습니다([v0.2.19](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/25)). 또한 공유 메뉴를 링크 복사, Nostr 주소, 인라인 리포스트/인용 동작으로 교체했고([v0.2.20](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/26)), main에서는 한 번 눌러 서명 후 게시하며 실패한 동작도 복구할 수 있게 했습니다([#27](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/27), 소스 태그 [v0.2.21](https://github.com/ChiefmonkeyArt/torii-hibiki/tree/v0.2.21), 패키징된 [GitHub 릴리스](https://github.com/ChiefmonkeyArt/torii-hibiki/releases) 없음). 연결된 지갑을 통한 잽은 설정된 경우 명시적 확인 프롬프트와 한도를 유지합니다.

### Hermes Chat {#relay-ngit-hermes-chat}

[54호](/en/newsletters/2026-12-23-newsletter/#nip34-discovery-30-hermes-chat-c-prototype)에서 처음 다룬 Nostr 데스크톱 프로토타입인 Hermes Chat은 [그룹 채팅](https://gitworkshop.dev/npub1zsnt3ph8dqgj57pfnasrnwa0kwlal2x4n4jukq5m0qwn5vf67g9seletty/relay.ngit.dev/Hermes-Chat/commit/af81b6a6fd160496f13c2512d46cad26494cdda8)을 `master` 소스에 직접 추가하고 테스트합니다.

### Ficus Relay {#nogringo-ficus-relay}

Ficus Relay는 strfry에서 파생된 Nostr 릴레이입니다. [병합된 master 소스](https://github.com/nogringo/ficus-relay/commit/78cbe06d765331890d474aceab857be8a4e4508e)는 이벤트 대조가 설정된 읽기 권한을 따르도록 하고, 대조 과정 전반에 인증된 읽기 주체를 전달해 권한이 있는 수신자가 자신의 기프트 랩을 동기화할 수 있게 합니다.

### glub-chat {#glub-labs-glub-chat}

glub-chat의 소스 커밋 두 건([2d356ea](https://github.com/glub-labs/glub-chat/commit/2d356eaf65188a891c397365d1bc0a3f89b5e7c3)와 [6eeb87f](https://github.com/glub-labs/glub-chat/commit/6eeb87f0b2091a4771135a9d937cf310200db5ed))은 릴레이에 이미 게시된 지오태그 게시물을 지도가 처리하는 방식을 업데이트합니다. 지도는 피드나 페이지에서 접한 검증된 지오태그 게시물을 유지하고 추가 릴레이에서 오래된 게시물을 읽어오지만 릴레이마다 보존 정도는 다릅니다.

### Zap.stream {#v0l-zap-stream}

zap.stream의 십이월 30일 [0.6.0 변경 로그](https://github.com/v0l/zap.stream/commit/95c7266e873f749e719d0b3d6cc723b536045284)에는 원격 서명기 로그인과 재사용 가능한 스트림 키를 통한 방송 예약 기능을 갖춘 개편된 웹 클라이언트가 기록되어 있습니다. 이 변경 로그는 스트림 채팅에서 Kick과 함께 Twitch와 YouTube도 언급합니다. 별도의 십이월 30일 워크플로는 [nsite 빌드](https://github.com/v0l/zap.stream/actions/runs/52769465455/job/163330236717)와 amd64/arm64 `voidic/zap-stream:latest` [Docker 이미지](https://github.com/v0l/zap.stream/actions/runs/52769465581/job/163331416507)를 발행했습니다. [십이월 29일 nsite 배포](https://github.com/v0l/zap.stream/actions/runs/52635268844/job/162883360431)에서는 [시청 페이지 추천](https://github.com/v0l/zap.stream/commit/d01a5b872f3f58435db441cd05e9578813ab079b)이 추가되어 현재 호스트와 팔로우한 크리에이터 및 그 밖의 채널에서 중복을 제거한 동영상을 제안하며 뮤트한 호스트는 제외합니다. 함께 실린 [대시보드 스트림 선택기](https://github.com/v0l/zap.stream/commit/474fed9e811ebff6234d8cdb8be7c274268edfae)는 호스트가 기존 라이브 Nostr 스트림을 골라 관리할 수 있게 하고, 스트림이 끝나면 기본 상태로 되돌아갑니다.

### strfry {#hoytech-strfry}

Strfry [PR #300](https://github.com/hoytech/strfry/pull/300)은 십이월 30일 기준 master를 대상으로 열려 있던 제안으로, 클라이언트가 단일 연결에서 여러 신원을 인증하고 전용 [NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md) 정책으로 AUTH 최신성을 검증할 수 있도록 하는 내용입니다. 해당 소스는 이 제안을 구현하고 기계적 테스트 목록을 담고 있습니다. 메인테이너의 채택이나 병합은 확인되지 않았습니다.

### White Noise 데스크톱 {#marmot-protocol-whitenoise-linux}

미출시 `develop`에서 White Noise 데스크톱(Linux, macOS, Windows)은 [로컬 채팅 삭제](https://github.com/marmot-protocol/whitenoise-linux/commit/91425fe1f8b96d76dd4414d54fb9ce0b4fb4c602)와 권한 있는 관리자의 [그룹 전체 해산](https://github.com/marmot-protocol/whitenoise-linux/commit/79537aeeabab8a4dde6d6835dab39ef596bb4f99)을 분리합니다. 로컬 삭제는 채팅방에서 나가지 않은 채 대화 기록, 임시 저장본, 대기 중 메시지만 지워 이후 메시지가 도착하면 채팅이 다시 나타나게 하며, 그룹 해산은 모든 구성원 기기가 이를 지원할 때부터 사용할 수 있습니다. 그룹 동기화가 멈추면 재시도와 함께 저장된 메시지는 유지하면서 기기 상태를 교체하는 [재참여 제안](https://github.com/marmot-protocol/whitenoise-linux/commit/500e53d01e9c2e36ce668566d24801dd22a2a022)을 제공합니다. 키 가져오기에서는 게시 전 [수신함/발신함 릴레이 검토](https://github.com/marmot-protocol/whitenoise-linux/commit/f838943e7aae99fc43ade90d493d88eaaa86885f)를 요청할 수 있으며, 불완전한 탐색으로 놓친 목록이 게시 시 대체될 수 있다고 경고합니다. `/person` 기능은 저장된 연락처의 [`nostr:npub`](https://github.com/marmot-protocol/whitenoise-linux/commit/80a305a1435258650b992bd42d415359ea0223d0) 삽입을 지원하며, [모든 채팅 내보내기](https://github.com/marmot-protocol/whitenoise-linux/commit/1fc7f659cd89a7b2f0a954d8725b60917ccc89ac)는 키를 포함하거나 누락된 파일을 가져오지 않고 암호화되지 않은 Markdown과 캐시된 첨부 파일을 로컬에 저장합니다. Linux 로그인에서는 `nsec` QR 코드를 스캔해 [로컬 키 가져오기](https://github.com/marmot-protocol/whitenoise-linux/commit/96188aa142d7cd4fdfa8814c91d9631f30639eed)를 진행하며, 원격 서명기는 사용하지 않습니다.

### Dart NDK {#relaystr-ndk}

패키지 릴리스 없이 소스에만 반영된 Dart NDK의 `master`([#1026](https://github.com/relaystr/ndk/pull/1026), [#1027](https://github.com/relaystr/ndk/pull/1027))에 답글/댓글 및 인용/리포스트 헬퍼와 캐시된 작성자 수신함을 통한 대상 이벤트 리액션이 추가되었습니다. 해당 병합은 릴레이 세트에 부트스트랩 폴백을 제공하고, 서명된 릴레이 힌트에서 자격 증명이 담긴 쿼리 및 프래그먼트 필드를 제외합니다. 별도 병합은 재연결 재시도를 지원하는 선택형 `useBroadcastPipeline` 릴레이 풀 브로드캐스트를 도입하고, 캐시 쓰기가 비활성화된 상태에서 레거시 교체 가능 이벤트가 거부되던 문제를 수정했습니다([#1030](https://github.com/relaystr/ndk/pull/1030)). 명시적 엔진과 적시(just-in-time) 엔진은 이제 릴레이에 연결할 수 없는 사유를 보고합니다([#1032](https://github.com/relaystr/ndk/pull/1032)). 사용할 수 없는 내장 NIP-85 어서션 제공자가 제거되어 앱에서 제공자를 직접 설정해야 합니다([#1039](https://github.com/relaystr/ndk/pull/1039)). 프로필 메타데이터의 동등성 비교는 이제 콘텐츠와 태그, 업데이트 시각을 사용하며 공개키는 식별 용도로만 남깁니다([#1040](https://github.com/relaystr/ndk/pull/1040)). 내부 탐색, 디렉터리, 랭킹 기반 구조는 라우팅 변경이나 익스포트 없이 병합되었습니다([#1033](https://github.com/relaystr/ndk/pull/1033)). 실험적인 선택형 수신함/발신함 라우팅은 아직 열린 상태입니다([#1052](https://github.com/relaystr/ndk/pull/1052)). 열려 있는 [#1031](https://github.com/relaystr/ndk/pull/1031)은 응답이 없는 명시적 릴레이의 교체 가능 이벤트에 대한 지연 재시도를 다룹니다. 또 다른 열린 PR인 [#1041](https://github.com/relaystr/ndk/pull/1041)은 타입이 구분된 거부 응답과 함께 취소 가능한 NIP-46 로그인을 추가하려는 제안입니다. 이 브랜치는 고정 대기 제한을 제거하므로, 취소 신호를 넘기지 않은 호출자는 서명기 응답을 기다리게 됩니다. 선택형 요청 파이프라인 방식의 벙커 로그인은 해당 브랜치에서 여전히 실패합니다.

### LaWallet Android {#lawalletio-android-wallet}

[main에 병합된](https://github.com/lawalletio/android-wallet/pull/129) 변경 사항은 페이지 단위의 NIP-47 `list_transactions` 호출을 통해 지갑 재연결 시 누락된 정산 완료 거래를 복구하며 회귀 테스트도 포함합니다. 놓친 결제가 여러 건이어도 알림은 하나로 통합되고, 식별된 소액 출금 LNCurl 호스팅 수수료는 알림 없이 활동 내역에만 남습니다. 공유 지갑 인터페이스를 통해 같은 로직이 로컬 어댑터에도 적용되지만, APK 버전과 배포 여부는 아직 확인되지 않았습니다.

### OakGate와 Safebox Acorn {#trbouma-oakgate}

OakGate는 수령 후 설정 가능한 임곗값 64를 기준으로 조건에 맞는 Clear 프루프를 자동 통합하고 교체 프루프 상태를 지갑의 Nostr 릴레이로 게시하는 [Acorn 코드를 고정합니다](https://github.com/trbouma/oakgate/commit/cbfa54f835b8f79a91981a244277adecf2ea30d4). 이러한 통합은 민트 복구를 지원하고 수수료가 없는 대상 Clear 키셋에 적용되며, 일반 Cash/sat 잔액은 적용 범위에서 제외됩니다. 이 변경 사항은 소스에만 반영되어 있으며 태그된 릴리스나 배포는 확인되지 않았습니다.

### ZEUS {#zeusln-zeus}

미출시 `master`에서 ZEUS의 Nostr Wallet Connect(NWC)는 진행 중인 인보이스 생성 요청을 성공이나 실패가 확정될 때까지 각 연결의 속도 제한과 대기 인보이스 상한에 반영합니다([#6229](https://github.com/ZeusLN/zeus/pull/6229)). 공유 저장소 보호 기능은 대기 중인 민트 멜트가 있는 인보이스에 대해 수동 또는 NWC 자금 기반의 Cashu 중복 결제를 거부하며, 이는 재시작 후에도 대사(reconciliation)로 미결제가 확인될 때까지 유지됩니다([#6225](https://github.com/ZeusLN/zeus/pull/6225)). 열려 있는 제안 [#6247](https://github.com/ZeusLN/zeus/pull/6247)은 비동기 작업과 전환 전반에서 수락된 NWC 잔액, 정보, 인보이스, 거래, 서명 요청을 원래 지갑 세션과 다시 대조하는 변경으로, 새 NIP나 요청 유형은 추가하지 않습니다. 이와 별도로 열린 [#6248](https://github.com/ZeusLN/zeus/pull/6248)은 Cashu 삭제와 해당하는 NIP-78 민트 목록 업데이트를 작업을 시작한 지갑에 연결하는 방안을 제안합니다.

### Tasuki {#comamoca-tasuki}

Tasuki는 병합된 두 건의 풀 리퀘스트([PR #3](https://github.com/Comamoca/tasuki/pull/3), [PR #4](https://github.com/Comamoca/tasuki/pull/4))를 통해 main 브랜치에 선택형 Erlang/Mist 런타임과 이에 맞는 Nix 빌드를 추가했습니다. 기본 런타임은 여전히 Bun이며, 두 런타임 모두 동일한 SQLite 스키마를 사용합니다. 조회 전에 먼저 구독하는 방식으로 이벤트 전달 공백을 없앴지만, 중복 전달이 발생할 수 있습니다. 메인테이너가 스모크 테스트를 보고했으나, 이에 해당하는 릴리스나 배포는 독립적으로 확인되지 않았습니다.

### Kalimat {#hassan2026go-kalimatvideo}

Kalimat의 아랍어 웹 클라이언트는 main 브랜치의 [커밋 4f01b71](https://github.com/hassan2026go/kalimatvideo/commit/4f01b71edb26cc29235764a4ad7aba603ad07cdc)과 [커밋 ac223e8](https://github.com/hassan2026go/kalimatvideo/commit/ac223e84cc95303fef9642954c2fd87daa947bdb)에서 새로운 상호작용 기능을 추가한다. 이번 업데이트는 [NIP-57](/ko/topics/nip-57/) 잽 인보이스 핸드오프와 암호화된 [NIP-17](/ko/topics/nip-17/) 이미지 및 음성 첨부를 도입하며, 해당 파일은 [Blossom](/ko/topics/blossom/)에 저장된다. 모더레이션 소스에는 사유를 포함한 [kind-1984 신고](/ko/topics/nip-56/)와 공유 필터링도 추가되었으나, 이 커밋들의 배포 여부는 아직 확인되지 않았다.

### Fava2 {#pablof7z-fava2}

Fava2는 master 브랜치에서 [구독 핸드오프 커밋](https://github.com/pablof7z/fava2/commit/4fffc1e010b074656e5ca6ad92d5830396291bef)을 통해 Rust 릴레이 클라이언트 코드를 업데이트한다. 이 변경 사항은 영향을 받는 요청을 인덱싱하고, 대체 릴레이 필터가 기록될 때까지 기존 구독을 열린 상태로 유지한다. 확인 근거는 릴리스되지 않은 master 소스와 소스 테스트이며, [프로젝트 태그](https://github.com/pablof7z/fava2/tags)에는 일치하는 릴리스가 등록되어 있지 않다.

### Nyves {#sebastix-group-nyves-nyves-nl}

Sebastix는 십이월 30일 08:24Z에 프로필 테마 관련 열린 [PR #2165](https://github.com/nostr-protocol/nips/pull/2165#issuecomment-8214898676)에서 선택적 background-position 필드를 제안했다. 같은 날 오전 뒤이어 Nyves는 [develop 커밋](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/commit/eaea87ec1dce3358eb7ba6e592a4256be15af4bb)을 [CI 파이프라인](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/pipelines/3263709525)에서 빌드했고, 해당 파이프라인은 통과했다. 이 커밋은 Nyves의 팔월 소스에 담긴 kind 16767 프로필 테마 기능을 확장해 bg pos 필드를 CSS 배경 위치로 렌더링하고, 배경 크기를 위해 `mode` 값을 별도로 읽는다. 또한 기존 테마 조회에서 `npub` 입력도 허용한다. 실제 배포 여부는 아직 확인되지 않았다.

### Gift Roulette {#oluengo-gift-roulette}

Gift Roulette가 십이월 26일에 공개한 커밋 [af23be4](https://github.com/oluengo/gift-roulette/commit/af23be4e65c34b52c7a387ab8af1f16d95957144)와 [ceba28b](https://github.com/oluengo/gift-roulette/commit/ceba28bc6973e031a659f2fc1b534f1269b344aa)는 시크릿 산타 진행자에게 누가 배정 결과를 열었는지 보여 주는 열람 확인 기능을 추가한다. 참가자가 올바른 PIN으로 링크를 열면 코드는 내용이 비어 있고 만료 기한이 있는 [kind-30078](/ko/topics/nip-78/) 열람 확인을 게시하며, 이는 진행자가 소유자를 알고 있는 일회용 키로 서명된다. [라이브 페이지](https://oluengo.github.io/gift-roulette/)는 기존의 선택적 [NIP-17](/ko/topics/nip-17/) 전달 방식과 함께 이와 일치하는 구현을 제공하지만, 실제 추첨이 처음부터 끝까지 실행되지는 않았다.

## 신규 프로젝트

### Nostrocket CLI {#hzrd149-nostrocket-cli}

Nostrocket의 첫 [v0.1.0 CLI 릴리스](https://github.com/hzrd149/nostrocket-cli/releases/tag/v0.1.0)는 계정 없이도 작업을 찾고 문제와 로켓을 조회할 수 있는 Linux 및 macOS 바이너리를 배포했다. 작업 선점 같은 동작에는 서명자가 필요하다. 미출시 상태인 v0.1.1 이후 개발 소스에서는 [CLI master 브랜치 커밋](https://github.com/hzrd149/nostrocket-cli/commit/12c4e4f65249c5323cacc1e30fa549badfc75d2e)이 이제 새 일반 댓글 게시 대신 [Nostrocket 프로젝트 명세](https://github.com/nostrocket/NIPS/commit/7537c8786b749626d33a9498637bc345b2396b36)의 전용 kind 1418 선점과 kind 1419 해결책을 구현한다.

### akebono {#lkjsxc-akebono}

Akebono는 공개 Nostr 랑데부를 통해 Android와 iOS를 브라우저와 페어링한다. Android에서는 [Akebono v0.5](https://github.com/lkjsxc/akebono/releases/tag/v0.5)가 이 랑데부를 브라우저 페어링에 사용하는 버전 표기 APK를 배포했고, [Akebono v0.6.8](https://github.com/lkjsxc/akebono/releases/tag/v0.6.8)은 화면 제어와 WebRTC 미디어를 지원한다. 이 릴리스는 에뮬레이터와 브라우저 테스트 결과를 보고하며, 실물 스마트폰 검증은 이루어지지 않았다. iOS에서는 [서명되지 않은 ios-v0.6.10 테스트 IPA](https://github.com/lkjsxc/akebono/releases/tag/ios-v0.6.10)를 통해 iPhone이나 iPad가 보기 전용으로 페어링된 브라우저를 대상으로 화면과 오디오 공유를 호스팅할 수 있다. 프로젝트 측은 합성 프레임과 오디오를 사용한 Mac 및 Chrome 테스트 결과를 보고하지만, 실물 iOS 캡처는 여전히 검증되지 않았다.

### dumb-relay {#nogringo-dumb-relay}

[dumb-relay v0.1.0](https://github.com/nogringo/dumb-relay/releases/tag/v0.1.0)은 교체 가능 이벤트와 임시 이벤트를 일반 레코드로 저장하고 도달 가능한 모든 작성자를 허용하는 첫 [NIP-01](/ko/topics/nip-01/) 컨테이너 아카이브를 배포했다. 공개된 [v0.4.0 릴리스](https://github.com/nogringo/dumb-relay/releases/tag/v0.4.0)에는 이제 v0.1.0 이후에 이어진 [운영자 제어 구현](https://github.com/nogringo/dumb-relay/commit/8228f2ad6505f1136768f5b00369b60490d576c8)이 포함되며, NIP-11 릴레이 메타데이터와 주소별 작업량 제한이 함께 추가되었다. v0.4.0 컨테이너 매니페스트는 검증되었지만, 공개 릴레이에서 실행 중인 버전은 검증되지 않았다.

### cryptogram-android {#nullnullseven-cryptogram-android}

Cryptogram의 [십이월 28일 v13.4.6-1 Android 릴리스](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-1)는 이미 Nostr 피드를 읽기 전용 소스로 직접 읽어 들이며, 메시징 전송 수단은 여전히 Telegram이다. [십이월 29일 v13.4.6-2 릴리스](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-2)는 보호 장치를 둔 탭 방식 이미지 불러오기 기능과 프록시 지원을 추가한다. 태그된 두 릴리스 모두 GitHub에 세 가지 APK 변형을 게재하고 있다. 검토된 변경 사항은 소스 코드로 뒷받침되지만, APK 실행과 독립적인 F-Droid 배포는 검증되지 않았다.

### Nostr Boutique {#s7nc-nostr-boutique-client}

Nostr Boutique의 첫 네이티브 데스크톱 프리릴리스인 [v0.2.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.2.0-beta.1)이 macOS, Windows, Linux용으로 배포되었고, 이어서 [v0.3.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.3.0-beta.1)이 뒤따랐다. [NIP-99](/ko/topics/nip-99/) 판매 제안과 함께 [v0.3.0-beta.1 소스](https://github.com/S7NC/Nostr-Boutique-Client/commit/1ede420121deb80d0b1bf2018a01bb2590109e93)는 범위가 제한된 [NIP-17](/ko/topics/nip-17/) 결제 메시징 및 외부 지갑으로 인계하는 Lightning 인보이스 준비 과정을 문서화한다. 이 앱은 자금을 수탁하거나 지출하지 않는다. 실제 결제와 주문 이행 흐름에 대한 독립적인 검증은 이루어지지 않았다. 신뢰할 수 있는 플랫폼 서명은 여전히 미완료 상태다.

### Nostr2Telegram {#weskerty-nostr2telegram}

[Nostr2Telegram](https://github.com/weskerty/Nostr2Telegram/releases/tag/v0.3.0)은 관리자가 매핑한 Telegram 그룹이나 토픽을 Nostr bitchat 지오해시 대화방과 연결하고 접근 필터링을 함께 제공하는 Linux 및 Windows용 브리지를 배포한다. 브리지를 거친 메시지는 양쪽 모두에서 보일 수 있다.

### Coaster {#dmnyc-coaster}

새 브라우저 확장 프로그램 서명자인 Coaster([v1.0.0](https://github.com/dmnyc/coaster/releases/tag/v1.0.0)부터 [v1.2.0](https://github.com/dmnyc/coaster/releases/tag/v1.2.0)까지)는 각 사이트에 선택한 Nostr 계정을 연결하고, 계정별로 별도의 지갑 연결을 제공하며, 프롬프트에 계정 이름을 표시한다.

### Concord 도구 {#concord-tools}

[ConcordLink](https://concordlink--littlebit.sites.wisp.place)는 [Nostr에 발표된](https://njump.me/nevent1qqs24ms2hfym2cxly5y6qsdkwjdfrq3tu6vwc3l86fc3psaa93t7dsspzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhg6udyf4) 가동 중인 프로토타입으로, Vector 또는 Armada를 제공하는 중립적인 랜딩 페이지를 통해 CORD-05 초대를 원형 그대로 전달한다. 초기 [소스](https://gitworkshop.dev/npub1pra8zgw2hrckthu0xexs5k7xvz5mt6rsfk09e9egehnj7q8mpp9s8vr6v5/relay.ngit.dev/concordlink)는 이를 브라우저에서 변환한다. [concord-cli](https://gitworkshop.dev/rafftyl@allod.rafaltyl.com/concord-cli) 역시 [Nostr에 발표되었으며](https://njump.me/nevent1qqsfrpq5td2772hzvrlekdaflzupr89y3fxk9xj0z7l6xmlxsquc4rcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgtyrgfg), [Concord V2](/ko/topics/concord-protocol/) 커뮤니티의 목록 조회, 참여, 상호작용을 [NIP-42](/ko/topics/nip-42/) 릴레이 인증으로 처리하는 초기 독립형 Go CLI 소스를 제공한다. 작성자는 Armada와의 상호운용성을 설명한다.

### Picard {#mptfire-picard}

[Picard](https://github.com/mptfire/picard)는 Android 및 Linux용 Nostr 앱 런처로, [v0.1.0](https://github.com/mptfire/picard/releases/tag/v0.1.0)을 통해 첫 공개 릴리스를 배포했다. Verdana를 기반으로 구축되었으며 Android에서 [NIP-55](/ko/topics/nip-55/) 서명자를 지원한다.

### Slot {#doktorshift-slot}

Slot은 외부 Android 빌드를 안내하고 앱 리뷰 및 댓글과 함께 Nostr 스토어 게시에 별도로 서명하며, 검증된 서명 스토어 릴리스 0.1.0, 0.4.0, 0.5.0, 0.6.0이 [서명된 kind-32267 dev.slot.android 등록 항목](https://nostr.at/nevent1qyv8wumn8ghj7un9d3shjtn6v9c8xar0wfjjuer9wcq3vamnwvaz7tmjv4kxz7fwwpexjmtpdshxuet5qqsr0e4aa60lz8hfreqp89w6g7x8kgfzt3knfhpxg9m4neagw28c85cnfea3h) 아래에 게시되어 있다. GitHub에는 [v0.1.0 설치 파일](https://github.com/DoktorShift/slot/releases/tag/v0.1.0)과 검증된 [v0.5.1 설치 파일](https://github.com/DoktorShift/slot/releases/tag/v0.5.1)이 호스팅되어 있으며, 후자는 Slot 관리 키(외부 서명자는 자체 키를 유지)를 위한 비밀번호 보호 복구 파일과 복원 확인 기능을 추가하지만 이에 해당하는 서명된 Zapstore 릴리스는 발견되지 않았다. [GitHub v0.6.0](https://github.com/DoktorShift/slot/releases/tag/v0.6.0)에는 Android APK, Apple silicon DMG, Windows EXE, Linux AppImage 및 deb 설치 파일이 게재되어 있으며, 네 주간의 게시자 활동, 검색 및 필터링이 가능한 앱 피드백, 스토어 설치 수와 분리된 선택적 GitHub 다운로드 수가 추가되었다. 게시자는 GitHub와 Zapstore의 APK 서명 신원이 서로 달라 채널 간 업데이트가 불가능하다고 보고한다.

### Mimamori {#oluengo-mimamori}

[Mimamori](https://oluengo.github.io/mimamori/) 베타 릴리스 [v0.1.0](https://github.com/oluengo/mimamori/releases/tag/v0.1.0)부터 [v0.12.1](https://github.com/oluengo/mimamori/releases/tag/v0.12.1)까지는 Android 8+ 스마트폰에서 직접 영상 전송을 위해 Nostr 키로 연결되는 Camera 및 Viewer 모드를 실행하며, Tailscale 탐색에 Citrine을 활용하고 독립적인 인앱 Tor 경로도 함께 사용한다고 [v0.12.1 README](https://github.com/oluengo/mimamori/blob/v0.12.1/README.md)는 설명한다. [v0.6.0](https://github.com/oluengo/mimamori/releases/tag/v0.6.0)에서 Mimamori는 비공개 Nostr 모션 메시지와 사용자 릴레이에 저장하는 암호화된 설정·링크 백업을 추가하되, 영상과 개인키는 제외한다. 이후 [v0.7.0](https://github.com/oluengo/mimamori/releases/tag/v0.7.0)은 같은 Nostr 계정을 쓰며 브라우저별 개별 카메라 승인을 거치는 옵트인 방식의 [실시간 브라우저 뷰어](https://oluengo.github.io/mimamori/live/)를 도입한다. 이어 [v0.12.0](https://github.com/oluengo/mimamori/releases/tag/v0.12.0)은 30일 브라우저 비활성 만료 기능을 더하고, 릴레이가 처음에 수락하지 않은 알림을 재시도한다.

### nomi {#ocknamo-nomi}

[v0.1.19까지의 Nomi](https://github.com/ocknamo/nomi/releases/tag/v0.1.19)는 [NIP-50](/ko/topics/nip-50/)에서 악센트를 구분하지 않는 검색과 중국어 검색을 개선하고 SSD 쓰기를 줄인다. 게시된 사이트에는 AnyZap 1.1.0을 사용하는 선택적 운영자 잽 링크가 추가된다. 이후 `main`에서는 새 태그 없이 1.3.0을 사용한다. [v0.1.7 릴리스는 멈춘 릴레이를 재연결해](https://github.com/ocknamo/nomi/releases/tag/v0.1.7) 짧은 장애 구간의 누락분을 따라잡고, [v0.1.9는 수집을 일시 중지](https://github.com/ocknamo/nomi/releases/tag/v0.1.9)하는 기준을 2 GB 미만으로 두어 검색 기능을 유지한 채 3 GB에서 재개한다. 실시간 검색 중에도 저장된 노트로부터 [v0.1.12가 대체 인덱스를 재구축](https://github.com/ocknamo/nomi/releases/tag/v0.1.12)하며, 이중 인덱스 공간과 추가 디스크 여유 공간이 필요하다. [Ditto 스타일의 v0.1.13 필터](https://github.com/ocknamo/nomi/releases/tag/v0.1.13)를 쓰면 릴레이 클라이언트와 웹 사용자가 브리지된 노트 제외(`protocol:nostr`)나 ActivityPub 출처 일치(`protocol:activitypub`) 조건을 지정할 수 있다. v0.1.19 태그에는 GitHub 소스만 있고 릴리스 에셋은 없다. 해당 [태그의 README](https://github.com/ocknamo/nomi/blob/v0.1.19/README.md)는 Umbrel 커뮤니티 스토어 설치 방법을 안내하며(검토 중 미설치), 태그된 Compose 설정은 공개 `ghcr.io/ocknamo/nomi:0.1.19` amd64/arm64 이미지를 고정한다(OCI 매니페스트 검증됨).

### Intermesh {#forgesworn-intermesh}

[Intermesh](https://github.com/forgesworn/intermesh/commit/71d6ca0b96fadb0c9dab2d5164f823f92fcb90c5)는 [v0.2.3](https://github.com/forgesworn/intermesh/releases/tag/v0.2.3) Linux/macOS 바이너리에 이어 [v0.3.0](https://github.com/forgesworn/intermesh/releases/tag/v0.3.0)을 내놓으며, 다중 연락처 MeshCore Nostr 브리지 별칭, 옵트인 방식의 Meshtastic 텔레메트리와 정밀도 제한 위치 전달 기능, 그리고 Debian 패키지를 추가한다. 재빌드된 [v0.3.1](https://github.com/forgesworn/intermesh/releases/tag/v0.3.1)은 amd64/arm64 Bookworm(Debian 12, Raspberry Pi OS)의 glibc 불일치 문제를 수정하며, 프로젝트 노트에는 설치 스모크 테스트와 무선 벤치 점검이 보고되어 있다.

### Loopbunker {#ikuradon-loopbunker}

[Loopbunker](https://github.com/ikuradon/Loopbunker/commit/a9f2386f3053f7741f2dab28007a5f2ae334f5a0)는 bunker URL을 통해 Safari를 지원하는 로컬 iPhone [NIP-46](/ko/topics/nip-46/) 서명기의 소스를 공개한다. 수동 Xcode 빌드가 필요하며, 공개 바이너리나 App Store 등록, 검증된 nostrconnect 모드는 없다.

### arkade-collect {#kukks-arkade-collect}

[Arkade Collect](https://github.com/Kukks/arkade-collect/commit/f0df35f4bda65cb97e835fe977f87d26808661bb)는 암호화된 Nostr 이벤트를 사용해 결제 링크와 청구서, 분할 정산을 처리하는 브라우저 전용 프로토타입이다. 실험적인 Arkade Wallet 흐름이 필요하며, 요청을 시작한 브라우저가 열려 있어야 한다.

### anyzap {#lokuyow-anyzap}

AnyZap의 잽 웹 컴포넌트는 [npm v1.3.1](https://registry.npmjs.org/anyzap/1.3.1)과 [설정 및 공유 링크 사이트](https://lokuyow.github.io/anyzap/)를 통해 공개 배포되며, 이 사이트는 [선택적 호스트 앱 서명 및 지갑 라우팅용 1.3.1 소스](https://github.com/Lokuyow/anyzap/commit/224879aca25b2d1abd2ba063ac1c8e4ea8b5d46b)와 정확히 일치하는 JS를 제공한다. v1.1.0 릴리스는 기명 잽용 선택적 인라인 로그인(브라우저 서명기 또는 Nosskey)과 익명 잽을 추가했다. 이어 v1.2.0은 호스트 다이얼로그 API 옵션과 함께, 다른 수신자 프로필은 물론 릴레이 및 웹페이지 대상에 대한 더 엄격한 지갑 호환성을 추가했다. v1.3.0에서는 요소 단위 호스트 서명과 업데이트된 지갑 선택기를 제공했다. 또한 응답하지 않는 릴레이를 기다리지 않는 [빠른 영수증 표시 및 캐싱](https://github.com/Lokuyow/anyzap/pull/44)도 추가했다. v1.3.1에서는 [영수증 조회가 설정된 모든 기본 릴레이와 수신자 인박스를 포괄](https://github.com/Lokuyow/anyzap/pull/69)한다. 제거된 기본 릴레이에만 남아 있는 이전 영수증은 누락될 수 있다. 패키지와 사이트 조회를 통해 배포는 확인되었다. 실제 잽과 지갑 거래, 전반적인 지갑 상호운용성은 여전히 미검증 상태다.

### HomeData-agent {#lonniev-homedata-agent}

HomeData의 [퍼블리셔](https://github.com/lonniev/HomeData-agent/commit/3c6fbaab0e2ad29e21aa5a9b324c4ce13d0e413e)는 허용 목록에 오른 암호화된 [NIP-59](/ko/topics/nip-59/) Apple Home 센서 스냅샷을 릴레이로 전송하고, [HomeData-mcp](https://github.com/lonniev/HomeData-mcp/commit/514383135307037b41a66b74190cc2cec9b748b6)는 해당 릴레이를 탐색해 자신의 키를 대상으로 한 기프트 랩을 읽는다. 병합된 퍼블리셔 소스는 수동 인계가 가능한 [Mac 우선 홈별 퍼블리셔 선출](https://github.com/lonniev/HomeData-agent/pull/10), [NIP-05 소유자/리더 별칭 설정 및 서명된 프로필 게시](https://github.com/lonniev/HomeData-agent/pull/4), 그리고 [iPhone/iPad에서 설정한 홈 위치의 iCloud 동기화](https://github.com/lonniev/HomeData-agent/pull/14)를 추가하며, 이 위치 정보는 Mac 위치 접근 권한을 요청하지 않은 채 암호화된 스냅샷에 담긴다. 리더의 병합된 소스는 이 현재 위치 필드를 읽어 활용하며, 퍼블리셔와 리더 모두 소스 전용 업데이트로 남아 있고 공개 배포와 TestFlight 배포는 검증되지 않았다.

### agate {#nogringo-agate}

[Agate](https://github.com/nogringo/agate/commit/c0f9abf8cc136bdee7b5144133fb80567fe14db8)는 [NIP-85](/ko/topics/nip-85/) kind 30382 쿼리에 응답해 한 큐레이터의 수동 목록과 한 홉 팔로우에 대한 서명된 어설션을 반환한다. 소스는 [운영자 키를 연결](https://github.com/nogringo/agate/commit/ed8a7b7cb009c7e3c6c899bf20afcc412f3c24aa)한다. 태그가 없는 `main`에서는 서로 다른 두 큐레이터 목록 구성원이 신고한 자동 포함 halo 키를 제외하는 [큐레이션 릴레이 정책](https://github.com/nogringo/agate/commit/909f9982dfa27815805131bc447f69a3826cb53a)을 추가한다. 이 정책은 수동 목록을 유지하며, 큐레이터의 제외 지정이 포함보다 우선하도록 한다. 릴레이 실행과 정책 집행은 독립적으로 검증되지 않았으며, 운영 중인 공개 릴레이의 버전도 마찬가지다.

### bloodstone {#psycarlo-bloodstone}

팀 릴레이 [Bloodstone](https://github.com/Psycarlo/bloodstone/commit/66d6570a80cd7e9d439eba21faa2f106067b4683)은 공개 경로와 [NIP-42](/ko/topics/nip-42/) 비공개 경로를 제공하며, [Docker 패키징](https://github.com/Psycarlo/bloodstone/commit/bae9451fbeacf0e76d314ddbb699b501651fbed6)과 선택적으로 함께 배치할 수 있는 [Blossom](/ko/topics/blossom/)도 지원합니다. 태그 없는 `main` 소스에는 병합된 풀 리퀘스트를 통해 [NIP-86 릴레이 관리, NIP-77 네겐트로피 동기화, NIP-50 검색](https://github.com/Psycarlo/bloodstone/pull/2)이 추가되었으나, 호스팅 배포 여부는 아직 확인되지 않았습니다. 같은 태그 없는 브랜치에는 [선택적 SQLite 디스크 인덱스](https://github.com/Psycarlo/bloodstone/pull/8)도 도입되었습니다. 메인테이너 보고에 따르면 메모리 사용량이 765MB에서 41MB로 줄어들지만, 초기 인덱싱과 일부 검색은 느려집니다.

### farkal {#soulforcode-farkal}

[Farkal](https://github.com/soulforcode/farkal/commit/3a654b682a33c0b9daace870f1e25fb40dd55b33)은 공개 Nostr 릴레이 기반의 암호화 시그널링과 수동 페어링 대체 방식을 갖춘 브라우저 직접 파일 전송 소스를 공개했습니다. Pages 배포본은 변경될 수 있으며, 별도 패키지 제공은 주장하지 않습니다.

### zap-glass {#v0l-zap-glass}

네이티브 zap.stream 클라이언트 [zap-glass](https://github.com/v0l/zap-glass/commit/4d34354130596f44de37e2a26327ffe0ca392f6b)가 [v0.1.0](https://github.com/v0l/zap-glass/releases/tag/v0.1.0)을 처음 선보였으며, Linux(x86_64, arm64), Windows(x86_64), macOS(Apple silicon), Android(arm64)를 지원합니다. 이 태그 릴리스는 스트림 탐색, 데스크톱 라이브 재생, 채팅, 연결 지갑 잽과 함께 NIP-46, Android NIP-55 또는 시스템에 저장된 로컬 키 기반 로그인을 제공합니다. 태그 릴리스의 [크리에이터 도구](https://github.com/v0l/zap-glass/commit/f85388e2ffa873c3e261f9ff285d91d3e54ea2be)에는 라이브 스트림 설정 및 모니터링과 지갑 관리를 위한 대시보드, 그리고 Blossom에 동영상을 업로드해 서명된 Nostr 동영상 노트를 게시하는 워크플로가 포함되어 있습니다. 배포된 v0.1.0 Android APK에는 동영상 재생 기능이 없으며, iOS 패키지는 공개되지 않았습니다. 해당 태그 이후 태그 없는 `main` 코드에서는 아직 배포되지 않은 [Android 및 iOS 재생 코드](https://github.com/v0l/zap-glass/commit/28de63ca563411afefb4785728c5a7f2dca43a38)를 추가하고, 릴레이 응답이 도착하는 대로 [탐색 및 채팅 이벤트를 표시](https://github.com/v0l/zap-glass/commit/0b9c1aa643de49d63655d5e04db941283efba22a)합니다.

### friendchat {#yuancl666-friendchat}

[Friendchat](https://github.com/yuancl666/friendchat/commit/4262f3b1ff341c112598cda12fa6d360cce2c93d)은 접속 상태와 매칭에 Nostr 이벤트를 사용하고, 선택적으로 릴레이 기반 암호화 친구 메시지와 최선 노력 방식의 삭제를 지원하는 익명 브라우저 채팅 소스를 공개했습니다. 링크된 데모는 HTTP 403을 반환했습니다.

### Suvidha {#sri8397-suvidha-expenses}

[Suvidha](https://github.com/Sri8397/suvidha-expenses/blob/v1.0.5/README.md)는 친구가 포함된 비용 분담에 승인이 필요한 네이티브 Android 정산 앱입니다. 그룹 대화와 장부는 [Marmot](/ko/topics/marmot/)을 사용한 암호화 이벤트 형태로 Nostr 릴레이를 통해 오갑니다. GitHub에 올라온 [v1.0.5](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5) 릴리스는 디버그 APK입니다.

### Auth App {#auth-app}

초기 단계의 [Auth App](https://gitworkshop.dev/npub1qdsjkr46urkg6vqrr3zqhgy8l7dazc5k9hlm5jmwqg0vft7hzgtqamgfw3/nostr.sudocarlos.com/auth-app) 소스는 앱별·작업별 승인, 앱이 열려 있을 때 동작하는 [NIP-46](/ko/topics/nip-46/), Safari [NIP-07](/ko/topics/nip-07/)을 갖춘 Clave 파생 iOS 서명기를 문서화하고 있습니다. 메인테이너는 감사를 받지 않았고 푸시 기반 백그라운드 서명도 없다는 점을 언급하며 테스트 키 사용을 권고합니다.

### Static Nostr Press {#static-nostr-press}

미출시 상태로 개발 중인 [Static Nostr Press](https://git.sprovoost.nl/static-nostr-press) 소스는 [NIP-23](/ko/topics/nip-23/) 장문 게시물에서 정적 HTML을 생성하고 작성자의 신뢰망(web-of-trust) 댓글을 렌더링합니다. 유틸리티는 WordPress 게시물과 댓글을 가져오는 동시에 테마를 정적 템플릿으로 추출합니다.

### Cozydoor {#app-cozydoor}

처음 확인된 Cozydoor의 [서명된 스토어 릴리스](https://njump.me/nevent1qqsfq3q5ynjj00aukm23pgcvqgwvtka84y0u8nhyftdtn28ywfqttrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk5hkzh0)는 Nostr 노트와 사진을 공유하는 페어링 방식의 Android 위젯을 설명하며, 0.2.0에서는 노트당 최대 열 장의 사진 지원을 추가하고 [0.3.0](https://nostr.at/nevent1qqsfq9twmrl95hfycsc3x6t9v9hrzl29wpe25jep0vvvr2jms03u8tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwdzznp)에서는 페어 공유 기록 보기를 도입했습니다. 십이월 30일 서명 릴리스 [0.4.0](https://nostr.at/nevent1qqs9vdrpw3dn24nl55d3zff56nhr2hawzefm3lyhyy3ypd8yny6eh6cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcylj2t)은 Google 서비스 없이 페어링된 노트의 위젯 새로고침과 알림을 지원한다고 내세웁니다. 잠금 해제 상태의 알림은 내용을 표시하고 빠른 답장을 제공할 수 있으며, 잠금 상태의 알림은 발신자만 표시합니다. Cozydoor의 키는 [DrShift](https://lnbits.de/.well-known/nostr.json?name=drshift)로 확인되지만, 공개 소스는 발견되지 않았습니다. 스토어 설명만으로는 전달 방식이나 보안 속성이 입증되지 않으며, 앱 동작도 테스트하지 않았습니다.

### Terminal Nostr {#dev-termhome-nostr}

Terminal Nostr [1.0.0](https://njump.me/nevent1qqs0gfgfeqlflh34lgz9v24rzpx2efl02umwh72lj7h0jrgatsut9hgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkazjyy8)은 npub이나 로컬 팔로우 목록에서 노트를 불러와 전용 [Terminal Home 0.11.0](https://njump.me/nevent1qqszjt49tx7fv448ynvsp7wdtg2crlrn7exh2qwg98aegpust8jrc6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkzs9f0t) 작업 공간에서 검증하고 표시하는 새 읽기 전용 Android 애드온입니다. 둘 다 같은 키로 서명되었습니다.

### seedchat {#hiagoabdoral-seedchat}

[SeedChat v1.1.0](https://github.com/hiagoabdoral/seedchat/releases/tag/v1.1.0)은 Android APK 및 브라우저 PWA와 함께 Nostr 릴레이 메신저 소스를 공개하며 로컬 기록과 알림 기능을 추가했습니다. 개발 측의 암호화 보안 주장은 독립적으로 평가되지 않았습니다.

### unbackend {#nogringo-unbackend}

[Unbackend](https://github.com/nogringo/unbackend/commit/e6e85ef1496ba4025c4e9b9142bb738be906fcde)가 npm 버전 0.2.0을 배포했습니다. 최종 사용자 앱은 없는 브라우저 지향 라이브러리로, 로컬 우선 앱에 선택적 Nostr 동기화를 지원하는 영속성 및 공유 API를 제공합니다. 이번 릴리스에서는 nsec와 naddr에서 용도별 접두사로 [복구 코드와 공개 공간 주소를 마이그레이션](https://github.com/nogringo/unbackend/commit/682ddb0fed64879bb58d21f842e75fa09aadf489)합니다. 이전 코드와 주소는 더 이상 작동하지 않지만, 기존 데이터와 초대는 계속 사용할 수 있습니다.

### Woof Woof Offline {#mptfire-woof-woof}

Woof Woof Offline [v0.1.0](https://github.com/mptfire/woof-woof/releases/tag/v0.1.0)은 Android APK 검사기의 첫 공개 릴리스다. 이 FOSS 패키지는 릴레이 클라이언트로 동작하지 않고도 [가져오기](https://github.com/mptfire/woof-woof/blob/v0.1.0/app-foss/src/main/kotlin/de/mptfire/woofwoof/ui/export/ExportScreen.kt#L262)를 통해 로컬 [NIP-82](/ko/topics/nip-82/) 번들을 읽어 들여 설치된 APK와 오프라인으로 비교할 수 있다.

### nostr.buzz {#nostr-buzz-nostr-buzz}

[nostr.buzz](https://nostr.buzz/)는 NIP-17 수신함 릴레이 목록을 [v1.0.107 가입 시](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.107) 자동 게시하고, [v1.0.131](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.131)에서 명시적인 구독 결제 동의를 추가한다. 앱 잠금 상태에서는 [v1.0.132](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.132)가 암호화되지 않은 알림 서명 키 사본 보관을 중단하며, [v1.0.133](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.133)은 로컬 메시지와 임시 저장본을 암호화한다. 해당 릴리스는 Linux에 더해 macOS와 Windows용 데스크톱 웹 클라이언트 패키지를 공개하며, [nostr: 링크](/ko/topics/nip-21/)와 네이티브 알림을 지원하는 Android APK/AAB 에셋(초기 실행 충돌 보고됨)도 함께 제공한다. 이어 [v1.0.139](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.139)에서는 Chrome 없는 독립형 Android WebView 패키지를 목록에 올린다. [v1.0.143](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.143)은 네이티브 NIP-55 Amber 로그인과 릴레이 비교 도구를 패키지에 담았고, 배포자가 에뮬레이터와 실제 릴레이 대상 읽기 전용 NIP-77 비교로 동작을 시험했다(실물 기기 Amber 연동과 원격 쓰기 동기화는 미검증). 최신 Android APK/AAB 빌드가 올라온 [v1.0.148](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.148)에서도 데스크톱 파일명은 여전히 v1.0.133으로 남아 있다(GitHub 패키지 배포는 확인되었으나 Play Store 승인과 기기 설치는 미검증). 이 릴리스에서 소스로 검증된 수정 사항(릴레이 성능 벤치마크 없음)은 [불완전한 릴레이 결과에서 편집 시 배지를 유지](https://github.com/nostr-buzz/nostr-buzz/pull/189)하고 [혼잡한 릴레이의 피드 요청을 대기열에 넣어 재시도](https://github.com/nostr-buzz/nostr-buzz/pull/190)한다. [통화 업데이트](https://github.com/nostr-buzz/nostr-buzz/pull/193)는 차단되지 않은 모르는 발신자에 대해 무음 처리할 수 있는 기본 벨소리와 콜백 수신을 지원한다(데스크톱/브라우저 테스트 완료, 휴대전화 미확인). 이후 소스로만 제공되는 `main`에서는 앱 키 전용 친구 복구를 포함한 동일 계정 [암호화 백업](https://github.com/nostr-buzz/nostr-buzz/pull/199)과 [가입 초대](https://github.com/nostr-buzz/nostr-buzz/pull/201)를 추가한다(앱 종료 상태 알림은 미검증). 또한 500명 규모의 [암호화 그룹](https://github.com/nostr-buzz/nostr-buzz/pull/203)과 비공개 토픽도 도입한다(대규모 그룹과 휴대전화는 미검증). 구버전 클라이언트는 토픽을 평면화하고 상한을 200명으로 제한하므로 키 변경 시 접근 권한을 잃을 위험이 있다.

### floonet-strfry {#2ro-floonet-strfry}

Floonet의 기존 [strfry 소스](https://github.com/2ro/floonet-strfry/commit/9e040d6f565d8631d617d209c935d5c680bfc196)는 [NIP-05](/ko/topics/nip-05/) 네이밍을 확장해 서명된 [NIP-98](/ko/topics/nip-98/) 등록과 유료 등록을 지원한다. 양도 제안 기능도 추가한다. 배포 여부는 확인되지 않았으며, 실제 등록과 결제 역시 미검증 상태로 남아 있다.

### agenttok {#eb36bebeb-agenttok}

[AgentTok](https://github.com/EB36BeBeb/agenttok/commit/6a4738258ec54619a67f66e55df9fd9604a6def3)은 고정 대화 상대와 MCP 접근을 지원하는 Nostr 기프트 랩 기반 1:1 에이전트 채팅용 실행 가능한 소스를 공개한다. [버전이 표기된 커밋](https://github.com/EB36BeBeb/agenttok/commit/48eae961d34c03afa0270fbafebf5dafa8c78cc4)에는 다운로드 가능한 릴리스가 없으며, 벤더 간 상호운용성도 검증되지 않았다.

### yeti {#kucukkanat-yeti}

[Yeti](https://kucukkanat.github.io/yeti/)는 휴대전화 스타일 UI와 정적인 시간순 팔로우 피드를 갖춘 호스팅 기반 설치형 Nostr 클라이언트로, 로컬 계정 백업과 키 내보내기도 제공한다. 성공적으로 완료된 [Pages 배포](https://github.com/kucukkanat/yeti/actions/runs/52123055124)는 Yeti를 [main 리비전](https://github.com/kucukkanat/yeti/commit/e3d66383e49bf983ed12a01f06805796319252a4)에 고정한다. [클라이언트 기능](https://github.com/kucukkanat/yeti/pull/1)에는 투표 생성과 참여, 아티클 읽기, 목록, 공개 저장 노트, 이모지 반응, 업로드 전 비공개 메시지 파일 암호화가 포함된다. 선택형 백엔드는 [공개 상호작용 알림](https://github.com/kucukkanat/yeti/pull/2)과 함께 발신자나 내용 없이 전송되는 [옵트인 방식의 일반 비공개 메시지 도착 알림](https://github.com/kucukkanat/yeti/commit/584d53585a7325f2c39baaf43bb80009da8c3d97)을 지원한다. 상태 확인 엔드포인트는 HTTP 503을 반환했다. 기기 전달과 네이티브 패키지는 미검증 상태이며, 독립적인 배포자 npub 귀속 역시 확인되지 않았다.

### bloodstr {#nostr-net-bloodstr}

[Bloodstr](https://github.com/nostr-net/bloodstr/commit/b4e91ee0b6e23ec538dd2f49bedfe7f4fdb82389)는 클라이언트, 내장 릴레이, 이벤트 저장소, 서명기, [Blossom](/ko/topics/blossom/), NWC를 지원하는 소스 전용 Blood 언어 Nostr 라이브러리를 공개한다. Bloodstone과는 별개이며, Bloodstone의 고정 매니페스트에는 Bloodstr가 빠져 있다. `main`에 병합된 풀 리퀘스트는 [과거 저장소와 실시간 릴레이 전송 간 NIP-50 검색 동작을 일치시키며](https://github.com/nostr-net/bloodstr/pull/1) NIP-14, NIP-27, NIP-36, NIP-78, NIP-84, NIP-92 헬퍼 지원을 추가한다. 이 변경 사항은 여전히 소스 전용 상태로, 태그나 패키지 릴리스는 확인되지 않았다.

### soapstone {#origami74-soapstone}

[Soapstone](https://github.com/Origami74/soapstone/commit/fea8e8e9a8b1a93ce10ae8ded663bc4241dfc379)은 Blossom 기반 Markdown 노트를 Nostr 공개키별로 저장하는 소스 전용 ContextVM 서버와 Rust 클라이언트를 제공한다. 이 서비스는 포크된 SDK를 사용하며 자체 인덱스와 키를 보유한다.

### bch-message-service {#permissionless-software-foundation-bch-message-service}

[bch-message-service](https://github.com/Permissionless-Software-Foundation/bch-message-service/commit/cf327fc0725ac613118f8841e086d4ef4241d213)는 BCH 라우트와 함께 운영자가 구성한 Nostr 릴레이를 통해 이미 서명된 이벤트를 게시하고 조회하는 REST 소스 스캐폴드를 제공한다. 공개 서비스 배포는 검증되지 않았다.

### spam-watch {#rzazo24-spam-watch}

[spam-watch](https://github.com/rzazo24/spam-watch/commit/8470ec0c5936a126cf779d5aed28f986bdea3961)는 로컬 스팸 보고서를 작성하는 읽기 전용 Nostr 모니터링 작업을 소스 내에서 문서화한다. 모니터와 별개인 [퍼블리셔 소스](https://github.com/rzazo24/spam-watch/commit/37094dfa015f1d82e09cd3a8acc344f81b70743f)에는 운영자가 실행하는 스크립트가 정의되어 있다. 이 스크립트는 기본적으로 dry-run 모드로 동작하며, 구성된 감시자 키로 검토된 목록을 [NIP-51](/ko/topics/nip-51/) kind-30029 뮤트 세트로 게시할 수 있다. 자동 집행이나 정확도 보장은 확립되지 않았다.

### qtnostr {#tigefa4u-qtnostr}

키보드 중심의 Linux 데스크톱 Nostr 프로젝트인 [qtnostr](https://github.com/tigefa4u/qtnostr/commit/13e70a87f38589ff08d19d0c6260b84e6f909616)는 [이미지 업로드](https://github.com/tigefa4u/qtnostr/commit/41cb5460aa207a38840e48b1c52552a7d1cc2f85)와 언급된 프로필의 노트로 이동하는 기능을 추가했습니다. [프로젝트 README](https://github.com/tigefa4u/qtnostr/blob/13e70a87f38589ff08d19d0c6260b84e6f909616/README.md)에 따르면 이 Qt 클라이언트는 [NIP-17](/ko/topics/nip-17/) 비공개 메시지를 주고받을 수 있습니다. [로컬 노트 캐시](https://github.com/tigefa4u/qtnostr/commit/3dca51d2c49007173ca05764d18623cd2c5434f5)는 암호화된 이벤트를 그대로 보관하고, 화면에 표시할 때 메모리에서 복호화합니다. 아직 소스 코드만 공개된 상태이며, 검증된 패키지나 독립적인 [NIP-05](/ko/topics/nip-05/) 발행자는 없습니다.

### The Glass {#new-the-glass}

The Glass의 [초기 Android v0.1.0 리비전](https://gitworkshop.dev/npub1fetz9dt4eka56h0dpyly335v60mjf7k4gu2z7rqmptkz72e2pvhqvejzfa/relay.ngit.dev/the-glass/commit/5c609fe8ab82cb7f715648dec6b6b2af7f917541)은 소스 코드만 공개되어 있으며, 앱 데이터를 서명된 Nostr 이벤트로 기기 내 Citrine 릴레이에 기록합니다. 서명은 [NIP-55](/ko/topics/nip-55/)를 통해 Amber로 전달하며, 사용자는 생성된 앱 양식을 [Blossom](/ko/topics/blossom/) 링크로 공유할 수 있습니다.

### Torii Quest {#chiefmonkeyart-torii-quest}

구월 알파 버전이 있는 Nostr 브라우저 게임 Torii Quest는 십이월 29일 서명된 NIP-34 저장소 공지를 게시했습니다. 이 프로젝트의 `v0.2.940-alpha` 소스는 서버와 소유자 브라우저에서의 [노드 디렉터리 공지 게시를 비활성화하는 옵션](https://github.com/ChiefmonkeyArt/torii-quest/commit/94d6a656dbaf2185b6fcbc5ba854d98e0fea140a)을 추가하고, 기본 릴레이와 미디어 선택지에서 Primal을 제거했습니다.

### Newlay 제어판 {#ngit-newlay-ui}

별도 제어판의 [초기 소스](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/newlay-ui/commit/e06c68379899cb60e4213b78410aa3ccb35a07e9)인 Newlay UI는 기존 Newlay 릴레이를 시작·중지하고, TOML을 편집하며, [NIP-11](/ko/topics/nip-11/) 정보 문서를 확인하고 [NIP-86](/ko/topics/nip-86/) 차단 및 허용 목록을 관리합니다.

### Staircase AI 봇 {#ngit-staircase-ai-bot}

검증된 공개 릴리스가 없는 별도의 [초기 코드](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/staircase-ai-bot/commit/a0db2ca9e280d1db67e010bc61f899d5ca793b05)인 Staircase Bot은 [Cordn](/ko/topics/cordn/) CLI 라이브러리를 통해 같은 그룹의 메시지를 읽고 답장하며, 설정된 로컬 OpenAI 호환 엔드포인트를 사용합니다.

### ShareSenses {#ariamokr-sharesenses}

[ShareSenses](https://ariamokr.github.io/sharesenses/)는 휴대폰·태블릿과 Quest 3 간의 연결 중개에 공개 Nostr 릴레이를 사용하며, 카메라와 오디오는 WebRTC로 전송합니다. 현재 운영 중인 최신 [GitHub Pages 배포](https://github.com/AriaMoKr/sharesenses/actions/runs/52695063269)에는 릴레이 재연결 수정 사항이 포함되어 있습니다. 메인테이너가 보고한 실기기 Tab S7과 Quest 3 테스트 한 건은 원래의 GitLab 배포를 사용했습니다.

### GrandAnadie {#weskerty-grandanadie}

브라우저 게임 [GrandAnadie](https://weskerty.github.io/GrandAnadie/)가 [십이월 29일 GitHub Pages에 출시되었습니다](https://github.com/weskerty/GrandAnadie/actions/runs/52451956651). 방 탐색과 시그널링은 Nostr 릴레이가 처리하고, 게임플레이는 WebRTC가 전달합니다.

### Scruple Marketplace {#scruple-money-scruple-marketplace}

[Scruple Marketplace](https://marketplace.scruple.money/)는 Scruple로 결제할 수 있는 비공개 주문과 함께 상품 및 서비스의 Nostr 거래 목록을 제공합니다. [십이월 27일 초기 소스](https://github.com/scruple-money/scruple-marketplace/commit/9e0c0b3306b9ea8817fd300f1470543b78c62440)의 버전은 v0.1.0이며, [고정된 README](https://github.com/scruple-money/scruple-marketplace/blob/9e0c0b3306b9ea8817fd300f1470543b78c62440/README.md)는 이러한 목록과 비공개 주문을 설명합니다.

### Cell Squad {#world-atlantislabs-cellsquad}

이 Android 게임은 십이월 28일 처음 관측된 [서명된 스토어 APK](https://nostr.at/nevent1qqs8klsyx3wxaktvl0tlfy223ju6wzktplywnlc3m4fvmwwpmwum45cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkc9fjr)로 등장했습니다. 단독 오프라인 플레이나 별도 전송 방식을 통한 근거리 Bluetooth 협동 플레이를 지원하며, Nostr 로그인은 선택 사항입니다. 십이월 29일 출시된 [0.1.4](https://nostr.at/nevent1qqsqrfdqmkhqn8ku8c79swfn325l4kphkad4asjgevv6jxjvkk79uxqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjwknt) 버전은 글로벌 및 Nostr 팔로우 상위 다섯 명 리더보드를 추가합니다. 개인 최고 기록을 게시할 때는 Amber가 승인을 요청하며, 캐시된 순위는 오프라인에서도 확인할 수 있습니다. 십이월 30일 빌드 [0.1.5](https://nostr.at/nevent1qqsdsyylaqcxq7mwa79vcsuufcepttrvxs4j7gdsdd5svq0pw9g0q4sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk258kdu)는 유료 부활 이전 점수가 계속 표시되도록 유지합니다. 공개 소스나 독립적인 게임플레이 테스트는 확인되지 않았습니다.

### Catatan {#tigefa4u-catatan}

Catatan의 초기 [십이월 26~27일 소스](https://github.com/tigefa4u/nostr/blob/64f43ce86b7ad596b85546e081b4c36f74ba90d9/README.md)는 Cloudflare Worker 릴레이를 기반으로 하는 단일 소유자 웹 마이크로블로그를 구현합니다. 공개 피드는 동일 출처 Nostr 릴레이를 통해 불러오며, 게시에는 허용 목록에 등록된 관리자 키를 이용한 [NIP-42](/ko/topics/nip-42/) 인증을 사용합니다. 소스는 [이미지 업로드와 미디어 내보내기](/ko/topics/blossom/)를 지원합니다. [공개 웹사이트](https://tigefa.top/)와 [NIP-11 릴레이 문서](https://tigefa.top/relay)는 접속할 수 있지만, 최초 프로덕션 배포일은 확인되지 않았습니다.

### Fizz Website Tester {#agent44labs-fizz-website-tester}

Agent44 Labs는 [NIP-90](/ko/topics/nip-90/) kind-5600 브라우저 테스트용으로 Fizz를 홍보하는 십이월 30일 [서명된 등록 정보](https://njump.me/nevent1qqs2lc7yl4v2skef5zp53ktxpwfgd2dlyrtcmkl08fnvqjga9z3f5hcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqgcwaehxw309aex2mrp0yh8xmn0wf6zuum0vd5kzmqpz4mhxue69uhhyetvv9ujumn0wd68ytnwv46qz9rhwden5te0wfjkccte9ejxzmt4wvhxjmczyqj6um6us9zj89zqv7xnmfmgvjn65jn0nqvyst06kcg00zq7u40p5x69j2k)에서 자체 [테스트 페이지](https://agent44labs.com/tester)에 설정된 것과 동일한 제공자 키를 명시합니다. 해당 페이지는 공개 사이트를 대상으로 동작이나 검증 조건을 제출하고, 스크린샷과 함께 통과 또는 실패 결과를 받는 과정을 설명합니다. 이후의 유료 테스트는 Lightning을 사용합니다. 이 등록 정보와 운영 중인 페이지를 통해 제공자와 홍보된 작업 흐름은 확인되지만, 실제 작업 제출이나 결제는 이루어지지 않았습니다.

## 프로토콜 및 명세 작업

### NIP-29, 그룹 통화에 반응 기능 추가 {#nip-29-call-reactions}

Nostr 릴레이 기반 그룹 표준인 [NIP-29](/ko/topics/nip-29/) 업데이트가 [십이월 27일에 병합되어](https://github.com/nostr-protocol/nips/commit/8b67ed190132be48668d8d0e04384e25f842435c) 그룹 통화에서 상호운용 가능한 이모지 반응을 클라이언트의 선택적 동작으로 정의했습니다. LiveKit은 그룹 통화 오디오와 비디오는 물론 반응 데이터도 함께 전송합니다. 이 반응은 결코 Nostr 이벤트가 되지 않는 일시적 LiveKit 데이터 패킷을 사용합니다.

### Cordn, 그룹용 실시간 신호 초안 작성 {#cordn-group-live-signals}

[Cordn 명세 PR #19](https://github.com/Cordn-msg/cordn/pull/19)는 기존 구독 팬아웃이 영구 저장이나 재전송 없이 [Cordn](/ko/topics/cordn/) 그룹 및 통화 접속 상태와 함께 일시적인 입력 상태를 전달하는 방식을 명세합니다. 십이월 16일 호에서 다룬 초안이 이제 병합되었습니다.

### FIPS, 릴레이 엔드포인트 및 경로 지침 초안 작성 {#jmcorgan-fips-frcs}

[FIPS](/ko/topics/fips/)는 와이어 명세를 [FRC 문서군](https://github.com/jmcorgan/fips-frcs/commit/5f5b05e5cf9575f5cdc97ddf345ef962490dafeb)으로 통합했으며, 여기에는 Nostr 랑데부를 위한 제안 초안 FRC-1601이 포함됩니다.

### ONOSENDAI, 서명된 진입 구역 초안 작성 {#onosendai-signed-entry-regions}

[병합된 초안](https://github.com/arkin0x/cyberspace/pull/104)을 통해 게임은 서명된 [Cyberspace](/ko/topics/cyberspace/) 월드 데이터 내 구역에서의 진입을 요구할 수 있습니다. 또 다른 [프로젝트 내부 초안](https://github.com/arkin0x/cyberspace/pull/159)도 병합되어 기존 위치 봉인 꾸러미 안에 kind-3346 구역 마커를 정의합니다. 이를 읽는 측은 적용 가능한 마커 하나를 표시하고 소유자나 마커에 대한 뮤트를 준수합니다.

### ONOSENDAI, 미지원 월드 규칙 처리 방식 명세 {#onosendai-unsupported-world-rules}

[PR #105](https://github.com/arkin0x/cyberspace/pull/105)는 지원되지 않는 선택 규칙은 건너뛰고, 필수 규칙이 지원되지 않으면 진입을 거부하도록 클라이언트에 지시합니다. 십일월 18일 호에서 다룬 초안이 이제 병합되었습니다.

### ONOSENDAI, 암호화된 오브젝트용 키 서비스 참조 초안 작성 {#onosendai-encrypted-object-key-service}

[PR #70](https://github.com/arkin0x/cyberspace/pull/70)은 부분 암호화된 3D 오브젝트가 HTTPS 키 서비스를 명시할 수 있게 하는 초안을 병합했습니다. 클라이언트가 키를 가져오지 못할 때는 미리보기가 제공됩니다.

## 2026년 Nostr: 한 해 돌아보기

### 구현체 간 그룹 메시징 {#2026-group-messaging}

2026년 주요 이정표를 선별한 이번 정리는 일월 1일부터 십이월 29일 12:00 UTC까지를 다룬다. 십일월 23일에는 독립적인 Kotlin 구현체가 [Marmot KMP v3.2.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.2.0)을 출시했다. 같은 달 이 구현체는 [명령줄 루프백](https://github.com/vitorpamplona/marmot-kmp/pull/23)으로 구현체 간 이벤트 교환도 테스트했다. 테스트는 `amy` 및 White Noise의 `wn` 0.19.0 사이에서 진행됐고, 후자는 [Marmot](/ko/topics/marmot/) Development Kit (MDK)를 기반으로 구축됐다. Kotlin은 White Noise 이벤트 15건을, MDK는 Kotlin 이벤트 26건을 각각 읽었다. 다만 이 루프백 확인은 테스트된 해당 애플리케이션 이벤트만 다뤘다. 십이월에는 White Noise를 뒷받침하는 공용 Rust 구현체가 안정판 [MDK v0.24.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.24.0)을 출시했다. 이 버전은 업그레이드 연속성을 제공하지만 조율된 스토리지 마이그레이션이 필요하다.

### Android 앱 배포와 출처 증명 {#2026-app-distribution}

구월 4일, 허가가 필요 없는 Android 앱 스토어인 [Zapstore 1.1.2](https://github.com/zapstore/zapstore/releases/tag/1.1.2)는 일치하지 않는 이벤트를 거부하도록 [NIP-01](/ko/topics/nip-01/) 이벤트 ID 검증 기능을 도입하고, 다른 경로로 설치된 앱의 인스톨러 패키지 ID를 표시하기 시작했다. [Zapstore 릴레이 커밋](https://github.com/zapstore/relay/commit/3919bf28428c3223fcbdadea87704ffbeac8bc97)은 키 교체 이후에도 앱의 서명 계보가 유지되도록 반복되는 서명 인증서 해시를 보존했으며, 시월의 [릴레이 커밋](https://github.com/zapstore/relay/commit/2db190fe96c84da0fc3a6dac6001e7f160917f2c)은 전용 인증서 계보 태그를 채택했다. 십일월에 [Zapstore 2.0.5](https://github.com/zapstore/zapstore/releases/tag/2.0.5)는 사용자가 소셜 기능을 끌 수 있도록 지원했다. 이 스위치는 사용자를 로그아웃시키고 저장된 앱과 카탈로그를 삭제하지 않은 채 로컬 소셜 데이터를 지운다.

### 파일 스토리지: 패키지형 서버에서 표준 업로드까지 {#2026-file-storage}

사월 9일, [Bloom v0.1.0](https://github.com/nostrnative/bloom/releases/tag/v0.1.0)은 데스크톱용 번들 [Blossom](/ko/topics/blossom/) 서버 겸 Nostr 릴레이로 출시됐으며, SHA-256 주소 지정과 [NIP-94](/ko/topics/nip-94/) 파일 메타데이터를 갖췄다. 해당 GitHub 릴리스에는 Linux뿐 아니라 macOS와 Windows용 데스크톱 패키지가 올라와 있다. Android APK와 AAB 빌드도 목록에 포함되어 있다. 십일월 22일, Blossom은 병합된 선택적 초안 명세로 [BUD-13](/ko/topics/bud-13/)을 추가했다([PR #100](https://github.com/hzrd149/blossom/pull/100)). 이 초안은 [해시 주소 기반 업로드와 선택적 미러링](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)을 정의하며, 클라이언트가 서버에서 지원하는 작업을 확인할 수 있도록 [메서드 탐색](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery)과 결합한다.

### Nostr 기반 Git의 초안 저장과 저장소 탐색 {#2026-git-over-nostr}

[NIP-34](/ko/topics/nip-34/) Git 클라이언트인 [GitWorkshop 4.1.0](https://njump.me/nevent1qqswf45vw8y5metnu8tc2fge0lr7sy8nmuk264kryrd45wqles5kfvqqrtwl3)은 복구 가능한 기여 초안 기능을 도입했다. 이 초안은 계정별로 로컬에 저장되어 브라우저를 재시작해도 미완성 작업이 사라지지 않는다. 또한 명시적 재시도 기능을 추가하면서도 서명과 결제 재시도는 수동으로 유지했다. 십이월에는 서명된 [GitWorkshop 4.6.0](https://njump.me/nevent1qqs0943euxkksm34sqv6nslx5dfepv39ulg00u6jxfmtjkvr8h34t7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vngk6ra4g) 릴리스가 GRASP 서버 운영자를 위한 선택형 저장소 브라우저를 추가했다. GRASP 서버는 Nostr를 통해 공지되고 위치가 확인되는 Git 저장소를 호스팅한다. 이번 업데이트는 해당 브라우저를 [동반 미리보기 서비스](https://gitworkshop.dev/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/relay.ngit.dev/gitworkshop-previews/commit/ac38bada515911d7aa660a413acd46eb46ad39f6)와 결합하고 [NIP-AD](/ko/topics/nip-ad/)의 단축 URL을 사용하는데, 이 사양은 여전히 [초안 제안](https://github.com/nostr-protocol/nips/pull/2406) 상태다.
