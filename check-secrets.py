#!/usr/bin/env python3
"""배포 패키지에 비밀키·토큰·개인 IP가 섞였는지 검사한다.

사용: python3 distribution/check-secrets.py [경로 ...]
종료 코드: 0=깨끗함, 1=의심 항목 발견
"""
import re
import sys
from pathlib import Path

PATTERNS = [
    ("tailscale-ip", re.compile(r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b")),
    ("private-ip", re.compile(r"\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")),
    ("bearer-token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{12,}")),
    ("api-key", re.compile(r"(?i)(api[_-]?key|secret|password|passwd)\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("token-file", re.compile(r"token-(?:node|owner)|relay_token\.txt|windows_mcp_token")),
    ("private-key", re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
]
# 대역 표기(100.64.0.0/10)와 자리표시자는 허용
ALLOW = re.compile(r"100\.64\.0\.0/10|<[^>]+>|\.example|자리표시자")
TEXT_SUFFIXES = {".md", ".json", ".txt", ".py", ".toml", ".nsi", ".ps1", ".sh", ".yml", ".yaml", ""}


def scan(root: Path):
    hits = []
    files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES or path.name == Path(__file__).name:
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="strict").splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for lineno, line in enumerate(lines, 1):
            for name, pattern in PATTERNS:
                if pattern.search(line) and not ALLOW.search(line):
                    hits.append(f"{path}:{lineno}: [{name}] {line.strip()[:120]}")
    return hits


def main(argv):
    roots = [Path(a) for a in argv[1:]] or [Path("distribution"), Path("skills")]
    hits = []
    for root in roots:
        if not root.exists():
            print(f"경로 없음: {root}")
            return 1
        hits.extend(scan(root))
    if hits:
        print("의심 항목 발견:")
        print("\n".join(hits))
        return 1
    print(f"검사 통과: {', '.join(str(r) for r in roots)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
