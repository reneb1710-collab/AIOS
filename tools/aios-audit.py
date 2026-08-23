#!/usr/bin/env python3
"""Launcher for the aios-audit CLI.

Usage:
    python tools/aios-audit.py [options]
    python tools/aios-audit.py --repo C:\\path\\to\\repo --json
"""

import sys
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from aios_audit.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
