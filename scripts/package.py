"""Build the hand-in zip (section 7 of the project description).

    python scripts/package.py [--report PDF] [-o ZIP]

The zip holds the source code, the tests, the own task sets and the report
PDF, all at the root of the archive. Only the paths listed in INCLUDE go
in, so caches, .git*, .vscode/, .venv/, notes/ and stray files stay out.
"""

import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent      # the repo: rt-scheduler/
PROJECT = ROOT.parent.parent                       # the course project folder

# Files and folders copied into the zip, relative to ROOT.
INCLUDE = ["project", "README.md", "requirements.txt", "pytest.ini",
           "rtsched", "scripts", "tests", "tasksets"]
SKIP_DIRS = {"__pycache__", ".pytest_cache"}
SKIP_SUFFIXES = {".pyc"}


def files_to_pack() -> list[Path]:
    """Every file under INCLUDE, without caches, in sorted order."""
    files = []
    for name in INCLUDE:
        path = ROOT / name
        if path.is_file():
            files.append(path)
        else:
            for file in path.rglob("*"):
                if (file.is_file() and file.suffix not in SKIP_SUFFIXES
                        and not SKIP_DIRS & set(file.relative_to(ROOT).parts)):
                    files.append(file)
    return sorted(files)


def add(archive: zipfile.ZipFile, source: Path, name: str, executable: bool = False) -> None:
    """Add one file under `name`; the mode bits are set so ./project stays executable."""
    info = zipfile.ZipInfo(name, date_time=(2026, 12, 8, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3                           # 3 = Unix, so unzip reads the mode bits
    mode = 0o755 if executable else 0o644
    info.external_attr = (0o100000 | mode) << 16     # regular file + permissions (Unix)
    archive.writestr(info, source.read_bytes())


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the hand-in zip.")
    parser.add_argument("--report", type=Path, default=PROJECT / "report" / "main.pdf",
                        help="report PDF (default ../../report/main.pdf)")
    parser.add_argument("-o", dest="output", type=Path, default=PROJECT / "rt-scheduler.zip",
                        help="zip to write (default ../../rt-scheduler.zip)")
    args = parser.parse_args()

    if not args.report.is_file():
        print(f"error: report not found: {args.report}", file=sys.stderr)
        return 1

    files = files_to_pack()
    with zipfile.ZipFile(args.output, "w") as archive:
        for file in files:
            name = file.relative_to(ROOT).as_posix()
            add(archive, file, name, executable=(name == "project"))
        add(archive, args.report, "report.pdf")

    print(f"{len(files) + 1} files written to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
