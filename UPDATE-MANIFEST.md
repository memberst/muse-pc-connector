# GitHub Releases 자동 업데이트 매니페스트 (1.0.3 구현)

자동 업데이트는 1.0.3부터 구현되어 있습니다. 실제 릴리스 게시는 저장소 생성 후 별도로 합니다.

각 GitHub Release에 `update-manifest.json`을 첨부합니다.

```json
{
  "version": "1.0.3",
  "channel": "stable",
  "released_at": "2026-12-17T00:00:00+09:00",
  "min_supported_version": "1.0.0",
  "installer": {
    "url": "https://github.com/memberst/muse-pc-connector/releases/download/v1.0.3/MusePcControlSetup-1.0.3.exe",
    "sha256": "<64자리 hex>",
    "size_bytes": 0
  },
  "release_notes_url": "https://github.com/memberst/muse-pc-connector/releases/tag/v1.0.3",
  "skill": {
    "name": "pc-control",
    "version": "1.0.3",
    "url": "https://github.com/memberst/muse-pc-connector/blob/v1.0.3/skills/pc-control/SKILL.md"
  }
}
```

구현 규칙:

- 다운로드 후 SHA-256 검증, 가능하면 코드 서명 검증
- 터미널 창 없이 조용한 설치, 실패 시 이전 버전 롤백
- 토큰·설정·장치 신원·아바타·충돌 방지 설정 유지
- GUI: 현재 버전, 업데이트 확인, 자동 업데이트 on/off, stable/beta 채널
- 기본 저장소는 https://github.com/memberst/muse-pc-connector이며 github_repo_url/update_manifest_url 설정으로 바꿀 수 있음
