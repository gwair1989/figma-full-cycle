#!/usr/bin/env python3
"""Check the selected CLI toolchain without opening a project or changing selection."""
import argparse
import re
import subprocess
import sys


MINIMUM = (27, 3)


def check_xcode():
    """Return the version and build selected by xcrun, honoring DEVELOPER_DIR."""
    try:
        result = subprocess.run(
            ["xcrun", "xcodebuild", "-version"],
            capture_output=True, text=True, errors="replace", timeout=20,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise RuntimeError(f"Cannot inspect Xcode: {error}") from error
    version = re.search(r"^Xcode (\d+(?:\.\d+){0,2})(?:[ \t].*)?$", result.stdout, re.M)
    build = re.search(r"^Build version (\S+)$", result.stdout, re.M)
    if result.returncode or not version or not build:
        raise RuntimeError("Cannot verify Xcode version/build. Check DEVELOPER_DIR and xcrun xcodebuild -version.")
    selected = version[1]
    if tuple(map(int, selected.split("."))) < MINIMUM:
        raise RuntimeError(f"Xcode {selected} ({build[1]}) selected. Check DEVELOPER_DIR.")
    return f"Xcode {selected} ({build[1]})"


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    try:
        print(check_xcode())
    except RuntimeError as error:
        sys.exit(f"Xcode 27.3+ required. {error}")
