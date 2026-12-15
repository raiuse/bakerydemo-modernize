# 차이 분석

| 범위 | 근거 | 위험 |
|---|---|---|
| 패키지 | requirements/base.txt:1,3 | Django 4.0과 Wagtail 2.16으로 고정되어 목표와 충돌한다. |
| 코드 | bakerydemo/settings/base.py:57,60 및 bakerydemo/urls.py:9 | 예전 Wagtail 앱과 import가 최신 판에서 제거되거나 이동할 수 있다. |
| 마이그레이션 | bakerydemo/breads/migrations/0001_initial.py:8-9 | 옛 import가 테스트 DB 생성과 기존 DB 마이그레이션을 막을 수 있다. |
| 메뉴·블로그·빵·매장·검색·문의 | bakerydemo/templates/ 및 각 앱 models.py | 템플릿 태그, 모델, 검색 API 변경으로 사용자에게 보이는 내용이 바뀔 수 있다. |
| API | bakerydemo/api.py | Wagtail 버전 변경으로 페이지 JSON이 바뀔 수 있다. |
| 데이터 | bakerydemo/settings/base.py DATABASES | 마이그레이션 전에 DB와 미디어를 백업하고 수 및 내용을 비교해야 한다. |
| 프런트 | bakerydemo/templates/base.html 및 includes/header.html | 모바일 메뉴가 구형 JS에 의존한다. |
