# Muse PC Control 변경 기록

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
