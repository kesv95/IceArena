from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "IceArena" / "app"
OUTPUT = ROOT / "_site"


def build() -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)

    (OUTPUT / "static").mkdir(parents=True)
    html = (APP / "templates" / "index.html").read_text(encoding="utf-8")
    replacements = {
        "{{ url_for('static', filename='style.css') }}": "./static/style.css",
        "{{ url_for('static', filename='game-config.js') }}": "./static/game-config.js",
        "{{ url_for('static', filename='game.js') }}": "./static/game.js",
    }
    for flask_path, static_path in replacements.items():
        html = html.replace(flask_path, static_path)
    if "{{ url_for" in html:
        raise ValueError("An unconverted Flask url_for expression remains in index.html")
    (OUTPUT / "index.html").write_text(html, encoding="utf-8")

    shutil.copytree(APP / "static", OUTPUT / "static", dirs_exist_ok=True)
    game_js = OUTPUT / "static" / "game.js"
    js = game_js.read_text(encoding="utf-8")
    flask_image_path = 'background.src = "/static/ice_arena_bg.png";'
    if flask_image_path not in js:
        raise ValueError("Could not find the Flask background image path in game.js")
    game_js.write_text(
        js.replace(flask_image_path, 'background.src = "./static/ice_arena_bg.png";'),
        encoding="utf-8",
    )
    (OUTPUT / ".nojekyll").touch()


if __name__ == "__main__":
    build()
