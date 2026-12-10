"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line — the thing an AI coding agent says in the instant
before it breaks production — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic, standard library only, no network access.
"""

import os
import tempfile

LINE = "Relax, this migration is reversible — I wrote the rollback in my head just now, while you were talking."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
