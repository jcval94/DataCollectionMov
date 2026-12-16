#!/usr/bin/env python3
"""Rebuild the current scientific guide and versioned review packets from frozen evidence."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parent/"visualization/integration/build.py"),run_name="__main__")
