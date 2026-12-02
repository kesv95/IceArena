# IceArena

아이스 아레나는 HTML, CSS, JavaScript로 만든 로컬 2인 실시간 아케이드 게임입니다. Flask 앱으로 로컬에서 실행하거나 GitHub Pages에서 플레이할 수 있습니다.

## 플레이

- [GitHub Pages에서 게임 열기](https://kesv95.github.io/IceArena/)
- 플레이어 1: `W A S D` 이동, `F` 함정 설치, `G` 펭귄 고드름
- 플레이어 2: 방향키 이동, `Enter` 함정 설치, `Shift` 펭귄 고드름
- 새 경기 / 재시작 버튼으로 판을 초기화합니다.

각 플레이어는 생명 3개로 시작합니다. 함정은 설치 후 3.8초 뒤 발동하며, 아이템을 얻으면 함정 한도나 폭발 범위가 늘어날 수 있습니다. 상대의 생명을 먼저 0으로 만들면 승리합니다. 8분 제한 시간이 끝나면 생명이 많은 플레이어가 이깁니다.

## 로컬에서 실행

Python 3.10 이상이 필요합니다. PowerShell에서 저장소 루트 기준으로 실행하세요.

```powershell
cd IceArena
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Flask
python main.py
```

브라우저에서 `http://127.0.0.1:5000`을 엽니다. 가상환경 활성화가 제한되는 경우에는 `\.venv\Scripts\python.exe main.py`로 직접 실행할 수 있습니다.

## 프로젝트 구조

- `IceArena/main.py`: Flask 실행 진입점
- `IceArena/app/__init__.py`, `IceArena/app/app.py`: Flask 앱과 메인 페이지 경로
- `IceArena/app/templates/index.html`: 게임 화면 템플릿
- `IceArena/app/static/`: 게임 JavaScript, 스타일, 배경 이미지 원본
- `index.html`, `static/`: GitHub Pages가 게시하는 정적 사이트 파일

Flask 원본과 Pages 정적 파일은 별도 사본으로 유지됩니다. 게임 화면이나 정적 파일을 수정할 때 두 위치의 대응 파일도 함께 갱신해야 합니다.
