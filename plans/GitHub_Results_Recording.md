# 결과물 및 실행 기록 규칙

## 1. 기본 저장 위치

최종 작업 원본은 `eric-cwkim/daily-data-lab` GitHub 저장소에 둔다. 기존 프로젝트의 코드 변경은 각각의 원래 저장소에 저장하고, 실습 저장소에서는 링크로 연결한다.

| 경로 | 내용 |
|---|---|
| `README.md` | 목적, AI-assisted 표시, 실행 방법, 인덱스 링크 |
| `plans/GitHub_30Day_Plan.md` | 날짜별 계획과 작업 범위 |
| `plans/GitHub_Daily_Runbook.md` | 예약 정보와 실행·복구 절차 |
| `plans/GitHub_Results_Recording.md` | 이 기록 규칙 |
| `labs/YYYY-MM-DD-topic/README.md` | 문제, 데이터 출처/합성 여부, 실행 명령, 실제 결과, 짧은 해설 |
| `labs/YYYY-MM-DD-topic/solution.py` 또는 `solution.sql` | 실행 가능한 풀이 |
| `labs/YYYY-MM-DD-topic/verify.py` | 필요할 때만 추가하는 의미 있는 결과·경계 사례 검증 |
| `labs/YYYY-MM-DD-topic/results.json` | 실제 실행 산출값; 작은 결과만 저장 |
| `labs/README.md` | 날짜·주제·상태·실습 링크 인덱스 |
| `logs/YYYY-MM-DD.json` | 날짜별 실행 상태와 근거 |
| `reports/week-01.md` ~ `week-04.md` | 주간 완료·실패·보류·다음 작업 |
| `reports/month-01.md` | 최종 결과, 우수 실습, 프로젝트 개선, 미완료 항목 |

임시 다운로드, 가상환경, 캐시, 대형 모델, 토큰, 불필요한 노트북 출력은 커밋하지 않는다. 같은 결과물을 여러 저장소에 복제하지 않는다.

## 2. 날짜별 로그 스키마

아래는 템플릿이며 실행 결과가 아니다. 실제 값은 실행 후 채운다. 모르는 값은 null로 남긴다.

```json
{
  "date_local": "YYYY-MM-DD",
  "timezone": "America/Los_Angeles",
  "day": 1,
  "planned_level": "M",
  "status": "planned",
  "started_at": null,
  "finished_at": null,
  "tasks": [],
  "artifacts": [],
  "checks": [],
  "commits": [],
  "pull_requests": [],
  "contribution_graph_status": "not_checked",
  "blockers": [],
  "next_action": null,
  "attempts": []
}
```

필드별 규칙:

- status: planned / running / completed / partial / failed / blocked / skipped_already_done.
- day는 2026-12-13부터의 달력 날짜 차이 + 1이다. 2026-12-18 개정 이후 일요일에는 로그 파일 자체를 만들거나 수정하지 않는다. 과거 일요일 실행 기록은 보존한다.
- tasks: 계획 항목, 실제 수행한 항목, 상태, 대체했다면 이유. 수행하지 않은 작업을 완료로 적지 않는다.
- artifacts: 저장소 이름, 파일 경로, 실제 GitHub URL, 데이터 종류(synthetic/public/derived).
- checks: 실제 실행 명령, 실행 환경 버전, 종료 코드, 확인한 기대값과 관측값. 실행하지 않은 검증은 not_run과 이유.
- commits: 실제 SHA, URL, 저장소, author_login. 자신의 로그 파일을 만드는 마지막 커밋 SHA는 파일 안에 다시 쓰지 않는다. 무한 자기 참조 커밋을 피하고 예약 실행 응답에서 해당 링크를 전달한다.
- pull_requests: 실제 PR URL, open/merged 상태. 열린 PR과 기본 브랜치 반영을 구분한다.
- contribution_graph_status: not_checked / observed / pending_refresh / unavailable. 커밋 성공을 잔디 표시 확인으로 바꿔 쓰지 않는다.
- attempts: 재시도 시 이전 실패 원인과 완료된 단계 유지. 같은 날짜 파일을 덮어쓸 때 최신 GitHub SHA를 사용한다.

## 3. 실습 README 양식

1. 제목과 질문: 무엇을 확인하는가.
2. 데이터: 출처, 범위, 합성 여부, 재현에 필요한 조건.
3. 실행 방법: 작업 디렉터리와 정확한 명령.
4. 결과: 실제 실행에서 얻은 값과 기대값 비교.
5. 해석: 2~5문장, 한계 포함.
6. 검증: 경계 사례와 검증 명령. 문서만 바꾸는 경우 검토 항목.

## 4. 주간·월간 집계

| 지표 | 집계 규칙 |
|---|---|
| 예정 실행 수 | 해당 날짜까지 개정 계획에 예정된 실행일 수. 12월 20일·27일, 1월 3일·10일 휴무 제외 |
| 실행 확인 수 | 실제 started_at이 있는 날짜 수 |
| 완료 실습 수 | 검증과 파일 링크가 있는 completed 실습 수 |
| 성공률 | 완료 날짜 / 실제 실행 날짜; 실행 0이면 산출하지 않음 |
| 기존 프로젝트 개선 | 검증된 변경과 링크가 있는 작업 수 |
| 게시된 커밋 | API로 확인한 실제 커밋 수; PR 이벤트와 합산하지 않음 |
| 잔디 표시 | 실제 관측한 경우에만 기록; 미확인 수 별도 |
| 보류 항목 | 이유, 영향, 다음에 필요한 조치 |

휴무일은 실패·누락으로 세지 않고 실행일 분모에서 제외한다. 이번 기간은 과거 1~6일차를 포함해 실행 예정일 26일이며, 실제 수행·성공 수와 구분한다. 2027-01-11 종료일은 유지한다.

월간 보고서는 실습 목록, 두 프로젝트 변경 요약, 대표 결과물 3개, 검증 현황, 다음 달 추천을 포함한다. 일별 커밋 수는 운영 기록이며 실력이나 생산성의 단독 지표로 사용하지 않는다.

## 5. 최초 설정 완료 기록 — 2026-12-12 당시 기록

현행 예약과 휴무 규칙은 GitHub_Daily_Runbook.md 및 GitHub_30Day_Plan.md의 2026-12-18 개정 내용을 따른다.

- 계정: eric-cwkim. 새 공개 저장소 daily-data-lab 생성과 연결 도구의 읽기·쓰기 확인 완료.
- 기본 브랜치: main. 설정 커밋 작성자는 GitHub API에서 eric-cwkim으로 확인.
- 실행 점검: Python 3.14.0, `python3 examples/setup_smoke.py`, 종료 코드 0. 합성 데이터 count=3, total=60.
- 예약: 매일 LA 시간 00:00, 2026-12-13 시작, 30회 후 종료. 등록 응답의 활성 상태와 다음 실행 시각 확인.
- 현재 실습 완료 수: 0. 설정 점검을 1일차 실습으로 세지 않는다.
- 기여 그래프: 아직 화면에서 표시를 확인하지 않음.
- 다음 조치: 첫 정규 실행에서 1일차 실습과 날짜별 기록을 생성한다.
