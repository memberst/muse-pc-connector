# Muse PC Control 변경 기록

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
