# 로컬 민감 스킬 암호화 정책

## 분류 원칙

| 구분 | 내용 | 저장 형태 | 공개 여부 |
|---|---|---|---|
| 공개 스킬 | 기초 네트워크/OS, 연결, 프로그램 사용법 | 평문 `SKILL.md` | GitHub 공개 |
| 로컬 스킬 | 로컬 PC 업무 파일, 개인 경로, 현장 규칙, 민감 정보 | 본문 암호화 `.skill.enc.json` | 공개 저장소 제외 |
| 자격증명 | 토큰, 비밀번호, API 키 | OS 자격증명 저장소 | 스킬에 넣지 않음 |

업무 방식 자체는 사용자별 로컬 분류를 따르되, 공개해도 되는 일반형 절차만
공개 스킬로 승격합니다. 로컬 스킬에는 공개하면 안 되는 것만 둡니다.

## 암호화 방식

- Windows: DPAPI(`CryptProtectData`/`CryptUnprotectData`)로 현재 Windows
  사용자 계정에 바인딩합니다. UI 프롬프트는 금지하고, 애플리케이션
  엔트로피 라벨 `muse-pc-connector/local-skill/v1`을 함께 씁니다.
  다른 사용자 계정이나 다른 PC에서는 복호화되지 않습니다.
- macOS: Keychain, Linux: Secret Service, Android: Android Keystore를
  쓰는 설계입니다. 해당 제공자는 아직 구현되지 않았으며, 구현 전에는
  평문 저장을 거부하고 명시적 오류를 반환합니다.
- 토큰·비밀번호 자체는 암호화된 스킬에도 넣지 않습니다. 스킬에는
  자격증명이 어디에 있는지만 적고, 값은 자격증명 저장소에만 둡니다.
  암호화 유틸은 본문에 자격증명으로 보이는 패턴이 있으면 거부합니다.

## 파일 형식 (`.skill.enc.json`)

```json
{
  "format": "muse-local-skill",
  "format_version": 1,
  "metadata": {
    "name": "site-report",
    "category": "local",
    "tags": ["report"],
    "visibility": "private",
    "updated_at": "2026-12-17"
  },
  "crypto": {
    "provider": "windows-dpapi-user",
    "scope": "current-user",
    "entropy_label": "muse-pc-connector/local-skill/v1"
  },
  "ciphertext_b64": "<DPAPI 암호문 base64>"
}
```

- 평문 메타데이터는 검색에 필요한 최소만 둡니다: 이름, 분류, 태그,
  공개 범위, 갱신일. 경로·주소·현장명은 메타데이터에 넣지 않습니다.
- 본문 전체가 암호문입니다. 목록·검색은 메타데이터만 읽고 복호화하지
  않습니다.
- `visibility`는 `local` 또는 `private`만 허용합니다. `public`은
  거부합니다.

## 접근 규칙

- 검색 우선순위는 로컬 스킬이 공개 스킬보다 먼저입니다.
- AI는 작업에 필요한 스킬 하나만 복호화합니다. 전체를 한 번에
  복호화해 두지 않습니다.
- 복호화할 때마다 감사 로그(`local-skills-audit.jsonl`)에 시각, 스킬
  이름, 행위자, 성공 여부를 남깁니다. 본문 내용은 로그에 남기지 않습니다.
- 모니터 GUI에서 로컬 스킬을 잠글 수 있습니다. 잠긴 동안 복호화는
  차단되고 그 시도도 감사 로그에 남습니다. GUI에는 잠금/해제 상태,
  암호화된 스킬 수, 이름·공개 범위만 표시합니다.
- 로컬 스킬 내용은 공개 이슈·PR·채팅·로그에 복사하지 않습니다.
  공개 스킬로 승격할 때는 개인 경로·현장명·계약번호·내부 주소를
  제거하고 일반형 절차만 남깁니다.

## CLI (모니터 바이너리)

```text
muse-pc-control-monitor --local-skill-encrypt --input <본문.md> --name <slug> [--category local] [--tags a,b] [--output <파일.skill.enc.json>]
muse-pc-control-monitor --local-skill-list [--dir <local-skills 폴더>]
muse-pc-control-monitor --local-skills-status [--dir <폴더>]
muse-pc-control-monitor --local-skill-decrypt --input <파일.skill.enc.json> --actor <AI 이름>
muse-pc-control-monitor --local-skills-lock [--dir <폴더>]
muse-pc-control-monitor --local-skills-unlock [--dir <폴더>]
```

기본 폴더는 설치 폴더 아래 `local-skills/`입니다. 복호화 결과는 표준
출력으로만 나가며 파일로 남기지 않습니다.

## 한계

- DPAPI는 같은 Windows 사용자 계정으로 로그인한 프로세스라면 복호화할
  수 있습니다. 계정 자체가 탈취되면 보호가 약해지므로, 잠금 상태와
  감사 로그, 계정 보안을 함께 써야 합니다.
- 백업·PC 교체 시에는 원래 계정에서 복호화해 새 계정에서 다시
  암호화해야 합니다. 암호문 파일만 복사해서는 열리지 않습니다.
- 다른 OS 제공자는 설계만 있고 아직 구현·실기 검증되지 않았습니다.
