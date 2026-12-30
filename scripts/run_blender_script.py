#!/usr/bin/env python3
"""
Run a Blender Python script headless.

Usage:
  python run_blender_script.py <script.py> [file.blend]
  BLENDER_EXECUTABLE=/path/to/blender python run_blender_script.py <script.py> [file.blend]

If file.blend is omitted, Blender starts with default scene and runs the script.
Script path can be absolute or relative to cwd.
"""

import os
import sys
import subprocess
import shutil


def find_blender():
    """Prefer BLENDER_EXECUTABLE env; else look for 'blender' on PATH."""
    exe = os.environ.get("BLENDER_EXECUTABLE")
    if exe:
        return shutil.which(exe) if os.path.isfile(exe) and os.access(exe, os.X_OK) else None
    return shutil.which("blender")


def main():
    if len(sys.argv) < 2:
        print("Usage: run_blender_script.py <script.py> [file.blend]", file=sys.stderr)
        sys.exit(1)

    script_path = os.path.abspath(sys.argv[1])
    if not os.path.isfile(script_path):
        print(f"Script not found: {script_path}", file=sys.stderr)
        sys.exit(1)

    blend_path = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else None
    if blend_path is not None and not os.path.isfile(blend_path):
        print(f"Blend file not found: {blend_path}", file=sys.stderr)
        sys.exit(1)

    blender = find_blender()
    if not blender:
        print(
            "Blender not found. Set BLENDER_EXECUTABLE or add Blender to PATH.",
            file=sys.stderr,
        )
        sys.exit(1)

    cmd = [blender]
    if blend_path:
        cmd.append(blend_path)
    if not blend_path:
        cmd.append("--factory-startup")
    cmd.extend(["--background", "--python-exit-code", "1", "--python", script_path])

    try:
        result = subprocess.run(cmd)
    except OSError as error:
        print(f"Cannot launch Blender: {error}", file=sys.stderr)
        sys.exit(1)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
