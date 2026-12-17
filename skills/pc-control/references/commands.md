# 화면·입력·파일·터미널 사용법

## 화면

- `observe`: UI 요소, OCR 텍스트, 관찰 ID, 요소 번호를 한 번에 받습니다. 이미지보다 먼저 씁니다.
- `frame`: 이미지 지각. 기본(legacy)은 변경 클러스터 JPEG입니다. `mode=auto`를 쓰면 키프레임/delta crop/no-change를 자동 선택하고, `mode=crop`(`region`), `mode=window`, `mode=dialog`, `mode=annotated`(요소 번호 오버레이)도 됩니다. 응답 `image`에 kind/바이트/해상도/변경 rect/변경 비율/keyframe_id/crop 좌표 변환/시간과 `scope_class`(none/small/medium/large), `scope_area_ratio`, 누적 `scope_metrics`가 들어갑니다. `status`의 `image_pipeline.scope_metrics`로 큰 창/작은 영역 비중을 확인할 수 있습니다. 전체 화면을 반복해서 받지 말고 auto나 crop을 먼저 쓰세요.
- `observe`는 기본 이미지 없음입니다. 필요할 때만 `include_image=true` 또는 `image_mode=auto|crop|window|dialog|annotated`를 주세요. `use_cache=true`면 픽셀 무변경 시 UIA 재조회를 건너뛰고 `observation_cache`로 hit 여부를 알려줍니다(비밀번호·OCR 텍스트·값은 캐시하지 않음).
- `find`, `wait_label`, `extract`, `dialog_state`: 라벨 검색과 대기, 구조 추출. 이름/AutomationId 정확 검색은 targeted UIA를 먼저 쓰고 `search_mode`로 경로를 알려줍니다.
- 관찰은 30초 뒤 만료됩니다. 오래된 관찰 ID로 행동하면 거부됩니다.

## 입력·창

- `action`: 이동·클릭·스크롤·타이핑·키 조합. 라벨/요소 번호 우선, 좌표는 마지막 수단. `expected_foreground_title`, `expected_foreground_process_id`, `expected_foreground_window_id` 가드를 주면 입력 직전 전경 창이 다를 때 실행하지 않습니다. `verify_level`은 `none`/`light`/`full`이며 기존 `verify=true`는 full입니다.
- `open_app`: 앱 이름(`name` 또는 `app`)으로 실행. 시작 메뉴 바로가기를 찾습니다.
- `activate_window`, `window_layout`, `list_windows`: 창 활성화와 배치.
- `form_fill`, `file_dialog`, `inspect_menu`: 폼 입력과 대화상자 처리.
- `sequence`, `wait_event`, `reflex_arm`: PC 내부에서 묶음 실행과 조건 대기. 왕복을 줄입니다.

## 클립보드·프로세스·카메라

- `clipboard_read/write/restore`: 쓰기 전 내용을 2분 안에 복원할 수 있습니다.
- `process_list`, `process_kill`: 보호 프로세스는 종료가 차단됩니다.
- `camera_snap`: `confirm=true`가 필요합니다.

## 파일

- `file_search`: 파일명 검색. Everything ES/IPC가 응답하면 Everything을, 아니면 허용 루트 제한 폴더 검색을 씁니다. `query`, `extensions`, `roots`, `max_results`, `sort=recent|name|size|path`, `exact_filename_priority`를 지원합니다. 결과에는 이름·전체 경로·크기·수정 시각이 들어갑니다.
- `file_search_status`: Everything 연결/미설치/IPC 상태와 현재 제공자를 확인합니다.
- `file_stat`, `file_download`, `file_upload_begin/chunk/commit/abort`: 청크 전송, SHA-256 검증, 백업 후 원자 교체.

## 터미널

- `terminal`: 기본 dry-run. READONLY/REVERSIBLE/GUARDED/BLOCKED 게이트를 거칩니다.
- `rollback`: 게이트 백업 매니페스트로 되돌립니다.
- 허용 루트 밖 경로는 거부됩니다.

## 작업 기록·이벤트 (1.0.5부터)

- 모든 작업(session/sequence/reflex/단일 행동) 응답에 `task_id`, `task_state`, `failure_class`, `timings_ms`(관찰/판단대기/실행/검증 분리)가 붙습니다. 기존 필드는 그대로입니다.
- `task_status`: 현재 작업 상태·전이 이력, 최근 작업 이력, 구간별 지연 p50/p95, 이벤트 큐 통계, 현재 설정을 봅니다.
- `events`: `since_seq` 이후 의미 이벤트(`foreground_changed`, `dialog_appeared`, `user_input_started`, `pixel_region_changed`, `element_enabled`, `task_deadline_near`, `task_state_changed`)를 가져옵니다. 처리한 만큼 `ack_seq`로 지울 수 있습니다. 화면 원본이나 입력 원문은 들어 있지 않고 최소 라벨+해시만 있습니다.
- `sequence`에 `goal`을 주면 작업 목표로 기록되고, 중단된 작업은 같은 `task_id`로 다시 보내면 완료 단계를 건너뛰고 이어서 실행합니다. 사용자 입력으로 멈추면 `task_state=paused_by_user`, `resumable=true`로 돌아오니, 사용자가 손을 뗀 뒤 같은 `task_id`로 재개하세요. 전경 변경·위험으로 멈추면 `paused_for_safety`, 대상이 모호하면 `blocked_needs_judgment`입니다 — 원인을 확인한 뒤 재개하세요.
- 실패 분류 `failure_class`: `target-not-found`, `foreground-changed`, `user-interrupted`, `ambiguous`, `unsafe`, `timeout`, `unverified`. 분류가 없으면 null입니다.

## 큰 창 찾기·말풍선·안내 (1.0.6부터)

- `find`/`wait_label`/라벨 행동은 신선한 창별 요소 인덱스를 먼저 쓰고, 없으면 targeted UIA로 찾습니다. 실제 클릭 전에는 인덱스/UI 지도 후보를 point UIA로 다시 검증하며, 다르면 stale로 버리고 일반 찾기로 돌아갑니다. 응답 `search_mode`와 `search_attempts`로 경로를 확인하세요.
- OCR 병렬 경주는 기본 꺼져 있습니다. UIA로 안 잡히는 화면에서만 `race_ocr=true`를 주세요. 의미 압축도 기본 꺼져 있으며, 큰 창에서 후보만 필요할 때 `semantic_compression=true`와 `goal`을 주세요.
- `element_search_status`/`search_metrics`로 인덱스·UI 지도·프리페치 상태와 모드별 성공률·stale·p50/p95를 봅니다. `prefetch_elements`는 전경 창 인덱스를 미리 읽습니다(사용자 입력 중에는 시작하지 않음).
- 성공한 라벨 행동에 `skill_id`를 주면 선택자 경로가 로컬에 쌓입니다. `record_skill_path`로 명시 기록하고 `replay_skill`로 단계별 검증하며 재생합니다. 실패하면 `fallback_required=true`가 오니 일반 찾기로 복귀하세요. 입력값은 캐시에 저장되지 않습니다.
- `avatar_message`로 커서 아바타 말풍선에 짧은 알림을 띄웁니다(`text`, `priority=info|status|warning`, `ttl_seconds`, `replace`, `clear`). 입력 원문·비밀번호·민감 정보는 넣지 마세요. 사용자 입력 중에는 아바타와 말풍선이 모두 숨습니다. 답이 필요한 질문·승인은 말풍선만으로 처리하지 마세요.
- 사용법을 차례로 알려줄 때는 `guide_start`(title, steps[{text, target_label, automation_id, rect, advance_on}])로 안내 모드를 시작하고 `guide_next`/`guide_skip`/`guide_back`/`guide_stop`으로 진행합니다. 안내 모드는 자동 조작하지 않습니다.
