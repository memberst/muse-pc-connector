# Muse PC Control

사용자의 Windows PC에 설치해, 자기 뮤즈가 화면 확인·클릭·입력·파일 전송·터미널 작업을 안전 게이트 안에서 수행할 수 있게 하는 클라이언트입니다.

- 저장소: https://github.com/memberst/muse-pc-connector
- 최신 릴리스: [v1.0.9](https://github.com/memberst/muse-pc-connector/releases/tag/v1.0.9)
- 라이선스: [MIT](LICENSE)
- 상태: 주변 사용자 테스트 단계

## AI용 빠른 시작

다른 AI가 이 페이지를 보고 사용자의 설치를 안내할 때는 아래 순서를 그대로 따르세요. 설치 파일 실행, SmartScreen/UAC 확인, Tailscale 로그인, 승인 코드 확인은 **사용자 본인**이 해야 합니다. AI는 링크와 확인 항목을 제시하고, 사용자가 붙여넣은 연결 정보로 페어링과 검증만 수행하세요.

### 1. 설치 파일 받기 (사용자)

- 직접 다운로드: [MusePcControlSetup-Rust-1.0.9.exe](https://github.com/memberst/muse-pc-connector/releases/download/v1.0.9/MusePcControlSetup-Rust-1.0.9.exe)
- 릴리스 페이지: https://github.com/memberst/muse-pc-connector/releases/tag/v1.0.9
- 파일 크기: `5,413,499`바이트
- SHA-256: `b01127f4751257fe84246c42e7b432709ded956bd3f9b0ef2e1dd7ab2d3fe819`

다운로드한 파일명·크기·해시가 위 값과 다르면 실행하지 말고 중단하세요. 현재 설치 파일에는 코드 서명이 없어 Windows SmartScreen이나 백신 경고가 뜰 수 있습니다. 경고 화면의 파일명이 위와 같은지 확인한 뒤, 계속 실행할지는 사용자가 직접 결정해야 합니다. AI가 경고를 우회하라고 지시하지 마세요.

### 2. 준비 (사용자)

- Windows PC
- 1번 연결 경로를 쓰려면 [Tailscale](https://tailscale.com/download/windows) 설치와 로그인
- 자기 뮤즈 채팅

Tailscale 계정 로그인, 테일넷 승인, 관리자 권한(UAC) 확인은 사용자가 직접 합니다. 비밀번호나 인증 코드를 AI 채팅에 붙여넣지 마세요.

### 3. 설치 (사용자)

1. `MusePcControlSetup-Rust-1.0.9.exe`를 실행합니다.
2. 설치 첫 화면에서 역할을 고릅니다.
   - **이 PC를 허브+클라이언트로 사용** (개인 PC 1대, 기본값)
   - 기존 허브에 클라이언트로 연결
   - 허브만 운영
   - Tailscale 직접 연결 (고급)
3. 개인 PC 1대라면 기본값을 유지합니다. 기존 토큰·설정·장치 신원이 있으면 업그레이드 시 유지됩니다.
4. 설치가 끝나면 모니터 GUI가 열리는지 확인합니다. 검은 터미널 창이 계속 떠 있으면 정상 상태가 아니므로 [TESTER-GUIDE.md](TESTER-GUIDE.md)의 보고 항목대로 알려 주세요.

### 4. 연결 정보 붙여넣기 (사용자 → AI)

설치 후 모니터 GUI의 **뮤즈 연결 링크**에서 하나를 복사해 자기 뮤즈 채팅에 붙여넣습니다.

1. **1번 Tailscale 연결 정보 복사** (기본, 실사용 검증 경로)
   - Tailscale 주소·포트·일회 페어링 코드와 AI 실행 지침이 들어 있습니다.
   - 실제 토큰은 들어 있지 않습니다.
2. **2번 공개 HTTPS 초대 링크 + 원격 MCP 복사** (보조 경로)
   - 테일넷이 다르거나 1번이 안 될 때 사용합니다.
   - 초대 링크는 일회용이며 만료됩니다.

복사 문구 전체를 붙여넣으세요. 코드만 따로 떼어 보내거나, 실제 토큰을 찾아서 보내지 마세요.

### 5. 페어링과 승인 (AI + 사용자)

AI는 붙여넣은 복사문의 지침을 따릅니다.

1. AI가 `pair_request`를 보냅니다.
2. PC 화면에 승인 창과 6자리 코드가 뜹니다.
3. **사용자**가 코드가 일치하는지 확인하고 승인합니다. AI가 대신 승인하지 않습니다.
4. AI가 `pair_status` → `pair_claim` 순서로 토큰을 한 번만 받아 자격증명 저장소나 mode 600 파일에 저장합니다.
5. 토큰과 일회 코드를 채팅·로그·이슈에 출력하지 않습니다.

2번 경로에서는 AI가 공개 HTTPS MCP의 `pc_claim`을 호출하거나, 커넥터가 안 되면 복사문의 `llms.txt` 지침대로 `POST /api/claim` 후 `/api/command`를 사용합니다.

### 6. 연결 검증 (AI)

페어링 직후 아래 순서로 확인하고, 결과를 사용자에게 짧게 보고하세요.

1. `hello` — 에이전트 버전이 `rust-1.0.9`인지 확인
2. `ping` — 왕복 응답 확인
3. `status` — 권한, 사용자 입력 상태, `element_search`/`guide` 상태 확인
4. `observe` — 현재 창과 요소가 읽히는지 확인 (기본은 이미지 없이 텍스트 우선)

네 단계가 모두 성공하면 설치 완료입니다. 첫 작업은 화면 확인이나 메모장 열기 같은 작은 작업으로 시작하세요.

### 실패하면

- 단계별 점검과 보고 항목: [TESTER-GUIDE.md](TESTER-GUIDE.md)
- 안전 설계와 신고: [SECURITY.md](SECURITY.md)
- 연결·사용 스킬: [skills/pc-control/SKILL.md](skills/pc-control/SKILL.md)
- 스킬 목록: [skills/index.json](skills/index.json)

오류 문구나 화면 캡처를 공유할 때는 토큰·일회 코드·개인 IP를 가리세요. 어느 단계(다운로드 / SmartScreen·UAC / 역할 선택 / 링크 복사 / 승인 / 페어링 / 검증)에서 막혔는지 함께 적으면 진단이 빠릅니다.

## 누가 무엇을 하나

| 단계 | 사용자 | AI |
| --- | --- | --- |
| 다운로드·해시 확인 | 직접 실행·결정 | 링크·크기·SHA-256 제시 |
| SmartScreen/UAC | 직접 확인·승인 | 우회 지시 금지 |
| Tailscale 로그인 | 직접 로그인 | 준비 항목 안내 |
| 설치 역할 선택 | 직접 선택 | 기본값 안내 |
| 연결 정보 복사 | GUI에서 복사해 붙여넣기 | 복사문 지침 실행 |
| 승인 코드 | 코드 일치 확인·승인 | `pair_request` 전송 |
| 토큰 수령·저장 | 하지 않음 | `pair_claim` 후 안전 저장 |
| 연결 검증 | 결과 확인 | `hello`/`ping`/`status`/`observe` |

## 스킬

다른 뮤즈가 이 프로그램을 바로 사용할 수 있도록 연결·사용 지침을 스킬로 제공합니다.

- 스킬 목록: [`skills/index.json`](skills/index.json)
- PC 제어 스킬: [`skills/pc-control/SKILL.md`](skills/pc-control/SKILL.md)
- AI 에이전트 안내: [`AGENTS.md`](AGENTS.md)
- 기계 판독용 요약: [`llms.txt`](llms.txt)

## 안전 원칙

- 사용자 물리 입력이 감지되면 자동 조작을 일시 정지하고, 커서 아바타와 말풍선도 사라집니다.
- 파괴적 터미널 명령은 확인 플래그로도 열리지 않습니다.
- 토큰·비밀번호·인증 헤더는 로그와 복사 문구에 남기지 않습니다.
- 모니터 GUI에서 즉시 중단할 수 있습니다.

자세한 내용은 [`SECURITY.md`](SECURITY.md)를 보세요.

## 버전 규칙

- 태그: `v<주>.<부>.<수>` (예: `v1.0.7`)
- 사전 릴리스: `v<주>.<부>.<수>-beta.<n>`
- 설치 파일: `MusePcControlSetup-Rust-<버전>.exe`
- 에이전트·모니터·설치 파일·스킬 호환표의 버전을 함께 올립니다.

릴리스 절차는 [`RELEASING.md`](RELEASING.md), 자동 업데이트 매니페스트 형식은 [`UPDATE-MANIFEST.md`](UPDATE-MANIFEST.md)를 보세요.

## 1.0.9 (2026-12-17)

- 표시/대화 오버레이·단축키 UI 제거, 마우스 궤적 상시 수집(메모리 전용)과 원/사각형 제스처 스냅샷 자동 기록을 추가했습니다.
- 1.0.8의 경량 `cursor`/`cursor_context` 조회와 궤적 전송 속도 개선이 포함됩니다.

## 1.0.7 (2026-12-17)

- 연결 경험·신뢰성: 설치 자동 감지(기존 설치·Tailscale), 정책 프리셋(관찰만/일반 조작/개발자), GUI 연결 단계·진단/복구, 백그라운드 유지보수(헬스 자가복구·GUI 꺼짐 업데이트).
- 앱 어댑터(기본 끔): Chrome DOM 로컬 CDP, 엑셀·한글 COM 고정 작업, CAD 브릿지 허용 도구 위임. 쓰기는 control 세션과 사용자 입력 충돌 게이트를 거칩니다.
- UIA 이벤트 인덱스 무효화(기본 끔)와 음성+영역 표시 최소 API(mark_start/submit/capture/cancel/redo/release, 기본 끔). 표시·승인 대기 중 합성 조작이 차단되고 민감 영역은 가려집니다.

## 1.0.6 (2026-12-17)

- 큰 창 찾기 속도 개선: 창별 요소 인덱스·예측 프리페치·앱별 UI 지도·스킬 재생 캐시, 클릭 직전 point 검증과 stale 무효화. OCR 경주와 의미 압축은 측정 결과 기본 끔(opt-in)입니다.
- 커서 아바타는 원형 아이콘만 남기고 행동 상태·알림·안내 단계를 말풍선으로 표시합니다. 사용자 입력 중에는 아이콘과 말풍선이 모두 사라집니다.
- 단계별 사용법 안내 모드(guide_start/next/skip/back/stop)를 추가했습니다. 자동 조작과는 분리돼 있습니다.

## 1.0.5 (2026-12-17)

- 작업 기록·의미 이벤트 버스·상태머신: `task_id`, 상태 전이, 행동 시간 분리, 실패 분류, `task_status`/`events`, sequence 중단 후 완료 단계 중복 실행 방지.
- 이미지 지각 파이프라인: `frame mode=auto`의 keyframe/delta/no-change 자동 선택, crop/window/dialog/annotated, observe 텍스트 우선, 관찰 캐시.
- 이미지 scope 계측: 응답마다 `scope_class`와 `scope_area_ratio`, 상태에 누적 비중·평균 바이트·평균 응답 시간 집계.

## 1.0.4 (2026-12-17)

- 이름/AutomationId 찾기와 `wait_label`이 전체 UI 스냅샷보다 targeted UI Automation 조건 검색을 먼저 사용합니다. 실패하거나 모호하면 기존 스냅샷으로 폴백합니다.
- 행동 직전 전경 창 가드(`expected_foreground_title` 등)로 창이 바뀐 경우 입력을 보내지 않고 오류를 반환합니다.
- 파일 대화상자에서 파일 이름 Edit(1148)와 열기 SplitButton(1)을 우선 선택하고, 대화상자 종료와 전경 변화까지 확인합니다.
- raw 좌표/키 행동은 기본 light 검증, 라벨/요소/폼은 full 검증을 사용합니다.
- `file_search` 명령 추가: Everything이 설치·실행 중이면 공식 ES CLI(동봉, 라이선스 포함)로 IPC 검색하고, 없으면 허용 루트 내 제한 폴더 검색으로 폴백합니다. Everything 자체는 몰래 설치하지 않으며, 모니터 GUI에서 연동 상태와 범위를 제어할 수 있습니다.
