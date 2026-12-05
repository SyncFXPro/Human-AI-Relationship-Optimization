"""Compile the relationship game manuscript into a PDF beside this script."""

import subprocess
from pathlib import Path
from shutil import copyfile, which
from tempfile import NamedTemporaryFile


def main():
    compiler = which("pdflatex")
    if compiler is None:
        raise SystemExit("pdflatex not found. Install MiKTeX or TeX Live and add it to PATH.")

    source = Path(__file__).resolve().with_name("human_ai_relationship_game.tex")
    with NamedTemporaryFile(prefix="latex-", suffix=".tmp") as reservation:
        job = Path(reservation.name)
        command = [
            compiler,
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-output-directory={job.parent}",
            f"-jobname={job.stem}",
            source.name,
        ]
        try:
            # Later passes resolve references and settle the contents page numbers.
            for _ in range(3):
                result = subprocess.run(command, cwd=source.parent)
                if result.returncode:
                    return result.returncode
            copyfile(job.with_suffix(".pdf"), source.with_suffix(".pdf"))
        finally:
            for suffix in (".aux", ".log", ".out", ".toc", ".pdf"):
                job.with_suffix(suffix).unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
