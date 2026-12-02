---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**이번 주:** [Satori Desktop](#letdown2491-satori-desktop)은 각 초안을 별도의 암호화된 event로 동기화합니다. [GRAIN](#0ceanslim-grain)은 다중 필터 relay 요청의 각 필터에 개별 limit을 적용합니다. [White Noise](#marmot-protocol-mdk)는 CLI와 데몬에 원격 서명 기능을 추가합니다.

## 주요 소식

### Satori Desktop 0.15.0, 초안을 암호화된 NIP-37 event로 동기화 {#letdown2491-satori-desktop}

11월 29일 출시된 Satori Desktop 0.15.0은 초안을 각각 개별적으로 암호화된 [NIP-37](/ko/topics/nip-37/) event로 동기화합니다. 여러 곳에서 동시에 편집하면 두 버전을 모두 보존하며, 안전하게 편집할 수 없는 초안은 읽기 전용 모드로 엽니다. 계정에 `kind 10013` 비공개 relay 목록이 있으면 Satori는 초안을 해당 relay로만 전송합니다. 이번 릴리스는 초안이 로드되기 전에 초안을 지울 수 있었던 빈 작성기의 저장 경로도 교체했습니다. [Satori Desktop 릴리스](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4, 각 REQ 필터에 개별 limit 적용 {#0ceanslim-grain}

11월 30일에 나온 GRAIN 0.8.4는 [NIP-01](/ko/topics/nip-01/) `limit`를 다중 필터 `REQ`의 각 필터에 `max_limit`까지 개별 적용합니다. 이로써 0.8.3에서 검색 limit을 공유하는 바람에 뒤쪽 필터가 결과를 받지 못하던 문제가 해결되었습니다. 교체 가능(replaceable) 또는 주소 지정 가능(addressable) event가 이미 새 버전으로 대체된 경우, relay는 이제 `OK` `false`로 응답하면서 `duplicate:` 사유를 함께 반환하며, 삭제된 event는 계속 차단됩니다. 또한 GRAIN은 연결 쓰기를 일괄 처리하고, 활성 구독을 작성자, kind, tag별로 인덱싱합니다([GRAIN 0.8.4 릴리스](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat, NIP-17 DM 추가 및 메시 핸드오프 수정 {#permissionlesstech-bitchat}

11월 30일 출시된 Apple 플랫폼용 [Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0)은 표준 [NIP-17](/ko/topics/nip-17/) 다이렉트 메시지를 전송하고, 연결된 기기를 위해 발신자 본인용 사본을 보관합니다. 이어 12월 1일 출시된 [버전 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1)은 Bluetooth Low Energy에서 Nostr로 넘어가는 DM 핸드오프 문제와 relay 팬아웃 문제를 수정했습니다. 12월 2일의 [소스 수정](https://github.com/permissionlesstech/bitchat/pull/2149)에서는 Primal 서버가 거부했던 암호화 업로드를 받아 주는 기본 [Blossom](/ko/topics/blossom/) 서버로 폴백하도록 바뀌었습니다. 단, 사용자 지정 서버를 설정한 경우에는 계속 그 서버만 사용합니다.

### Rust Nostr Dev Kit, 보안 수정 네 건 배포 {#nostrdevkit-nostr}

Rust Nostr Dev Kit은 11월 28일 패치된 crate를 게시했으며, 업데이트하는 애플리케이션에는 보안 수정 네 건이 적용됩니다. `nostr` 0.45.8은 NIP-05 이름 및 도메인 검증을 강화했고([NIP-05 검증 보안 권고](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)), `nostr-sdk` 0.45.7은 내장 relay에서 gift-wrap된 DM에 NIP-42 접근 제어를 적용합니다([내장 relay 접근 보안 권고](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4는 NIP-46 응답이 페어링된 서명자에서 온 것만 받아들이도록 묶어 둡니다([NIP-46 응답 바인딩 보안 권고](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Compass #50에서 다룬 0.45.2 릴리스에 이어, `nostr-browser-signer-proxy` 0.45.3은 토큰 처리 문제를 수정하고 호스트 및 origin 검증을 추가했습니다([브라우저 서명자 프록시 보안 권고](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### White Noise CLI와 데몬, NIP-46 원격 서명 추가 {#marmot-protocol-mdk}

12월 1일의 [MDK 0.20.0 안정판 소스 릴리스](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0)는 `wn` 명령줄 클라이언트와 `wnd` 데몬에 [NIP-46](/ko/topics/nip-46/) 원격 계정 지원을 추가합니다([병합된 구현](https://github.com/marmot-protocol/mdk/pull/3816)). `wn`는 사용자의 개인 키를 가져오지 않고도 승인된 원격 서명자를 사용할 수 있으며, `wnd`는 재시작 후 저장된 원격 계정을 각각 독립적으로 재개합니다. Apple XCFramework는 이제 정적 라이브러리 슬라이스를 포함해 배포됩니다. [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0)을 업데이트하는 Apple 앱이 SDK의 개인정보 보호 선언을 빌드에 계속 포함하려면, 버전이 맞는 Swift 래퍼와 개인정보 보호 파일이 필요합니다.

## 태그된 릴리스

### Nostream 3.17, 옵트인 NIP-43 멤버십 목록 게시 {#cameri-nostream}

11월 28일 출시된 Nostream 3.17.0은 옵트인 방식의 [NIP-43](/ko/topics/nip-43/) 멤버십 목록을 추가합니다. 서명된 `kind 13534` event는 가입, 탈퇴, 수락된 vanish 요청이 있을 때마다 갱신되며, 최대 10,000개 항목까지 담을 수 있습니다. [NIP-70](/ko/topics/nip-70/) 보호 tag로 제출이 제한되며, 독자는 목록에 오른 키를 볼 수 있습니다. 버전 3.17.1은 갱신 인보이스가 생성될 때도 입장 허가 상태와 vanish 상태를 유지합니다. [멤버십 목록 구현](https://github.com/cameri/nostream/pull/1199), [3.17.1 릴리스](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### Amber 7.0.0-pre6 사전 릴리스, 데스크톱 승인 요청을 앱별로 묶어 표시 {#greenart7c3-amber}

Android와 데스크톱용 서명 앱 Amber가 11월 27일 사전 릴리스 7.0.0-pre6을 게시했습니다. [relay별 공유 구독 수정](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber)이 들어간 첫 공개 빌드입니다. 데스크톱에서는 이제 승인 요청이 앱과 메서드별로 묶여 한꺼번에 도착하며, 사용자는 요청마다 따로 결정하거나 섹션 전체를 한 번에 결정할 수 있습니다. `amber switch-relays` 명령은 서명자가 반환한 relay를 페어링된 CLI 프로필에 저장합니다. 이번 사전 릴리스는 Android와 데스크톱에서 재연결이 지나치게 잦던 문제와 Tor 클라이언트가 종료되지 않고 남아 있던 문제도 수정했습니다. [Amber 사전 릴리스 노트](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7, 재연결 후 NIP-46 요청 재시도 {#mptfire-wisp}

Wisp의 Android 포크인 Fire Wisp가 12월 1일 1.3.7을 출시했습니다. 재연결 후에는 처리 중이던 [NIP-46](/ko/topics/nip-46/) 요청을 다시 시도하며, 구독 경쟁 상태(race) 문제도 수정했습니다. 또한 Tor 환경에 맞게 타임아웃을 조정하고, 서명자 오류를 앱 흐름 안에서 보여 줍니다. 피드와 DM의 링크 미리보기는 이제 기본적으로 꺼져 있으며, Tor 모드에서 이 기능을 켜면 Tor를 고려한 방식으로 미리보기를 가져옵니다. [Fire Wisp 1.3.7 릴리스 노트](https://github.com/mptfire/wisp/releases/tag/v1.3.7)에 따르면 공개 [Blossom](/ko/topics/blossom/) 서버로 자동 폴백하는 기능이 제거되어, 업로드할 때는 설정된 서버의 오류가 그대로 표시됩니다.

### Sidecar 1.19.4, 브라우저 탭에 열린 노트에 답글 작성 지원 {#dmnyc-sidecar}

Sidecar 브라우저 확장 프로그램은 11월 30일 [버전 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3)에서 Profile 탭에 공개 뮤트 목록과 비공개 뮤트 목록을 추가했습니다. 12월 2일 출시된 [버전 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4)에서는 웹 클라이언트 탭에 열려 있는 노트에 답글을 달 수 있으며, 이때 [NIP-10](/ko/topics/nip-10/) root tag와 reply tag가 자동으로 채워집니다. 작성기에서 계정을 전환해도 작성 중인 텍스트가 사라지지 않으며, **Check my note**는 게시된 노트를 가지고 있는 쓰기 relay를 보여 줍니다. 발신 event 참조에는 relay 힌트와 대상 작성자의 pubkey를 포함할 수 있습니다.

### Flotilla 1.16.0, 소셜 피드 확장 {#coracle-social-flotilla}

Flotilla는 Nostr 스페이스와 채팅을 위한 클라이언트이며, 11월 26일 버전 1.16.0이 출시되었습니다. 이제 소셜 피드에서 내가 팔로우하는 계정이 좋아요, 리포스트 또는 zap한 게시물도 볼 수 있습니다. 프로필 페이지에는 이제 사용자가 스페이스에 올린 게시물도 표시되며, 노트 링크를 눌러 전체 스레드를 열 수 있습니다. [Flotilla 1.16.0 릴리스 노트](https://github.com/coracle-social/flotilla/releases/tag/1.16.0)에 따르면 짧은 페이지에서도 더 이상 방 기록이 사라지지 않습니다.

### Citrine 3.3.5, Android에서 백그라운드 활동 감소 {#greenart7c3-citrine}

Android용 개인 relay인 Citrine이 11월 27일 3.3.5를 출시했습니다. 이번 버전은 WebSocket keepalive 간격을 5초에서 60초로 늘렸습니다. 번들된 Tor 클라이언트는 더 이상 유휴 회로를 미리 만들어 두지 않고, 패딩을 덜 사용하며, relay가 종료될 때 함께 종료됩니다. 로그는 일괄 처리하고, 유지 관리 작업은 덜 자주 실행되도록 예약합니다. [Citrine 3.3.5 릴리스 노트](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0, 재시작 후에도 통계와 디렉터리 스냅샷 유지 {#hzrd149-nsite-gateway}

11월 27일 출시된 nsite Gateway 3.8.0은 사이트별·작성자별 통계를 SQLite에 저장합니다. 이 저장소는 언제든 지워도 되는 relay 캐시와 분리되어 있습니다. 마지막 디렉터리 스냅샷도 저장하므로, 재시작 후 relay 동기화가 진행되는 동안에도 디렉터리 페이지를 불러올 수 있습니다. 이제 `/health` 엔드포인트가 개수를 보고하고, `STATS_PATH`로 영구 데이터의 저장 위치를 지정할 수 있습니다. [nsite Gateway 3.8.0 릴리스 노트](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0)에 따르면 마이그레이션 후 다운그레이드하면 카운터 기록이 0부터 다시 시작됩니다.

### Hashtree의 TypeScript 어댑터, 서명된 event 아카이브와 relay를 함께 조회 {#mmalmi-hashtree}

11월 30일 출시된 [Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3)은 Git 원격 헬퍼에서 Blossom 읽기와 ref 게시를 일괄 처리합니다. 표준 Blossom 서버에서는 개별 요청 방식으로 되돌아갑니다. 12월 2일에 나온 TypeScript 런타임 [0.5.57 릴리스](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57)에서는 공개 쿼리와 구독이 일반 Nostr 필터로 서명된 기본 Hashtree event 아카이브를 relay와 함께 읽을 수 있습니다. [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58)은 가장 느린 relay를 기다리지 않고도 아카이브의 서명된 인덱스 루트 탐색을 마칠 수 있습니다.

### White Noise 데스크톱, 기본 사라지는 메시지 타이머와 메시지 재전송 추가 {#marmot-protocol-whitenoise-linux}

11월 27일 나온 White Noise Linux 데스크톱 릴리스에서는 새 채팅에 적용할 기본 사라지는 메시지 타이머를 설정할 수 있고, 전송에 실패한 메시지를 다시 보낼 수 있습니다. 답장에서 투표와 스티커도 인용할 수 있습니다. 11월 26일 안정 빌드에는 로컬에 저장된 연락처 메모와 사진, 그리고 대화별 relay 세부 정보가 추가되었습니다. [v2026.11.27-build.2 릴리스](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2)와 [v2026.11.26-build.1 릴리스](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1)에 적힌 대로 이 빌드는 Linux 데스크톱 앱에 해당합니다. 이 앱은 모바일 클라이언트와 별도로 배포됩니다.

### Nostr Navigator 0.48.7, 프로토타입 White Noise Companion 패널 제공 {#imattau-ncc-browser}

11월 29일 출시된 Nostr Navigator 0.48.7에서는 White Noise Companion 확장 기능으로 Marmot 채팅 프로토타입을 설치할 수 있습니다. 이전 버전 0.44.4에서는 대화를 별도의 White Noise 앱으로 넘겼습니다. 메인테이너는 격리된 에뮬레이터에서 White Noise Android와 그룹 초대 1건, 인용 메시지 주고받기 1회를 기록했습니다. 설정(Settings)의 확장 기능(Extensions)에서 설치할 수 있습니다. 다중 기기 페어링과 멤버 목록(roster)·기록 동기화는 이 프로토타입에 포함되지 않습니다. [데스크톱 릴리스](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [에뮬레이터 테스트](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [남은 제한 사항](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0, WebAssembly 런타임을 브라우저 워커로 이전 {#qntx-marmot}

11월 30일 출시된 qntx의 Marmot 라이브러리 0.6.0은 WebAssembly 런타임을 UI 스레드에서 브라우저 워커로 옮기고, 타입이 지정된 그룹 관리(moderation) 기능을 추가했습니다. 첨부 파일을 바이너리 데이터로 런타임에 넘기는 작업은 직전 0.5.0 릴리스에서 이미 시작되었습니다. [라이브러리 릴리스](https://github.com/qntx/marmot/releases/tag/v0.6.0), [브라우저 워커 구현](https://github.com/qntx/marmot/pull/72)

### Quartz, 미리 준비해 둔 서명자 페이로드를 승인 단계로 전달 {#vitorpamplona-quartz}

11월 28일 출시된 Kotlin 라이브러리 Quartz 2.32.0은 NIP-34 Git 클라이언트를 여러 플랫폼 타깃으로 확장합니다([Quartz v2.32.0 릴리스](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). 11월 30일 출시된 2.33.0에서는 Android NIP-55 요청의 대용량 페이로드가 이미 준비되어 있다면, 호환되는 서명자를 쓸 때 그 참조를 백그라운드 요청에서 대화형 승인 단계로 넘길 수 있습니다. 그러면 서명자가 같은 데이터를 다시 전송하지 않아도 됩니다([Quartz v2.33.0 릴리스](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [서명자 페이로드 전달 풀 리퀘스트](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce, 동기화별로 relay 인증 범위 지정 {#hzrd149-applesauce}

TypeScript 툴킷 Applesauce가 11월 30일 npm 릴리스를 배포했습니다. `applesauce-relay` 7.2.0은 이미 수락된 relay 인증 신원을 여러 작업에서 계속 사용합니다. 동기화마다 별도의 인증 한도를 주고, 보호된 relay용 `receiveFilter`도 따로 추가했습니다. `applesauce-extra` 7.4.1은 gift-wrap 및 레거시 DM 기록을 가져올 때 호출자가 지정한 셀렉터를 그대로 유지합니다. 이 변경은 불필요한 신원 확인 요청(challenge)을 줄이고, 가져온 기록에 관련 없는 event가 섞이지 않도록 하기 위한 것입니다([relay 인증 범위 커밋](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [npm의 applesauce-relay 7.2.0](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama, 서명된 결과를 남기는 체스 추가 {#formstr-hq-nostr-polls}

11월 29일 출시된 Pollerama 2.5.0에 체스가 추가되었습니다. 로컬에서 두거나 Nostr를 통해 둘 수 있으며, 결과에는 서명이 붙고 Elo 레이팅은 클라이언트가 계산합니다. 검증자는 서명된 결과 하나만으로 판을 재현해 체크메이트나 규칙에 따른 무승부를 확인할 수 있습니다. 기권과 합의 무승부에는 두 플레이어 모두의 서명이 필요합니다. 비공개 초대 링크에는 수를 암호화하는 키를 담을 수 있습니다. 레이팅이 반영되는 결과를 게시하면 이 키가 공개되어 다른 사람도 대국을 재현할 수 있습니다([Pollerama v2.5.0 릴리스](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0, 결제 전 확인 및 미디어 자동 로드 제한 {#letdown2491-satori-android}

12월 2일 출시된 [Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0)은 Follows를 기본 피드로 바꾸고 For You를 없앴습니다. 클라이언트는 로컬 네트워크 주소나 일반 HTTP에서 오는 이미지와 미리보기를 차단합니다. DM의 사진은 사용자가 탭해야 불러옵니다. 결제 전에는 인보이스를 확인하고, 리포스트와 zap 영수증은 화면에 표시하기 전에 확인합니다. 익명 모드에서는 대기 중인 요청을 포함해 어떤 요청에서도 계정의 공개 키가 relay에 노출되지 않습니다.

### KithMoot 데스크톱, 사라진 저장된 방 문제 진단 {#forgesworn-kithmoot}

12월 2일 나온 KithMoot 데스크톱 릴리스들에는 저장된 방이 보이지 않을 때 쓸 수 있는 도움 기능이 추가되었습니다. [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204)는 **Run diagnostics**(진단 실행)를 추가했습니다. [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205)부터는 빈 채팅(Chats) 화면에서도 이 기능으로 로그인된 계정과 저장된 방 북마크를 점검할 수 있습니다. 계정이나 서명자 접근이 복구되면 **Retry room sync**(방 동기화 재시도)로 복구된 방을 다시 불러올 수 있습니다. [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206)은 relay가 빈 북마크 레코드를 돌려줘도 저장된 방을 불러옵니다. 이전에는 이 상황에서 원인과 맞지 않는 서명자 복호화 오류가 표시되었습니다.

### Self-Sown 1.1.0, Android에서 Nostr 로그인 방식을 한곳에 모아 {#shopstr-eng-self-sown}

[Self-Sown의 Android 1.1.0 릴리스](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0)는 판매자에게 이메일, Google, Apple, Nostr를 각각 별도의 선택지로 제공합니다. Nostr를 선택하면 키 가져오기, 원격 서명자 연결, 새 판매자 키 생성 중 하나를 고를 수 있습니다. [릴리스 소스](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b)에는 모바일 OAuth 핸드오프도 추가되었습니다. 12월 2일 릴리스는 GitHub에서 서명된 APK와 앱 번들을 제공합니다.

### My Signet 0.33.0, 원격 서명자 복구 개선 {#forgesworn-signet-app}

12월 2일 출시된 [My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0)은 다른 앱에서 넘어온 [Nostr Connect](/ko/topics/nip-46/) 링크와 QR 코드를 열 수 있습니다. [서명된 Zapstore 릴리스 노트](https://zapstore.dev/apps/app.mysignet)에 따르면, 이 앱은 휴대폰을 더 이상 인식하지 못하는 Heartwood 서명자와 다시 페어링하면서 기존 신원과 로컬 데이터를 그대로 유지할 수 있습니다. 또한 이제 앱이 페어링 코드가 거부된 이유를 설명해 줍니다.

### ZephCore-BitChat, MeshCore와 근처 Bitchat 휴대폰을 연결하는 브리지 {#jooray-zephcore-bitchat}

11월 26일 출시된 [ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat)는 Zephyr 기반 브리지의 첫 공개 펌웨어로, 근처의 Bitchat 휴대폰이 MeshCore와 #mesh 공개 채널 메시지를 주고받을 수 있게 해 줍니다. MeshCore 컴패니언은 USB 또는 UART로 연결되고, 휴대폰은 Bluetooth Low Energy로 연결됩니다. 선택 사항인 지역 범위 지정 기능을 사용하면 브리지가 해당 메시지를 중계하는 범위를 제한할 수 있습니다. 메인테이너는 Heltec 기기 한 대에서 CLI와 Android 앱을 사용해 엔드투엔드 검증을 마쳤다고 밝혔습니다. 나머지 타깃은 빌드 및 호스트 테스트 검사를 거쳤습니다.

### nostr-status-lastfm, 현재 재생 소스로 ListenBrainz 추가 {#mattn-nostr-status-lastfm}

11월 27일 출시된 [nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23)은 Last.fm에 더해 [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26)를 또 하나의 현재 재생(now-playing) 소스로 추가합니다. 이 작은 셀프 호스팅 도구는 플레이어에서 현재 재생 중인 트랙을 Nostr [kind 30315 status event](/ko/topics/nip-38/)로 게시하며, 이를 대시보드나 프로필 상태 표시에 활용할 수 있습니다. 이번 릴리스는 Linux, macOS, Windows용 빌드를 제공합니다.

## 개발 중

### few.chat, 피어가 누락된 MLS 그룹 변경 사항을 다시 보낼 수 있도록 지원 {#941design-few-chat}

few.chat은 브라우저용 Marmot 클라이언트입니다. 11월 30일자 소스 변경은 아직 릴리스에 포함되지 않았습니다. 일반 relay 기록에 서명된 원본 MLS 그룹 변경 사항이 없을 때, 피어가 공통으로 설정한 relay를 통해 이를 보낼 수 있게 합니다. 이를 제공하는 피어는 최대 다섯 개의 전환(transition)을 보관하며, 요청자의 시작 상태가 필요합니다. 새 그룹 프로필은 호환되는 클라이언트를 필요로 하고, 새 프로필로 그룹에 참여하면 다운그레이드가 안전하지 않게 되며, 기존 그룹은 이전 프로필을 그대로 유지한다고 [복구 커밋](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2)과 [프로젝트 변경 로그](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md)에 기록되어 있습니다.

### BitPolito Hub, Marmot 기반 사무실 재실 표시와 도어벨 요청 추가 {#giancpl-bitpolito-app}

11월 26일, BitPolito Hub 소스는 네이티브 Android 팀 협업 앱에 MarmotKit을 추가하여 사무실 재실 상태 공유와 도어벨 요청 기능을 도입했습니다. 사무실에 있는 구성원이 요청을 확인하면, 도착한 구성원이 출입을 최종 확인합니다. 브라우저 미리보기는 이 흐름을 시뮬레이션합니다. [MarmotKit 커밋](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700)과 [프로젝트 README](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md)에 따르면, 실제 Android 기기에서의 백그라운드 및 relay 동작은 아직 파일럿을 기다리는 중이었으며, 이 작업에는 아직 tag가 없습니다.

### NostrAuction, 블록 높이 경매에 마지막 블록 알림 추가 {#thebutterzone-nostrauction}

NostrAuction은 11월 25일 첫 공개 NIP-34 서명 저장소 공지를 게시했습니다. 11월 28일 소스 업데이트에서는 페이지가 포그라운드에 있고 블록 높이 경매에 블록이 하나 남았을 때 재생되는 선택적 알림음을 추가했습니다. 웹 뷰어는 노트에 달린 kind 1 및 kind 1111 답글을 추적하고, Mempool WebSocket에서 블록 높이를 읽어옵니다. [알림 커밋](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba)과 [서명된 저장소 공지](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr)에 따르면, 이 프로젝트에는 tag된 릴리스가 없으며 클라이언트에서 서명을 독립적으로 검증하지 않습니다.

### Amethyst, Git 받은편지함과 공유 단어 뮤트 추가 {#vitorpamplona-amethyst}

Amethyst의 Git 대시보드는 [Needs you 받은편지함](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c)을 첫 화면으로 엽니다. 이 받은편지함은 보는 사람이 관련된 열린 상태의 비초안(non-draft) 항목 가운데, 그 사람의 마지막 행동 이후 다른 사람이 행동한 항목을 강조 표시합니다. 해당 항목에 조치를 취하면 읽음으로 표시됩니다.

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942)를 사용하면 단어 목록을 게시하고 구독할 수 있습니다. 구독한 단어와 일치하는 게시물은 숨겨집니다. Amethyst는 각 사용자의 구독 정보를 NIP-44로 암호화합니다. 두 변경 사항 모두 Amethyst 소스에 반영되어 있으며 앱 릴리스를 기다리고 있습니다.

### Alby Hub, 만료된 지갑 요청 거부 {#getalby-hub}

12월 1일에 병합된 Alby Hub의 두 가지 변경 사항은 현재 소스에서만 사용할 수 있습니다. 허브는 타임스탬프가 만료된 NIP-47 요청을 저장하거나 실행하기 전에 거부하며, 여기에는 relay가 유효 기간이 지난 뒤 전달한 결제 요청도 포함됩니다([요청 만료 풀 리퀘스트](https://github.com/getAlby/hub/pull/2755)). 또한 hold invoice의 생성, 정산, 취소가 표준 인보이스 생성과는 별개의 지갑 연결 권한으로 분리됩니다([hold invoice 권한 풀 리퀘스트](https://github.com/getAlby/hub/pull/2760)).

### diVine, 재연결 후 원격 서명자 구독 복원 {#divinevideo-divine-mobile}

12월 1일, diVine은 [모바일 재연결 문제를 수정](https://github.com/divinevideo/divine-mobile/pull/11711)하여 앱이 [NIP-46](/ko/topics/nip-46/) 서명자 구독을 복원하고, 밀린 내용을 따라잡은 뒤 누락된 요청을 다시 보내도록 했습니다. 별도의 [오류 처리](https://github.com/divinevideo/divine-mobile/pull/11709) 개선으로, 이제 요청이 시간 초과되기 전에 암호화 거부를 보고합니다.

[12월 2일 병합](https://github.com/divinevideo/divine-mobile/pull/11732)으로 시리즈 화면은 개수를 표시하거나 동영상 목록을 보여 주거나 순서대로 재생할 때 해당 시리즈의 에피소드만 대상으로 하도록 제한됩니다.

### Shopstr, 어떤 relay도 수락하지 않은 event를 대기열에 보관 {#shopstr-eng-shopstr}

Shopstr의 브라우저 마켓플레이스에 [12월 1일 병합된 수정](https://github.com/shopstr-eng/shopstr/pull/753)은 나가는 event를 수락한 relay의 수를 셉니다. 이전에는 연결할 수 없는 relay도 전송 성공으로 집계될 수 있었습니다. 일반 게시, 재시도, gift-wrap된 메시지는 어떤 relay도 event를 수락하지 않으면 해당 event를 유지하거나 대기열에 넣습니다. 재시도에 성공하면 대기열에서 제거됩니다. 전송 성공이 0건일 때 대기열에 넣는 과정에서 확장 프로그램이나 bunker 서명자가 서명을 한 번 더 요청할 수 있습니다.

## 새 프로젝트

### Pinosu, Nostr로 RSS 피드 구독과 북마크 동기화 {#pinosu}

북마크 기능을 갖춘 Android용 RSS 및 Atom 리더인 Pinosu는 11월 29일 안정 버전인 1.0 릴리스에 도달했고, 11월 30일에는 버전 1.2가 뒤이어 나왔습니다. 피드 구독은 NIP-78 kind 30078 event로, 북마크는 kind 39701 event로 동기화됩니다. 피드 자체는 RSS와 Atom 형식을 그대로 유지합니다. Pinosu는 NIP-55 Android 서명자를 사용합니다. [Pinosu 1.0 릴리스](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [개발자 서명 릴리스](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure, Android에 베타 Marmot 그룹 기능 도입 {#hagakure}

11월 28일 Hagakure는 MIT 라이선스로 공개한 첫 소스 스냅샷과 함께 Zapstore에서 첫 Android 릴리스인 버전 0.2.4를 내놓았습니다. 보안 그룹 기능은 베타 단계입니다. 소스는 Kotlin Marmot 구현을 포크해 사용하고, White Noise의 account-devices 컴포넌트를 인식하며, 계정 신원 증명을 확인합니다. 개발자는 White Noise 초대를 다시 처리할 수 있게 되었다고 밝혔습니다. 다만 더 넓은 호환성은 아직 독립적으로 확인되지 않았습니다. 이 내용은 [Zapstore 등록 페이지](https://zapstore.dev/apps/dev.hagakure.app), [개발자 서명 릴리스](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8), [소스 스냅샷](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286)을 바탕으로 합니다.

### nostter deck, 웹과 데스크톱에서 멀티 컬럼 피드 제공 {#snowcait-nostter-deck}

11월 30일 출시된 nostter deck 1.0.0은 nostter 클라이언트의 새 자매 앱입니다. 원하는 대로 구성할 수 있는 멀티 컬럼 피드가 핵심입니다. 데스크톱 패키지에는 업데이터가 들어 있습니다. 지원 플랫폼은 Windows x64, Apple Silicon Mac, Intel Mac, Debian 계열 Linux x64입니다. [nostter deck 1.0.0 릴리스](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris, macOS에서 링크 저장과 하이라이트 게시 지원 {#flyingisawol-boris}

Boris는 웹 링크를 저장하고 하이라이트와 북마크를 게시하는 Apple Silicon용 macOS 앱입니다. 첫 릴리스인 0.1.0은 11월 27일에 나왔고, 12월 1일 출시된 0.1.1에서 원격 서명 기능이 추가되었습니다. 페어링 정보는 macOS Keychain에 저장됩니다. 개인 키는 서명기(signer)에만 있고, 비공개 북마크 복호화도 서명기가 맡습니다. 링크는 선택 사항인 브라우저 확장 프로그램으로도 저장할 수 있습니다. 자세한 내용은 [v0.1.1 릴리스](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1)와 [v0.1.0 릴리스](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0)에 나와 있습니다.

### Noscat, Marmot 그룹으로 비공개 기기 메시 관리 {#letdown2491-noscat}

11월 29일 Noscat 0.8.0과 0.8.1이 출시되었습니다. 비공개 기기 메시의 멤버십은 Marmot MLS 그룹이 관리하고, 실제 트래픽은 별도의 FIPS 및 QUIC 경로로 오갑니다. 버전 0.8.0에서는 동기화가 너무 뒤처지거나 그룹 포크를 잃은 기기를 다시 받아들일 수 있습니다. 호환되는 relay에서는 NIP-77로 밀린 데이터를 따라잡습니다. 버전 0.8.1은 첫 중계 연결 문제를 고쳤으며, 양쪽 기기를 모두 업데이트해야 합니다. 이 내용은 [v0.8.0 릴리스](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0)와 [v0.8.1 릴리스](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1)를 바탕으로 합니다.

### Pregonero, Mostro 주문을 Telegram 채널에 미러링 {#mostrop2p-pregonero}

11월 30일 출시된 Pregonero 0.1.0은 공개된 Mostro P2P 주문을 Telegram 채널에 미러링합니다. relay에서 주문 event를 읽어 와 게시물마다 Mostro 웹 클라이언트 링크를 붙입니다. 주문이 수락되거나 취소되거나 만료되면 해당 게시물을 삭제합니다. 또 5분마다 relay 상태를 확인하는데, 어느 relay에도 연결할 수 없을 때는 기존 게시물을 그대로 둡니다. 자세한 내용은 [v0.1.0 릴리스](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0)에 나와 있습니다.

### Nmail Scheduler DVM, 예약 게시 서비스 공개 {#nogringo-scheduler-dvm}

Nmail의 Scheduler DVM은 11월 28일 소스를 공개했고, 11월 30일에는 서명된 NIP-89 서비스 광고를 게시했습니다. tag가 붙은 릴리스는 아직 없습니다. 클라이언트가 이미 서명된 event와 미래 타임스탬프, 대상 relay를 암호화된 kind 5905 작업에 담아 보내면, 서비스가 게시를 대기열에 넣습니다. 그래서 클라이언트가 계속 온라인 상태일 필요가 없습니다. 고정된(pinned) README에는 kind 7000 상태 업데이트와 kind 5 취소 방식이 설명되어 있습니다. 예약 게시는 아직 테스트되지 않았습니다([고정된 Scheduler DVM README](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [서명된 핸들러 광고](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer, 새로 작성한 브라우저 확장 프로그램 출시 {#plebeianapp-plebeian-signer-v3}

[새로 작성된 Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1)가 12월 2일 GitHub에 Chrome 및 Firefox 빌드를 올렸습니다. [소스 문서](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md)에 따르면 여러 Nostr 신원을 보관하는 패스프레이즈 잠금 금고, 사이트별 서명 승인, Plebeian 주문 및 경매 알림 기능을 갖추고 있습니다. 기존 확장 프로그램에 있던 키와 Cashu 자금은 기존 확장 프로그램에 그대로 남습니다. 메인테이너들은 secp256k1 구현에 대해 독립 감사를 받지 않았다고 밝혔습니다.

### Payrelay, relay 사용량을 계량하고 회원이 팔로우하는 계정을 후원 {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md)는 11월 27일 소스가 공개된 Khatru 기반의 새 relay입니다. 유료 회원은 잔액을 충전하며, 충전할 때마다 그중 일부가 별도 풀에 적립됩니다. 이 풀은 회원이 팔로우하는 계정의 relay 사용량 일부를 충당합니다. 두 그룹 중 어디에도 속하지 않는 독자는 relay에 여유 용량이 있을 때 읽을 수 있습니다. 이들은 짧은 답글로 유료 회원에게 제한적으로 연락할 수 있습니다. [12월 2일 소스 업데이트](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4)에서는 회원이 계속 게시하면서 늘어나는 저장 event 양을 바탕으로 충전 금액이 얼마나 오래 갈지 추정합니다.

### Nostr Business Card, 공개 프로필을 홈 화면 바로가기로 {#dmcarrington-nostr-business-card}

Nostr Business Card는 12월 2일 소스를 공개했으며 [공개 웹 앱](https://nostr-business-card.vercel.app/)도 운영합니다. npub을 붙여넣거나 서명기를 연결하면 카드에 쓸 공개 키가 입력되고, 페이지가 공개 relay에서 프로필 필드를 가져옵니다. 카드마다 고유한 링크와 홈 화면 아이콘이 생깁니다. 카드의 QR 코드를 스캔하면 Primal에서 해당 프로필이 열립니다. [소스](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md)에는 브라우저 서명기, Amber, 원격 서명기 지원이 설명되어 있습니다.

### nostr-agent-bridge, NIP-17 DM을 로컬 어시스턴트와 연결 {#smartalb-nostr-agent-bridge}

nostr-agent-bridge는 12월 2일 알파 버전 세 개를 공개했으며, 최신 버전은 [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha)입니다. 이 브리지는 relay에 아웃바운드로 연결하므로, 소유자는 [NIP-17](/ko/topics/nip-17/) 클라이언트에서 로컬로 실행 중인 커맨드라인 어시스턴트와 대화할 수 있습니다. 여러 relay가 같은 DM을 전달해도 두 번 처리하지 않도록 이미 처리한 메시지를 기록합니다. [프로젝트 README](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md)에 따르면 자동화된 테스트는 아직 실제 relay 전송을 다루지 않습니다.

### Nostr for Home Assistant, 공개 프로필 활동 추적 {#mroxso-ha-nostr}

Nostr for Home Assistant는 공개 Nostr 프로필 활동을 Home Assistant 대시보드와 자동화에 가져옵니다. 첫 버전인 v0.1.0에 이어 11월 28일 [버전 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1)이 출시되었으며, HACS 사용자 지정 저장소로 설치합니다. 공개 프로필을 추가할 때마다 게시물, 답글, 좋아요, 리포스트, zap 센서를 갖춘 기기가 하나씩 생깁니다. v0.1.1 README에 따르면 [zap 영수증](/ko/topics/nip-57/)은 수신자의 LNURL 서비스로 검증하지 않고 집계합니다. 따라서 합계에 가짜 영수증이 포함될 수 있습니다.

### gittr-git-bridge가 Nostr 저장소에 Git remote를 제공 {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge는 Nostr에 공지된 저장소에 SSH 또는 HTTPS로 접근할 수 있는 Git remote를 제공하여, 개발자가 익숙한 Git 도구를 그대로 사용할 수 있게 합니다. 브리지는 bare 저장소를 디스크에 저장합니다. [NIP-34](/ko/topics/nip-34/) 저장소 공지와 상태 event를 통해 Nostr 클라이언트는 각 저장소를 찾고 업데이트를 추적할 수 있습니다. [브리지 소스와 문서](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0)는 11월 29일 GitHub에 공개되었습니다.

### Mostromancer가 Mostro 노드 설정을 생성 {#mostrop2p-mostromancer}

Mostromancer는 Nostr 기반 Mostro 마켓에서 노드를 운영하기 위한 설정을 생성해 주는 웹 마법사입니다. 11월 25일 [소스 저장소](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22)에 공개되었으며, 셸 스크립트나 cloud-init 구성을 출력합니다. 운영자는 기존 LND 노드를 재사용하거나, Mostro와 함께 LND를 포함하는 배포를 생성할 수 있습니다. 권장 설정에서는 노드의 Nostr 키를 서버에서 생성합니다.

### Golazo가 서명된 relay 보고서로 Mostro의 자금 목표를 추적 {#mostrop2p-golazo}

Golazo는 Mostro의 월간 통계를 공개된 개발 자금 목표와 비교해 추적하는 진행 현황판입니다. 11월 27일 [pull request #1](https://github.com/MostroP2P/golazo/pull/1)에서 병합된 초기 현황판은 Nostr에서 기존 Bestiario 통계를 가져오는 정적 프런트엔드입니다. 예상 서명자와 서명을 확인하고, payload 해시를 서명된 인덱스와 비교한 뒤, 월간 수치를 목표와 견주어 측정합니다. 아직 끝나지 않은 달의 수치는 마감 데이터가 들어올 때까지 잠정치로 유지됩니다.

## 프로토콜 및 사양 작업

### Marmot, 새로 연결된 기기의 키를 MLS leaf에 바인딩 {#marmot-device-linking}

11월 25일 병합된 Marmot 사양 변경은 새 기기의 tag 서명 키를 해당 기기를 추가하는 MLS Add에 결합합니다. 이 바인딩 덕분에 이후 제거할 때 올바른 기기 leaf를 식별할 수 있습니다. [기기 키 바인딩](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot, 그룹의 기기 연결 차단 요인을 공개 {#marmot-device-link-blockers}

11월 30일 병합으로 모든 멤버가 그룹 수준에서 활성화가 차단된 이유를 볼 수 있게 되었습니다. 관리자는 어떤 계정이 아직 활성화를 막고 있는지 확인할 수 있으며, `kind 477` 링크 인벤토리에는 닫힌 채팅도 포함됩니다. [링크 인벤토리 및 자격 알림](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot, 관리자 클라이언트에 자동 활성화 규칙 도입 {#marmot-device-auto-activation}

11월 30일의 두 번째 병합은 모든 그룹 leaf가 지원을 알리면 관리자의 클라이언트가 account-devices를 활성화하도록 규정합니다. 클라이언트는 무작위 시간 동안 기다린 뒤, 활성화하기 전에 자격을 다시 확인합니다. [자동 활성화 규칙](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42, relay가 인증 챌린지를 보내는 시점을 명확히 함 {#nip-42-authentication-timing}

12월 2일 [NIP-42 업데이트](https://github.com/nostr-protocol/nips/pull/2563)에 따르면 `auth_required: true`를 광고하는 relay는 연결 직후 곧바로 `AUTH` 챌린지를 보내야 합니다. NIP-42는 클라이언트가 요청이나 event를 보내기 전에 이 챌린지를 기다리도록 권장합니다. 일부 요청이나 쓰기에만 [인증을 요구하는](/ko/topics/nip-42/) relay는 지금처럼 필요할 때 챌린지를 보낼 수 있습니다.

### NIP-5A 제안, blob 검증 후 압축 허용 {#nip-5a-gateway-compression}

이 제안이 반영되면 nsite 게이트웨이가 Blossom blob을 확인한 뒤 HTTP 압축을 협상할 수 있게 됩니다. 서명된 경로 해시는 계속 원본 바이트를 식별하고, 응답 길이는 인코딩된 데이터를 기준으로 합니다. [게이트웨이 압축 수정안](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51, 공유 가능한 뮤트 세트 추가 {#nip-51-shareable-mute-sets}

12월 2일 [NIP-51 업데이트](https://github.com/nostr-protocol/nips/pull/2564)는 pubkey, 해시태그, 단어, 스레드를 대상으로 하는 addressable `kind 30029` [뮤트 세트](/ko/topics/nip-51/)를 추가합니다. replaceable `kind 10026` 목록에는 사용자가 개인 뮤트와 함께 적용하는 세트를 가리키는 `a` tag가 담깁니다. 큐레이터는 세트를 편집해 구독자에게 보이는 내용을 바꿀 수 있습니다. NIP-51은 큐레이터에게 세트가 무엇을 숨기는지, 항목을 어떻게 고르는지 설명하도록 요청합니다. [Amethyst](#vitorpamplona-amethyst)는 개발 브랜치에서 단어 목록에 이 두 kind를 사용합니다.

### NIP-D5, BIP 353 결제 주소를 위한 DNSSEC 증명 제안 {#nip-d5-dnssec-proofs}

제안된 NIP-D5는 DNSSEC 서명 레코드를 RFC 9102 데이터로 담는 kind 9364 event를 정의합니다. 이를 통해 브라우저 클라이언트를 포함한 수신 측은 저장된 체인으로 BIP 353 주소와 BOLT12 offer 사이의 과거 바인딩을 검증할 수 있게 됩니다. 다만 검증에는 저장된 체인의 유효 기간에 따른 제약이 있습니다. 작성자는 제안의 [kind 9736 event](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd)와 [서명된 증명 event](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h)를 사용한 데모 zap을 공개했습니다. 두 Nostr 서명은 모두 검증되었지만 DNSSEC 증명과 결제 증명은 아직 테스트되지 않았습니다. [DNSSEC event 형식](https://github.com/nostr-protocol/nips/pull/2560)은 아직 열려 있는 상태입니다.

### NIP-5E, relay 측 SELECT 집계 제안 {#nip-5e-select}

열려 있는 NIP-5E 제안은 relay가 JMESPath 표현식으로 event를 집계하도록 요청하는 SELECT 요청을 추가합니다. 클라이언트는 증거 샘플을 요청할 수 있습니다. 증거 샘플은 여러 relay의 결과를 비교하거나 합칠 때 도움이 되고, 위조된 샘플을 드러낼 수도 있습니다. 다만 [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557)에 따르면, relay가 event를 빠뜨리는 경우 샘플만으로는 결과가 완전하다는 것을 증명하지 못합니다.

### Marmot, 채팅 속 에이전트를 위한 메시지 kind 초안 작성 {#marmot-agent-items}

11월 28일 병합으로 도구 호출, 승인 및 기타 타입이 지정된 에이전트 항목을 위한 `kind 1201`와, 답변 및 제어를 위한 `kind 1202`가 도입되었습니다. 일반적인 에이전트 발화는 계속 `kind 9`를 사용합니다. [에이전트 메시지 형식](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot, 에이전트 채팅 기능 채택 {#marmot-agent-adoption}

11월 28일의 두 번째 병합으로 이 기능이 Marmot 사양에 채택되었습니다. MDK 구현은 Compass #50에서 다루었습니다. 사양은 권한 부여를 클라이언트나 런타임에 맡기고, 화면에 표시되는 에이전트 권한은 참고용 정보로 취급합니다. [에이전트 채팅 채택](https://github.com/marmot-protocol/marmot/pull/525)

## NIP 심층 분석: 공개 채널과 채팅 메시지

[NIP-28](/ko/topics/nip-28/) 채널과 [NIP-C7](/ko/topics/nip-c7/) 채팅 메시지는 모두 채팅을 전달하지만 서로 다른 kind와 tag를 사용합니다. 채널 메시지는 `kind 42`이고 `e` tag로 자신이 속한 방을 찾습니다. 그래서 `kind 9` 쿼리로는 NIP-28 대화 기록을 하나도 찾을 수 없습니다. [NIP-C7 사양](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### NIP-28 공개 채널 {#nip-28}

Christopher David는 2022년 9월 공개 채팅방에 정해진 형식을 제공하려고 NIP-28을 추가했습니다. 이 선택적 초안에는 현재 '권장하지 않음(unrecommended)' 표시가 붙어 있으며, 구현자에게 NIP-29를 사용하도록 안내합니다. [NIP-28을 추가한 Christopher David의 커밋](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

`kind 40` event는 JSON 메타데이터로 채널을 생성합니다. 이 event의 ID는 채널 ID로도 쓰입니다. `kind 41`는 해당 메타데이터를 업데이트하며, 같은 키로 발행하는 것이 권장됩니다. `kind 42` 메시지는 `root`로 표시된 `e` tag로 `kind 40`를 가리킵니다. 답글에는 부모 메시지를 가리키는 `reply` `e` tag와 그 작성자를 가리키는 `p` tag가 추가됩니다. [NIP-28 event kind](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

`kind 42`와 `#e`에 넣은 채널 ID로 필터링하면 기록 조회 범위가 좁아집니다. relay 힌트는 어디를 찾아봐야 할지 알려 줍니다. root 참조가 잘못된 메시지는 어디에 속하는지 확실하게 판단할 수 없습니다. `kind 43`와 `kind 44`는 클라이언트 측에서 메시지를 숨기거나 사용자를 뮤트합니다. 이 event들은 브로드캐스트되면 공개되며, relay가 이를 강제로 적용해야 한다는 요구 사항은 없습니다. [NIP-28 relay 힌트와 모더레이션](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

12월 1일에 올라온 kind 42 메시지는 공개 평문입니다. 이 메시지에 있는 단 하나의 `e` tag는 `79fd1c61`로 시작하는 `kind 40`를 가리키며, relay 힌트는 비어 있고 `root` 마커가 붙어 있습니다. 이 부모는 별도로 검증했습니다. 여기서 예로 든 두 메시지는 모두 nos.lol에서 복구했습니다. 각 메시지의 `id`는 해당 메시지를 NIP-01 방식으로 직렬화한 값의 SHA-256 해시와 일치하고, `sig`는 해당 `pubkey`에 대해 BIP-340 기준으로 유효합니다. 서명은 콘텐츠와 tag를 서명 키에 묶어 줍니다. `created_at`는 작성자가 주장하는 생성 시각이며 Unix 초 단위로 표시됩니다. [NIP-01 event 검증](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

```json
{
  "kind": 42,
  "id": "31e6b09db7952c193d994f4b92ec410ed275347bfa12486956784d2ff677f8b0",
  "pubkey": "480f0f56b94f11d2d3923272760ab6a3e840f7a9e20edbb8edb0296f177f6c69",
  "created_at": 1796129546,
  "tags": [
    [
      "e",
      "79fd1c61d1785466c23a9eaf1a553fc22d60488f54c2b37dff2ce5a3cc3ae681",
      "",
      "root"
    ]
  ],
  "content": "なんか話そう",
  "sig": "4362c9aff09e186db16662f4d99ec1b13986f921cf0bf17a0af0de912f8703f8b1d1829bd0bd40e358b30d072c0ac4f20ac24a3302740fa28d644bbdbf3f3393"
}
```

### NIP-C7 채팅 메시지 {#nip-c7}

Hodlbod는 2024년 11월에 채팅 부분을 NIP-29에서 떼어 내 NIP-C7로 분리했습니다. 채팅 뷰는 `kind 9`를 가져와 메시지 스트림으로 사용합니다. `q` tag로 부모 메시지를 인용할 수 있으며, 이 tag에는 부모의 ID, 선택적인 relay 힌트, 부모 작성자의 키가 들어갑니다. [채팅을 NIP-C7로 분리한 커밋](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

`q` tag에는 방 주소가 들어 있지 않고, 부모가 실제로 존재한다는 것도 증명하지 못합니다. 따라서 클라이언트는 가져온 부모는 모두 검증하고, 참조가 잘못된 경우 명확한 대체 표시를 보여 주는 것이 좋습니다. NIP-29는 `h` tag와 그룹을 호스팅하는 relay, 그리고 그 relay의 그룹 정책을 통해 `kind 9`를 그룹에 배치합니다. NIP-C7만으로는 방 주소나 읽기 권한이 정해지지 않습니다. [NIP-29 relay 기반 그룹](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

11월 27일에 올라온 kind 9 답글은 Android에서 Anagram 알림이 어떻게 동작하는지 묻는 질문에 답한 것입니다. 이 답글의 `a` tag는 NIP-72 커뮤니티 정의(`34550:`)를 가리킵니다. 이는 `kind 9`에서 쓰이는 클라이언트 관례입니다. `q` tag는 `2f4dd904`로 시작하는 `kind 9` 부모를 가리키며, 이 tag에는 relay 힌트 `wss://relay.nostr.com/`와 부모 작성자의 키가 들어 있습니다. 답글과 부모 모두 nos.lol에서 복구해 검증했으며, 둘 다 공개 평문입니다. [NIP-72 모더레이션 커뮤니티](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

```json
{
  "kind": 9,
  "id": "926cd71470c07546144bd325018106fda982fbe6b54b186b5227b73fa0801714",
  "pubkey": "29e764dceac9a27cef83c2e13b72c6e1b000de2c47a5fce77e54611491595a36",
  "created_at": 1795786742,
  "tags": [
    [
      "a",
      "34550:c1fc7771f5fa418fd3ac49221a18f19b42ccb7a663da8f04cbbf6c08c80d20b1:c609a674-94c2-4af3-a810-ffbbdd7ac4cb"
    ],
    [
      "q",
      "2f4dd904b3d1dfe759374e64b33c6487b2d33c933a7c1163b1f2168cbb1e1608",
      "wss://relay.nostr.com/",
      "6c273d00ba7e5246147bb6028667d8f6c348ccb759fa0918e795aea6d47e1fe5"
    ]
  ],
  "content": "yes,\nif you have relays added to Settings -> Notifications\nIf there is no relay selected then there will be no forgrond service",
  "sig": "d45b175f12c8018442e250f3f69ef352ec3ac67742bd30c813e3b08d83503a72ac719b19427aed5f64573baa879074cc9d012015ede1bdce3366a6c8e16950e7"
}
```

### 함께 작동하는 방식 {#public-channels-and-chat-messages}

두 방식을 모두 지원하는 클라이언트는 `kind 42`에서는 `root` `e` 마커를 읽고, `kind 9`에서는 `q` 인용을 읽습니다. kind나 tag를 수정하면 ID가 바뀌고 서명도 깨집니다. 그러므로 두 방식을 합친 뷰에서는 각 event를 서명된 원본 그대로, 출처 정보와 함께 보관하는 것이 좋습니다. [고정 버전 NIP-28 명세](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) 및 [고정 버전 NIP-C7 명세](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### 구현

Smirk v0.3.3은 NIP-28 방을 읽고 답글을 보낼 수 있습니다. 이 기능은 [11월 28일 커밋](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc)에서 추가되었고 [v0.3.3 릴리스](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3)에 포함되었습니다. [게시 코드](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142)를 보면 Flotilla 1.16.0은 `kind 9`를 게시할 때 `h` 컨텍스트와 `q` 인용을 함께 담습니다. 11월 27일 커밋 기준 Grimoire 코드는 `q` 포인터의 부모 자체가 `kind 9`일 때에만 이 포인터를 중첩 인용으로 렌더링합니다. [Grimoire 채팅 메시지 렌더러](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
