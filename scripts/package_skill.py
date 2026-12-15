#!/usr/bin/env python3
"""Package only skill resources and check the extracted installation before publishing."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]


def package(destination):
    files = [ROOT / n for n in ("README.md", "SKILL.md", "LICENSE", "compatibility.json")]
    for folder, suffix in [("scripts", ".py"), ("scripts", ".ps1"), ("scripts", ".sh"),
                           ("references", ".md"), ("references", ".json"), ("examples", ".kt"),
                           ("evals", ".json"), ("assets", ".png")]:
        files.extend(sorted((ROOT / folder).glob("*" + suffix)))
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / "skill.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as output:
            for path in files:
                output.write(path, "android-designkit/" + path.relative_to(ROOT).as_posix())
        with ZipFile(archive) as packed:
            packed.extractall(tmp)
        check = Path(tmp) / "android-designkit/scripts/validate_skill.py"
        subprocess.run([sys.executable, str(check)], check=True)
        with destination.open("xb") as stream:
            stream.write(archive.read_bytes())
    print(f"{len(files)} files packaged in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path)
    package(parser.parse_args().destination)
