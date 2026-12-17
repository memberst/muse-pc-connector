# 스킬 공유 시스템

다른 뮤즈가 Muse PC Control과 각종 프로그램을 바로 사용할 수 있도록,
기초·연결·프로그램 스킬을 중심으로 공유합니다. 업무 방식은 사용자마다 다르므로
미리 고정 분류하지 않고, 각 사용자의 AI가 로컬에서 분류·축적합니다.

## 분류와 우선순위

| category | 뜻 | 예 |
|---|---|---|
| `foundation` | 네트워크·OS 공통 개념과 플랫폼별 기본 조작 | `network-basics`, `os-basics`, `windows-basics`, `linux-basics`, `macos-basics`, `android-basics` |
| `connection` | PC 접속과 안전 게이트 | `pc-control` |
| `program` | 특정 프로그램 사용법 | `excel`, `hangeul`, `cad-zwcad`, `powerpoint` |
| `workflow` | 사용자별 업무 방식. 기본은 로컬 축적, 공개는 일반형 예시만 | 로컬 업무 스킬, 예시 `construction-report` |
| `local` | 개인·현장 전용 절차 | `local-skills/` |

검색 우선순위는 **로컬 스킬 > 공개 스킬**입니다.
로컬 스킬은 공개 저장소에 올리지 않습니다.
공개 스킬은 누구나 쓸 수 있는 공통 프로그램 사용법 중심이며,
사용자별 업무 분류와 업무 방식은 `local-skills/`에 우선 축적합니다.

## 구조

```
skills/
├── index.json            # 레지스트리: 분류·프로그램·버전·호환·태그·공개 범위
├── docs/
│   ├── skill-search-and-apply.md
│   ├── skill-authoring-standard.md
│   └── local-skills.md
├── foundation/
│   ├── network-basics/
│   ├── os-basics/
│   ├── windows-basics/
│   ├── linux-basics/
│   ├── macos-basics/
│   └── android-basics/
├── pc-control/
├── excel/
├── hangeul/
├── cad-zwcad/
├── powerpoint/
└── construction-report/
local-skills/             # 개인용, 공개 저장소 제외
```

## 검색·적용

접속 시 `environment` 등으로 OS·네트워크·설치 앱·프로그램 버전을 먼저 감지하고,
설치된 프로그램과 맞는 스킬만 검색·fetch합니다. 설치되지 않은 프로그램의
스킬은 불러오지 않습니다. 이후 확인→행동→검증 → 부족하면 로컬 축적 또는
PR 제안 순서로 적용합니다.
자세한 절차는 [`docs/skill-search-and-apply.md`](docs/skill-search-and-apply.md)를 보세요.

## 새 스킬 추가

공개 저장소에서는 main 직접 수정이 금지되며, 모든 변경은 PR로 제안합니다.
AI 기여자는 저장소의 `AGENTS.md`와 `CONTRIBUTING.md`를 먼저 읽어 주세요.
PR에는 프로그램 버전, 재현 방법, 성공 증거, 실패 사례가 필수입니다.
릴리스 버전업은 검토 승인 후 관리자가 합니다.

1. 기존 스킬을 먼저 검색해 중복을 피합니다. 사용자별 업무 스킬은 공개 저장소에
   고정 분류를 만들지 말고 먼저 `local-skills/`에 분류·축적합니다.
2. [`_template/`](_template/)를 `skills/<이름>/`으로 복사하고
   frontmatter에 `name`, `description`, `category`, `program`, `platform`, `visibility`를 적습니다.
3. 상세 내용은 `references/`로 나눕니다.
4. `skills/index.json`에 분류, 프로그램, 플랫폼, 버전, 호환 범위, 태그,
   공개 범위, 의존 스킬을 등록합니다.
5. 비밀키·토큰·개인 IP가 들어가지 않았는지 검사합니다.

작성 표준은 [`docs/skill-authoring-standard.md`](docs/skill-authoring-standard.md),
로컬 분류는 [`docs/local-skills.md`](docs/local-skills.md)를 보세요.

## 버전 규칙

- 초기·미검증 문서는 `0.x.y`로 시작합니다.
- 호환 범위가 깨지는 변경은 주 버전을 올리고 `index.json`을 갱신합니다.
- GUI 복사 문구에는 스킬 링크와 버전이 함께 들어갑니다.
