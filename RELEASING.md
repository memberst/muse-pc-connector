# 릴리스 절차

## 저장소 구조안

```
.
├── README.md            # distribution/README.md에서 복사
├── CHANGELOG.md
├── LICENSE              # 라이선스 확정 후 추가
├── SECURITY.md
├── skills/
│   ├── index.json       # 스킬 레지스트리
│   └── pc-control/
│       ├── SKILL.md
│       └── references/
├── rust-agent/
├── rust-monitor/
├── relay/
└── installer-rust/
```

주의: 내부 작업용 `README.md`(개인 IP·토큰 파일 경로 포함)는 그대로 공개하지 않습니다. 공개용은 `distribution/README.md`를 씁니다.

## 버전 태그

- 정식: `v1.0.3`
- 베타: `v1.1.0-beta.1`
- 설치 파일명: `MusePcControlSetup-1.0.3.exe`
- 에이전트·모니터 Cargo 버전, NSIS `VERSION`, GUI 표시, `skills/index.json` 호환 범위를 함께 맞춥니다.

## 릴리스 체크리스트

1. `CHANGELOG.md`에 버전 항목 추가
2. 비밀정보 검사: `python3 distribution/check-secrets.py distribution skills`
3. Windows 설치 파일 빌드, SHA-256 계산
4. 깨끗한 PC 또는 VM에서 설치·연결·제거 확인
5. GitHub Release 생성, 설치 파일과 `update-manifest.json` 첨부
6. 릴리스 노트에 변경점·알려진 한계·업그레이드 시 유지되는 설정 명시

## LICENSE 후보 (미확정)

| 후보 | 성격 | 비고 |
|---|---|---|
| MIT | 가장 permissive, 상업적 사용 허용 | 확산에 유리, 보증 없음 명시 |
| Apache-2.0 | MIT + 특허 조항 | 기업 사용자에게 친숙 |
| 비공개/소스 공개만 | 테스트 단계 유지 | 기여·재배포 제한 |

결정 전까지 저장소에 `LICENSE` 파일을 넣지 않습니다. 라이선스 없는 공개 저장소는 기본적으로 저작권 유보로 취급됩니다.
