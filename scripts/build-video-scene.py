#!/usr/bin/env python3
"""Generate video/bleeds-45s.cels.json — 45s PS2-inspired kinetic typography commercial."""

from __future__ import annotations

import json
from pathlib import Path

from video_beats_intro import BG, add_intro_beats
from video_beats_proof import add_proof_beats

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "video" / "bleeds-45s.cels.json"


def build_nodes() -> list[dict]:
    nodes: list[dict] = []
    add_intro_beats(nodes)
    add_proof_beats(nodes)
    return nodes


def main() -> None:
    scene = {
        "id": "bleeds-45s",
        "width": 1280,
        "height": 720,
        "fps": 30,
        "duration_ms": 45000,
        "looping": False,
        "bg": BG,
        "poster_ms": 17600,
        "audio": [
            {
                "path": "soundtrack.mp3",
                "start_ms": 0,
                "volume": 0.92,
                "role": "music",
            }
        ],
        "nodes": build_nodes(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(scene, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({len(scene['nodes'])} nodes)")


if __name__ == "__main__":
    main()
