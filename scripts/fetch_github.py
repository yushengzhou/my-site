#!/usr/bin/env python3
"""GitHub repositories -> artifacts on a project page.

Owner: C.  Not implemented: this is the shape and the endpoints.

Public API, no key needed:
    https://api.github.com/users/<user>/repos?per_page=100&sort=updated
    https://api.github.com/repos/<user>/<repo>            (description, stars, language)
    https://api.github.com/repos/<user>/<repo>/languages

Careful: without a token GitHub allows 60 requests an hour per address, and the workshop
shares one address. Cache in data/cache/ and fetch once.

    python scripts/fetch_github.py --user example
"""
from __future__ import annotations

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user", required=True)
    args = parser.parse_args()
    print(f"TODO: list public repos of {args.user} via api.github.com")
    print("TODO: cache in data/cache/, then offer them as artifacts of type 'code'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
