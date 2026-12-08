"""Run a full authoring audit, including diagnostics in imported stub files."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "cassandra-stubs"


def main():
    # Use a normal source root so Pyright analyzes the stubs as workspace
    # files instead of mapping them to the installed PEP 561 overlay.
    with TemporaryDirectory(prefix="scylla-pyright-") as directory:
        workspace = Path(directory)
        shutil.copytree(SOURCE, workspace / "cassandra")
        venv = Path(sys.prefix)
        config = {
            "include": ["cassandra"],
            "venvPath": str(venv.parent),
            "venv": venv.name,
            "pythonVersion": "3.14",
        }
        (workspace / "pyrightconfig.json").write_text(json.dumps(config), encoding="utf-8")
        run = subprocess.run(
            [sys.executable, "-m", "pyright", "--outputjson"],
            cwd=workspace,
            capture_output=True,
            text=True,
        )
        report = json.loads(run.stdout)
        if report["summary"]["filesAnalyzed"] != len(list(SOURCE.rglob("*.pyi"))):
            raise RuntimeError(f"Incomplete Pyright scan. {run.stderr}")
        for diagnostic in report["generalDiagnostics"]:
            source = Path(diagnostic["file"]).relative_to(workspace / "cassandra")
            diagnostic["file"] = str(SOURCE / source)
        print(json.dumps(report, indent=2))
        return run.returncode


if __name__ == "__main__":
    raise SystemExit(main())
