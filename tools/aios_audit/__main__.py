"""Module entry point: ``python -m aios_audit`` with tools/ on PYTHONPATH."""

import sys

from .cli import main

sys.exit(main())
