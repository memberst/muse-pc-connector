# GUI 복사 문구 설계

저장소 URL은 하드코딩하지 않고 설정값으로 분리합니다.

```json
{
  "github_repo_url": "",
  "skill_registry_url": "",
  "update_manifest_url": ""
}
```

`github_repo_url`이 비어 있으면 스킬 링크 줄을 생략하고, 스킬 본문 요약을 복사 문구에 직접 포함합니다.

## 1번: Tailscale 연결 정보 (기본)

```
Muse PC Control 연결 정보 (버전 <버전>)
- 주소: <tailscale-ip>:<port>
- 일회 페어링 코드: <code> (만료 <시각>)
- 스킬: <github_repo_url>/blob/v<버전>/skills/pc-control/SKILL.md

연결 절차: pair_request로 코드를 보내고, PC 승인 후 pair_status로 확인한 뒤
pair_claim으로 토큰을 받아 hello/ping/status/observe 순으로 확인해줘.
실제 토큰은 이 문구에 없어.
```

## 2번: 공개 HTTPS 초대 + MCP (보조)

```
Muse PC Control 초대 링크 (버전 <버전>)
- 초대: https://<pc>.<tailnet>.ts.net/invite/<code>
- 원격 MCP: https://<pc>.<tailnet>.ts.net/mcp
- 스킬: <github_repo_url>/blob/v<버전>/skills/pc-control/SKILL.md

MCP를 커넥터로 추가하고 claim 도구로 등록해줘. 코드는 일회용이고 만료돼.
```

## 규칙

- 복사 문구는 유니코드(CF_UNICODETEXT)로 기록해 한글이 깨지지 않게 합니다.
- 실제 토큰·비밀번호·개인 IP(테일넷 주소 제외)는 넣지 않습니다.
- 버전과 스킬 링크를 항상 함께 넣어, 받는 뮤즈가 호환성을 확인할 수 있게 합니다.
