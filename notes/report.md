# 현대화 전후 비교

| 항목 | 원본 | 현대화 후 및 근거 |
|---|---|---|
| 환경 | Python 3.10.22, Django 4.0.10, Wagtail 2.16.3 | Python 3.12.16, Django 6.0.11, Wagtail 8.1.1. `.venv312/bin/python --version` 및 모듈 버전 확인. |
| 기능 및 API | 기준 테스트 3개 통과. 33개 경로의 보이는 글·링크와 페이지 API, 문의 및 데이터 수 기록 | 변경 없는 기준 테스트 3개 통과. `scripts/check-modernized.sh`는 현대화 DB와 미디어의 임시 복사본에서 실행한다. 검색어 13개에 대해 원본과 결과 URL 및 순서가 같음을 별도 확인했다. |
| 화면 | 500px Chromium, 외부 접속 차단 상태에서 모바일 메뉴 열기·닫기 확인 | 동일 조건에서 버튼, 초기 숨김, 열기·닫기 및 aria-expanded 확인. 전체 페이지 시각적 픽셀 비교는 하지 않았다. |
| DB | 페이지 31개, 이미지 37개 | 31개와 37개. 각 행의 공통 필드 각각 28개, 14개가 원본과 모두 일치한다. 새 빈 DB 마이그레이션과 `makemigrations --check --dry-run` 통과. |
| 원본 보존 | DB 및 미디어 별도 백업 | 원본 DB는 백업과 바이트 단위 일치, 원본 미디어 디렉터리는 백업과 재귀 비교 일치. |
| 기준점 | `legacy-behavior-baseline` 태그 | 테스트 및 `tests/expected`는 기준점에서 변경하지 않았다. |

원본 백업: `../bakerydemodb.before-modernize`, `../media.before-modernize`. 현대화 복사본: `../bakerydemodb.modernized`, `../media.modernized`.

현대화 서버 실행: `BAKERY_DB_PATH="$PWD/../bakerydemodb.modernized" BAKERY_MEDIA_ROOT="$PWD/../media.modernized" .venv312/bin/python manage.py runserver 127.0.0.1:8041`. 원본 보존을 위해 두 환경 변수를 지정한다. `check`에 관리자 URL 미설정 경고가 남는다. 관리자 화면과 운영 배포 설정은 확인 범위 밖이다.
