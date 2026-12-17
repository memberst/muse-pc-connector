# Muse PC Control 변경 기록

## Rust 1.0.9 (2026-12-17)

- 표시/대화 오버레이와 단축키 UI를 제거했습니다. 말풍선·아바타·활동 배너는 유지됩니다.
- 마우스 궤적을 에이전트가 상시 수집합니다(메모리 전용, 디스크·감사 로그에 좌표 미기록). `cursor_trajectory_wait`로 과거 구간까지 조회할 수 있습니다.
- 원이나 사각형을 한두 바퀴 그리면 영역 스냅샷이 자동 기록됩니다. 창 맥락(전경 창 제목·프로세스·위치·최대/최소화)이 함께 붙고, 비밀번호 요소는 가려집니다. 조회는 `gesture_snapshots`/`cursor_gesture_wait`, 메모리 전용·TTL 1시간입니다.

## Rust 1.0.8 (2026-12-17)

- 경량 조회 명령 `cursor`/`cursor_context`를 추가했습니다. 마우스 위치와 그 지점의 UI 요소를 한 왕복으로 확인합니다.
- 궤적 전송 배치 간격을 줄이고 상주 연결을 재사용해 실시간 궤적 지연을 낮췄습니다.
- 표시 제출·음성 전사·음성 녹음 기능을 제거했습니다(실시간 궤적 동기화는 유지).

## Rust 1.0.7 (2026-12-17)

- 연결 경험·신뢰성: 설치 첫 화면 기존 설치/Tailscale 온라인 자동 감지와 추천·SmartScreen 안내, 정책 프리셋(관찰만/일반 조작/개발자), 설치 완료 후 Tailscale 페어링 창 자동 개방(허브만 제외), 모니터 GUI 연결 단계 1~4·진단/복구 버튼, `--diagnose`/`--recover-connection`/`--maintenance` CLI, GUI가 꺼져 있어도 도는 유지보수 예약 작업(헬스 자가복구·백그라운드 업데이트, 사용자 입력/작업 중 연기), 진단 문제 코드와 복구 안내(토큰·코드 값 미포함)
- 앱 어댑터(전부 기본 끔, 모니터 GUI 토글): Chrome DOM은 사용자가 `--remote-debugging-port`로 직접 실행한 로컬 CDP만 사용(탭/query/text/click/set_value, 비밀번호 값 가림·쓰기 거부), 엑셀·한글 COM 고정 작업(읽기/쓰기 후 검증), CAD 브릿지 상태 조회와 허용 목록 도구만 위임(로컬/Tailscale HTTP). 쓰기는 control 세션+사용자 입력 충돌 게이트 필수, 감사 로그에 입력값·문서 본문 미기록
- UIA 이벤트(기본 끔): 구조 변경·창 열림/닫힘·포커스 구독(속성 변경은 node 실기에서 힙 충돌이 확인돼 제외)으로 요소 인덱스 무효화, 이벤트 종류만 수집(이름·값 미수집), GUI 토글 즉시 반영, element_search 상태에 수신·무효화 계측
- 음성+영역 표시 최소 API(기본 끔): mark_start/status/submit/capture/cancel/redo/release. 사각형·동그라미·밑줄·자유곡선 좌표를 받아 crop(표시 윤곽 그려짐)+좌표+UIA/OCR 문맥+읽기 전용 DOM/COM/CAD 문맥+음성 전사를 한 묶음으로 반환. 표시·승인 대기 중 합성 조작 차단, 제출 자체는 사용자 입력이라 충돌 게이트 예외, 민감 요소 값 가림+픽셀 마스킹, 큰 영역 확인 가드, 감사 로그에 전사·본문 미기록. 단축키 오버레이와 말풍선 버튼 진입은 후속(VOICE_MARKING_DESIGN.md)
- 코드 서명은 구매하지 않음. 선택지와 SmartScreen 현실은 CODE_SIGNING_OPTIONS.md에 문서화

## Rust 1.0.6 (2026-12-17)

- 큰 창 찾기: 창별 요소 인덱스(요소별 TTL·변경 rect 무효화·클릭 직전 point UIA 검증), 예측 프리페치(사용자 입력 중 미시작·동시 1개·간격/요소 상한 설정), 선택자 경주(인덱스→targeted 기본, OCR 병렬은 기본 끔·요청 시 opt-in, DOM/COM은 unavailable 진단만), 앱별 UI 지도(프로세스·버전 지문·창 크기·DPI별 로컬 저장, 검증 실패 시 폐기), 의미 압축(opt-in, 기본 전체 응답 호환), 스킬 재생 캐시(skill_id 경로 기록·단계별 검증 재생·실패 시 일반 찾기 복귀, 입력값 미저장)
- 계측·설정: element_search_status/search_metrics, hello/status element_search, 모드별 성공률·stale·바이트·p50/p95, 단계별 환경변수/CLI 플래그
- 아바타 말풍선: 원형 아이콘만 유지하고 정적 이름표 제거, 행동 상태·명시 메시지·안내 단계를 말풍선으로 표시, avatar_message 우선순위/TTL/민감 패턴 거부, 사용자 입력·충돌 일시정지 시 아이콘·말풍선 동시 숨김, 가장자리 반전, 캡처 제외·클릭 통과 유지, 모니터 GUI 설정 추가
- 안내 모드: guide_start/next/skip/back/stop/status, 단계별 말풍선·대상 강조 테두리·전경 변경 자동 진행, 자동 조작과 분리(auto_action=false)
- node CAD 창 읽기 전용 측정: 내부 targeted p50 8.44ms, 인덱스 p50 0.03ms, UI 지도 p50 0.02ms, OCR 경주 p50 750.16ms·성공 0/2라 기본 끔 유지, stale 0. 의미 압축도 작은 창에서 이득이 없어 opt-in 유지

## Rust 1.0.5 (2026-12-17)

- 이미지 파이프라인: frame mode=auto/full/keyframe/delta/crop/window/dialog/annotated, image 계측 메타데이터(kind/바이트/해상도/변경 rect·비율/keyframe_id/crop 좌표 변환/시간), DXGI 무변경 시 캡처 생략, 작은 변경은 클러스터 crop만, 적응형 축소/확대(max_dimension/target_width/scale), 요소 번호 오버레이 annotated crop
- observe 기본 이미지 없음(텍스트 우선), include_image/image_mode로만 이미지 첨부, window_snap 호환 복원
- 관찰 캐시: 픽셀 무변경 시 UIA 스냅샷 생략, 변경 rect와 겹치지 않는 요소 재사용, 비밀번호·OCR 텍스트·값 캐시 금지, TTL/크기 설정값 분리
- 이미지 응답마다 `scope_class`(none/small/medium/large)와 `scope_area_ratio`를 붙이고, `status`/`hello`의 `image_pipeline.scope_metrics`에 누적 개수·비중·평균 바이트·평균 응답 시간·평균 면적 비율을 집계한다. 분류 임계값은 `--image-scope-small-ratio`(기본 0.10)/`--image-scope-large-ratio`(기본 0.35) 설정값이다.
- 아래 작업 기록·이벤트 버스·상태머신 배치 포함

### 작업 기록·이벤트 버스·상태머신

- 작업 기록 표준화: session/sequence/reflex/단일 행동에 `task_id`, 목표 최소 라벨+해시, 상태 전이(idle/listening/planning/acting/verifying/done/paused_by_user/paused_for_safety/blocked_needs_judgment/cancelled), 행동별 관찰/판단대기/실행/검증 시간 분리 계측, 실패 분류(target-not-found/foreground-changed/user-interrupted/ambiguous/unsafe/timeout/unverified)를 응답과 감사 로그에 구조화. 화면 원본·입력 원문·비밀번호 기록 금지(라벨 마스킹+해시만), 세션 감사 로그도 작업명 원문 대신 해시만 기록
- 로컬 의미 이벤트 버스: foreground_changed/dialog_appeared/user_input_started/pixel_region_changed/element_enabled/task_deadline_near/task_state_changed를 정규화해 상한·병합·만료가 설정값인 큐에 모음. 전경/사용자 입력은 하트비트 폴링 엣지 감지, 픽셀은 기존 DXGI 소비 경로에서만 발행(백그라운드 폴러 없음). voice_barge_in은 종류만 예약
- sequence/reflex 상태머신 실행기 편입: 단계 사이 사용자 입력 시 paused_by_user, 같은 task_id 재개 시 완료 단계 중복 실행 방지(단계 원장), 전경 변경·unsafe는 paused_for_safety, 모호함은 blocked_needs_judgment
- 새 조회 명령 task_status/events만 추가, 기존 응답 필드는 추가만(하위호환). status의 reflex_armed 실제 개수 표시
- 한계: 폴링 기반 감지(UIA 상주 구독은 로드맵 3단계), GUI 설정 화면 없음(설정 파일/CLI만), 오버레이 주석은 다음 배치

## Rust 1.0.4 (2026-12-17)

- 이름/AutomationId 찾기와 wait_label에 Windows UI Automation 조건 검색(targeted FindAll)을 우선 적용하고, 실패·모호·부분 일치·OCR 필요 시 기존 스냅샷으로 폴백. find/wait_label/action 응답에 search_mode 표시
- label/element/raw/sequence 행동 직전 expected_foreground_title/process_id/window_id 가드 검증. 관찰 기반 행동은 관찰한 전경 창 ID를 기본 가드로 사용
- file_dialog가 파일 이름 Edit(automation_id=1148)과 열기 SplitButton(automation_id=1, 열기(O))를 우선 선택하고 검색창·파일 형식 ComboBox(1136)·DropDown을 제외. 클릭 뒤 대화상자 종료와 전경 변화 확인
- sequence raw 좌표/키 행동 기본 verify_level=light, label/element/form은 full 유지. verify=true 호환 유지, verify_level=none/light/full 명시 가능
- file_search 명령 추가: Everything 공식 ES CLI/IPC 우선, 없으면 허용 루트 제한 폴더 검색 폴백. 확장자·루트·최대 결과·최근/이름/크기 정렬·정확 파일명 우선, 민감 경로 제외, 감사 로그에는 쿼리 해시/길이만 기록. 공식 ES 1.1.1.40 x64를 무수정 동봉(라이선스 포함)해 Everything만 설치돼 있으면 IPC가 바로 동작하고, Everything 자체는 몰래 설치하지 않음
- 모니터 GUI 파일검색 연동 상태·제공자·범위/제외 폴더·켜기/끄기·테스트 검색·Everything 공식 설치 안내 표시. Everything은 몰래 설치하지 않음
- hello/status/heartbeat에 file_search capability와 provider 상태 노출

## Rust 1.0.3 (2026-12-17)

- GitHub Releases 자동 업데이트: GUI 현재/최신 버전, 확인, on/off, stable/beta 채널
- update-manifest.json 버전 비교, SHA-256 검증, Authenticode 서명 검증 자리
- 터미널 창 없는 조용한 설치, 실패 시 프로그램 파일 롤백, 토큰·설정·장치 신원·로컬 스킬 유지
- 사용자 입력 또는 작업 세션 중 업데이트 연기

## Rust 1.0.2 (2026-12-17)

- GUI 연결 링크 순서를 실사용 검증된 Tailscale 방식(1번) 우선으로 바꾸고, 공개 HTTPS/MCP는 보조(2번)로 유지
- Tailscale 복사문에 pair_request→승인→pair_status→pair_claim→hello/ping/status/observe 전체 지침 포함
- 클립보드 복사를 clip.exe(ANSI/CP949 해석으로 한글 깨짐)에서 CF_UNICODETEXT(UTF-16) 직접 기록으로 교체
- 설치 완료 화면 복사 순서도 Tailscale 우선으로 교체

## Rust 1.0.1 (2026-12-17)

- 설치 첫 화면에서 허브+클라이언트(기본) / 기존 허브 클라이언트 / 허브만 / Tailscale 역할을 명확히 선택
- Tailscale Funnel 공개 HTTPS 초대 링크와 원격 MCP(`https://<PC>.<tailnet>.ts.net/mcp`) 제공
  - `/llms.txt`, `/openapi.json`, `/.well-known/mcp.json`, `/mcp`, `/api/claim`, `/api/devices`, `/api/command`
  - 초대 코드 일회용·10분 만료·폐기, 토큰은 링크에 포함하지 않음
  - claim 후 커넥터 없이 HTTPS MCP/API 명령, 또는 controller-proxy 다이렉트 P2P/암호화 중계 폴백
- GUI 연결 링크 두 가지 복사: 1) 공개 HTTPS 초대+MCP, 2) Tailscale 주소·포트·일회 페어링 코드
- 설치 완료 화면에도 두 복사 옵션 연결
- 설치·GUI·허브·브릿지 자식 프로세스 숨김 실행, Rust 바이너리 windows_subsystem 적용
- 기존 토큰·설정·아바타·충돌 방지·장치 신원 유지

## Rust 1.0.0

- Rust 에이전트·모니터·허브·브릿지 첫 설치본
