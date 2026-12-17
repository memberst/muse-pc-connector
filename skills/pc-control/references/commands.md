# 화면·입력·파일·터미널 사용법

## 화면

- `observe`: UI 요소, OCR 텍스트, 관찰 ID, 요소 번호를 한 번에 받습니다. 이미지보다 먼저 씁니다.
- `frame`: 변경 타일 JPEG를 받습니다. 캔버스 화면(CAD·문서 배치) 판단에 씁니다.
- `find`, `wait_label`, `extract`, `dialog_state`: 라벨 검색과 대기, 구조 추출.
- 관찰은 30초 뒤 만료됩니다. 오래된 관찰 ID로 행동하면 거부됩니다.

## 입력·창

- `action`: 이동·클릭·스크롤·타이핑·키 조합. 라벨/요소 번호 우선, 좌표는 마지막 수단.
- `open_app`: 앱 이름(`name` 또는 `app`)으로 실행. 시작 메뉴 바로가기를 찾습니다.
- `activate_window`, `window_layout`, `list_windows`: 창 활성화와 배치.
- `form_fill`, `file_dialog`, `inspect_menu`: 폼 입력과 대화상자 처리.
- `sequence`, `wait_event`, `reflex_arm`: PC 내부에서 묶음 실행과 조건 대기. 왕복을 줄입니다.

## 클립보드·프로세스·카메라

- `clipboard_read/write/restore`: 쓰기 전 내용을 2분 안에 복원할 수 있습니다.
- `process_list`, `process_kill`: 보호 프로세스는 종료가 차단됩니다.
- `camera_snap`: `confirm=true`가 필요합니다.

## 파일

- `file_stat`, `file_download`, `file_upload_begin/chunk/commit/abort`: 청크 전송, SHA-256 검증, 백업 후 원자 교체.

## 터미널

- `terminal`: 기본 dry-run. READONLY/REVERSIBLE/GUARDED/BLOCKED 게이트를 거칩니다.
- `rollback`: 게이트 백업 매니페스트로 되돌립니다.
- 허용 루트 밖 경로는 거부됩니다.
