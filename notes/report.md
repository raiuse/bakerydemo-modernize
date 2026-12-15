# 진행 보고

| 항목 | 원본 | 목표 결과 |
|---|---|---|
| 환경 | Python 3.10.22, Django 4.0.10, Wagtail 2.16.3 | Python 3.12.16 가상환경 생성. Django 6과 Wagtail 8.1은 오프라인 캐시에 없어 미설치 |
| 기능 | 33개 경로의 사용자 텍스트·링크와 페이지 API, 문의, 데이터 수를 테스트 3개로 확인 | 설치가 막혀 미확인 |
| DB | 페이지 31, 이미지 37. DB와 미디어 별도 백업 | 미마이그레이션 |
| 화면 | 원본 서버와 HTTP 응답 확인 | 모바일 메뉴 브라우저 조작 및 업그레이드 후 화면 미확인 |
| 기준점 | legacy-behavior-baseline 태그 | 목표 결과 커밋 없음 |

실행: `.venv/bin/python -m unittest tests.test_features` → 3 tests OK. `UV_OFFLINE=1`로 키트 캐시와 사용자 캐시에서 목표 설치를 시도했으며 Wagtail 8.1 부재로 실패했다. 키트 캐시 개별 검사에서 Django 6도 부재했다. 종속성 전체 목록은 해결이 중단되어 아직 알 수 없다.
