#!/usr/bin/env python3
"""build/site-data.json -> build/graph.json, the skill graph.

Owner: C.  This is a minimal working bipartite graph (skills <-> projects). C owns it now:
layouts, weights, colours, clustering and the filtering belong here, not in the page.

    python scripts/build_graph.py
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def shown(path: Path) -> str:
    """Path as written in output: relative to the project when possible."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "build" / "site-data.json")
    parser.add_argument("--out", type=Path, default=ROOT / "build" / "graph.json")
    args = parser.parse_args()

    if not args.data.exists():
        print(f"no such file: {args.data}\nrun: python scripts/assemble.py")
        return 1

    data = json.loads(args.data.read_text(encoding="utf-8"))

    degree: dict[str, int] = {}
    for edge in data["edges"]:
        degree[edge["skill"]] = degree.get(edge["skill"], 0) + 1

    nodes = [
        {
            "id": f"skill:{skill['id']}",
            "label": skill["label"],
            "kind": "skill",
            "category": skill["category"],
            "degree": degree.get(skill["id"], 0),
        }
        for skill in data["skills"]
    ] + [
        {"id": f"project:{project['id']}", "label": project["title"], "kind": "project"}
        for project in data["projects"]
    ]

    edges = [
        {
            "id": f"{edge['skill']}--{edge['project']}",
            "source": f"skill:{edge['skill']}",
            "target": f"project:{edge['project']}",
            "weight": edge.get("weight", 1),
        }
        for edge in data["edges"]
    ]

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps({"nodes": nodes, "edges": edges}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {shown(args.out)}: {len(nodes)} nodes, {len(edges)} edges")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
