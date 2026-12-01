#!/usr/bin/env python3
"""ORCID -> publications, merged into a project's artifacts.

Owner: C.  Not implemented: this is the shape and the endpoints. ORCID is the replacement
for Google Scholar (which has no API and blocks programs).

Endpoint, no key needed:
    https://pub.orcid.org/v3.0/<orcid-id>/works
    Accept: application/json

For each work: title, year, doi (if any), type. Then for every DOI:
    Crossref: https://api.crossref.org/works/<doi>       (title, authors, journal, year)
    OpenAlex: https://api.openalex.org/works/doi:<doi>   (citation counts)

Rules:
  * cache every response in data/cache/ and skip the request if the file is there;
  * one request per second, at most; the workshop shares one internet address;
  * if OpenAlex answers "Rate limit exceeded", continue with Crossref.

    python scripts/fetch_orcid.py --orcid 0000-0002-1234-5678
"""
from __future__ import annotations

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orcid", required=True)
    args = parser.parse_args()
    print(f"TODO: fetch works for {args.orcid} from pub.orcid.org")
    print("TODO: cache in data/cache/, then write artifacts into the matching projects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
