"""The Cat Clearly Did Not Knock Over That Mug.

Ships the finished square picture beside this file and copies it to the
gate path. Standard library only, so it runs under `python3 -P -s` in a
bare grader container with nothing installed.
"""
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
