#!/usr/bin/env python3
"""Convenience root wrapper for Universal Clipper Pipeline."""
import sys
from pathlib import Path

scripts_dir = Path(__file__).resolve().parent / ".agent" / "skills" / "universal-clipper" / "scripts"
sys.path.insert(0, str(scripts_dir))

from pipeline import main

if __name__ == "__main__":
    main()
