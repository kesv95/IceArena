# IceArena

아이스 아레나 로컬 2인 대전 게임입니다. 게임 화면은 HTML, CSS, JavaScript로 구성되어 있고, 로컬 실행을 위한 Flask 앱도 포함합니다.

## 실행

- **GitHub Pages:** [게임 열기](https://kesv95.github.io/IceArena/)
- **로컬 Flask 서버:** [앱 안내와 실행 방법](IceArena/README.md)을 참고하세요.

## 프로젝트 구조

- `IceArena/app/templates/`와 `IceArena/app/static/`: Flask 앱과 게임의 원본 파일
- `IceArena/tools/build_pages.py`: 원본 템플릿과 정적 파일에서 Pages 게시물을 생성
- `.github/workflows/pages.yml`: `main`에 푸시하면 GitHub Pages에 자동 배포

Pages 배포를 사용하려면 저장소의 **Settings → Pages → Build and deployment → Source**를 **GitHub Actions**로 설정하세요.
