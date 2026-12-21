# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import ast
import os
import subprocess
import sys
from pathlib import Path

CORE_SRC = Path(__file__).resolve().parents[1] / "src"


def _imported_modules(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.add(node.module)
    return names


def test_core_never_imports_services():
    offenders = [
        f"{path.relative_to(CORE_SRC)}: {module}"
        for path in CORE_SRC.rglob("*.py")
        for module in _imported_modules(path)
        if module == "accelbyte_sdk.services" or module.startswith("accelbyte_sdk.services.")
    ]
    assert offenders == []


def test_core_runs_without_any_service_installed():
    # Only core/src on the path, so no service package can be found.
    script = (
        "import accelbyte_sdk\n"
        "from accelbyte_sdk import AccelByteSDK\n"
        "sdk = AccelByteSDK(base_url='https://example.test', client_id='c', client_secret='s', namespace='n')\n"
        "sdk.raw()\n"
        "import importlib.util\n"
        "assert importlib.util.find_spec('accelbyte_sdk.services') is None\n"
    )
    env = {**os.environ, "PYTHONPATH": str(CORE_SRC)}
    result = subprocess.run(
        [sys.executable, "-c", script], env=env, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
