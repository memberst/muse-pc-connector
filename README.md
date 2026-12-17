# Muse PC Control

사용자의 Windows PC에 설치해, 자기 뮤즈가 화면 확인·클릭·입력·파일 전송·터미널 작업을 안전 게이트 안에서 수행할 수 있게 하는 클라이언트입니다.

> 상태: 주변 사용자 테스트 단계. GitHub 저장소 주소와 라이선스는 아직 확정되지 않았습니다.

## 설치

1. GitHub Releases에서 최신 `MusePcControlSetup-<버전>.exe`를 내려받습니다.
2. 설치 첫 화면에서 역할을 고릅니다.
   - **이 PC를 허브+클라이언트로 사용** (개인 PC 1대, 기본값)
   - 기존 허브에 클라이언트로 연결
   - 허브만 운영
   - Tailscale 직접 연결 (고급)
3. 설치가 끝나면 모니터 GUI에서 연결 정보를 복사해 자기 뮤즈 채팅에 붙여넣습니다.
   - 1번: Tailscale 주소·포트·일회 페어링 코드 (실사용 검증 경로)
   - 2번: 공개 HTTPS 초대 링크 + 원격 MCP 주소 (보조 경로)
4. PC 화면에 뜨는 승인 창에서 코드를 확인하고 승인합니다.

실제 토큰은 복사 문구에 들어가지 않습니다. 일회 코드는 만료되며 한 번 쓰면 폐기됩니다.

## 스킬

다른 뮤즈가 이 프로그램을 바로 사용할 수 있도록 연결·사용 지침을 스킬로 제공합니다.

- 스킬 목록: [`skills/index.json`](../skills/index.json)
- PC 제어 스킬: [`skills/pc-control/SKILL.md`](../skills/pc-control/SKILL.md)

## 안전 원칙

- 사용자 물리 입력이 감지되면 자동 조작을 일시 정지합니다.
- 파괴적 터미널 명령은 확인 플래그로도 열리지 않습니다.
- 토큰·비밀번호·인증 헤더는 로그와 복사 문구에 남기지 않습니다.
- 모니터 GUI에서 즉시 중단할 수 있습니다.

자세한 내용은 [`SECURITY.md`](SECURITY.md)를 보세요.

## 버전 규칙

- 태그: `v<주>.<부>.<수>` (예: `v1.0.3`)
- 사전 릴리스: `v<주>.<부>.<수>-beta.<n>`
- 설치 파일: `MusePcControlSetup-<버전>.exe`
- 에이전트·모니터·설치 파일·스킬 호환표의 버전을 함께 올립니다.

릴리스 절차는 [`RELEASING.md`](RELEASING.md), 자동 업데이트 매니페스트 형식은 [`UPDATE-MANIFEST.md`](UPDATE-MANIFEST.md)를 보세요.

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
