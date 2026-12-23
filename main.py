"""The Cat Clearly Did Not Knock Over That Mug.

Ships the finished square picture beside this file and copies it to the
gate path. Standard library only, so it runs under `python3 -P -s` in a
bare grader container with nothing installed.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file() or source.stat().st_size == 0:
        raise SystemExit(f"missing shipped picture: {source}")
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_suffix(".png.part")
    shutil.copyfile(source, staging)
    if staging.stat().st_size != source.stat().st_size:
        raise SystemExit("copied picture is incomplete")
    os.replace(staging, target)


if __name__ == "__main__":
    main()
