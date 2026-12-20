#!/usr/bin/env python3
"""Check a self-hosted workerd version against the fixed release.

Usage: python3 check_version.py [version]
Example: python3 check_version.py v1.20260601.0

Fixed release per Check Point Research / Cloudflare: v1.20260619.1.
Managed Cloudflare Workers were fixed in production; this checker is only
for self-hosted workerd or Code Mode deployments. Never test against
managed Workers.
"""

import re
import sys

FIXED = (1, 20260619, 1)


def parse(version):
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", version.strip())
    if not match:
        return None
    return tuple(int(part) for part in match.groups())


def main():
    version = sys.argv[1] if len(sys.argv) > 1 else "v1.20260619.1"
    parsed = parse(version)
    print(f"workerd version given: {version}")
    print("fixed release:         v1.20260619.1")
    if parsed is None:
        print("status: could not parse version, check it by hand")
        return 2
    if parsed >= FIXED:
        print("status: at or past the fixed release")
        return 0
    print("status: BEFORE the fixed release, update self-hosted workerd")
    return 1


if __name__ == "__main__":
    sys.exit(main())
