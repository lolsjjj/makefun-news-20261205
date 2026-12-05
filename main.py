"""Entry for make.fun news-image-20261205.

Copies the bundled front-page image (entry.png, built for this entry) to
$MAKEFUN_OUTPUT_DIR/entry.png. Standard library only: the grader runs in a
bare Python 3.13 image with a read-only repository, so this program only
reads the bundled file next to it and writes to the output directory.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    with open(src, "rb") as f_src, open(dst, "rb") as f_dst:
        if f_src.read() != f_dst.read():
            raise SystemExit("copied entry.png does not match the bundled original")
    if os.path.getsize(dst) == 0:
        raise SystemExit("copied entry.png is empty")


if __name__ == "__main__":
    main()
