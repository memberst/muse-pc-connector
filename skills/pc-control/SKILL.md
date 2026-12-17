---
name: pc-control
description: Muse PC Control 클라이언트가 설치된 사용자 Windows PC에 연결해 화면 확인, 클릭·입력, 파일 전송, 터미널 작업을 수행한다. 사용자가 연결 정보나 초대 링크를 주거나 PC 조작을 요청할 때 사용한다.
category: connection
program: Muse PC Control
platform: windows
visibility: public
---

# Muse PC Control 스킬

버전 1.0.9 · 클라이언트 1.0.0 이상 2.0.0 미만 호환

## 연결 방법 고르기

사용자가 준 정보에 따라 경로를 고릅니다.

1. **Tailscale 주소·포트·일회 코드**를 받았으면 → [references/tailscale.md](references/tailscale.md)
2. **공개 HTTPS 초대 링크·원격 MCP 주소**를 받았으면 → [references/https-mcp.md](references/https-mcp.md)

둘 다 있으면 Tailscale 경로를 먼저 시도합니다. 실제 토큰은 복사 문구에 없으며, 일회 코드 claim으로 토큰을 발급받습니다. 토큰을 채팅·로그·파일에 노출하지 마세요.

## 기본 작업 흐름

1. 연결 후 `hello` → `ping` → `status`로 버전·권한·사용자 입력 상태를 확인합니다.
2. 화면은 `observe`로 UI 요소·OCR을 먼저 읽고, 필요할 때만 프레임 이미지를 봅니다.
3. 행동은 요소 번호나 라벨을 우선하고, 좌표 클릭은 마지막 수단으로 씁니다.
4. 행동 뒤에는 검증 영수증이나 UI 변화로 결과를 확인합니다. 응답의 `task_id`/`task_state`/`failure_class`/`timings_ms`로 작업 상태와 실패 원인을 확인하고, 중단된 sequence는 같은 `task_id`로 재개합니다(완료 단계는 중복 실행되지 않습니다).
5. 오래된 관찰 ID는 거부되므로, 화면이 바뀌면 다시 `observe`합니다.

명령 상세는 [references/commands.md](references/commands.md), 안전 규칙은 [references/safety.md](references/safety.md), 버전 호환은 [references/compatibility.md](references/compatibility.md)를 보세요.

## 꼭 지킬 것

- 사용자가 마우스·키보드를 쓰는 동안 자동 조작이 `user_active`로 차단되면 기다렸다가 재시도합니다. 우회 플래그는 사용자가 명시할 때만 씁니다.
- 파괴적 터미널 명령은 시도하지 않습니다. 게이트가 BLOCKED로 막는 명령은 확인 플래그로도 열리지 않습니다.
- 비밀번호·인증서 암호·API 키를 채팅으로 받지 않습니다.
- 작업이 끝나면 세션을 종료해 사용 중 표시를 내립니다.

## 검증된 실패·수정 사례 (2026-12-17)

- 말풍선 z-order: `avatar_message`가 `displayed=true`인데 화면에 안 보였다. 원인: 오버레이 `SetWindowPos`에 `SWP_NOZORDER`가 있어 아바타·말풍선이 전경 앱 뒤에 남았다. 수정: `HWND_TOPMOST` + `SWP_SHOWWINDOW`로 활성화 없이 최상위로 올림. 검증: monitor 테스트 41/41, node 배포 후 사용자가 말풍선이 잘 보인다고 확인. 캡처 제외 창이라 에이전트 쪽 스크린샷으로는 확인할 수 없고 사용자 눈 확인이 마지막 단계다.
- 표시/대화 오버레이와 단축키 UI는 1.0.9에서 제거됐다. 대신 에이전트가 마우스 궤적을 상시 수집하고, 원/사각형을 한두 바퀴 그리면 영역 스냅샷이 자동 기록된다(`gesture_snapshots`/`cursor_gesture_wait`).

## 창 상태·최소화·닫기 빠른 경로 (2026-12-17 검증)

창 상태 확인과 최소화·최대화·복원·닫기는 이미지 인식이 아니라 API가 빠르다.
스크린샷·OCR 없이 한 왕복으로 끝난다.

1. `list_windows`로 창 제목·rect·최소화 여부·전경 여부를 받는다 (node 실측 약 0.28초).
   해상도는 전경 창 rect와 화면 크기, 최대화 여부는 rect가 작업 영역을 채우는지로 판단한다.
2. 최소화·최대화·복원은 `window_layout(action, title_contains=...)`로 바로 실행한다.
   제목이 겹치면 `window_id`로 특정한다 (예: "Muse"와 "Muse PC Control Monitor" 구분).
3. 닫기는 X 버튼 클릭 후 저장 확인 다이얼로그가 뜨면 사용자가 지시한 쪽
   (저장/저장 안 함)을 선택하고, `list_windows`에서 창이 사라졌는지 확인한다.
4. 실행 뒤에는 `list_windows`로 상태 변화를 검증한다. 이미지 확인은 마지막 수단이다.

이미지 인식이 필요한 건 창 안의 내용(도면 글자, 버튼 모양)뿐이다.
