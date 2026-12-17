"""Monthly report, accidentally promoted to a live blog."""
import os
from pathlib import Path

DIR = Path(__file__).resolve().parent
GATE = 140


def publish_once() -> None:
    post = (DIR / "line.txt").read_text(encoding="utf-8").strip()
    assert post, "nothing to publish, live blog or otherwise"
    assert "\n" not in post, "one post, one line"
    assert len(post) <= GATE, f"post exceeds {GATE} characters"
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(post + "\n", encoding="utf-8")
    print(post)


if __name__ == "__main__":
    publish_once()
