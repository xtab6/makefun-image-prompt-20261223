#!/usr/bin/env python3
"""One reusable image prompt that always works.

Line 1 is a fill-in-the-subject prompt: swap [subject] for anything and the
constraints (usual place, unstaged, 35mm, soft window light, muted colour,
slight grain) keep the result believable instead of glossy. Line 2 names the
one concrete detail the prompt forces into every frame, so the picture has a
specific, lived-in anchor rather than generic perfection.

The two lines together stay within the competition's 140-character gate.
"""

from pathlib import Path

PROMPT = (
    "[subject] in its usual place, unstaged 35mm photo, "
    "soft window light, muted colour, slight grain"
)
DETAIL = "Detail: a chipped enamel mug, steaming"
ENTRY = PROMPT + "\n" + DETAIL


def output_path() -> Path:
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted / "entry.txt"
    local = Path("output")
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.count("\n") == 1
    path = output_path()
    # Clean only the contents of the output folder, never the folder itself:
    # the grader mounts it, and removing it fails.
    for child in path.parent.iterdir():
        if child.is_file():
            child.unlink()
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
