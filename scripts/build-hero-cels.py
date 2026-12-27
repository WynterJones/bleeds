#!/usr/bin/env python3
"""Generate site/cels/bleeds-hero.cels.json — interactive 60KB Blood WASM PS2 hero stage."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site/cels/bleeds-hero.cels.json"


def build_hero_scene() -> dict:
    # 1280x960 transparent canvas matching setup.wynter.ai's crisp interactive stage
    nodes = [
        # Soft obsidian ground reflection ellipse
        {
            "id": "ground-shadow",
            "kind": "ellipse",
            "w": 840,
            "h": 88,
            "fill": "#E11D4822",
            "x": 640,
            "y": 838,
            "scale": [{"t": 0, "v": 0.78, "ease": "crisp"}, {"t": 540, "v": 1.0}],
            "opacity": [{"t": 0, "v": 0.25, "ease": "crisp"}, {"t": 460, "v": 1.0}],
        },
        # Centerpiece: BLEEDS PS2 memory card icon
        {
            "id": "bleeds-core",
            "kind": "image",
            "asset": "../img/brand/bleeds-icon.webp",
            "in_ms": 0,
            "w": 390,
            "h": 400,
            "x": 640,
            "y": [{"t": 0, "v": 520, "ease": "spring_pop"}, {"t": 620, "v": 495}],
            "scale": [{"t": 0, "v": 0.72, "ease": "spring_pop"}, {"t": 620, "v": 1.0}],
            "rot": [{"t": 0, "v": -10, "ease": "spring_settle"}, {"t": 720, "v": -2}],
            "interact": {
                "parallax": 12,
                "hover_lift": 10,
                "hover_scale": 1.04,
                "press_scale": 0.94,
                "select_lift": 16,
                "select_scale": 1.08,
                "dim_unselected": 0.72,
                "clickable": True,
                "label": "BLEEDS Core",
                "event": "core",
            },
        },
    ]

    # 6 orbiting clickable PS2 cutout stickers around the centerpiece
    orbit = [
        # (id, asset, in_ms, x_to, y_to, w, h, rot_to, label, event, parallax)
        ("n-sqlite", "../img/nodes/node-sqlite.webp", 120, 224, 240, 196, 200, -9, "Local SQLite", "sqlite", 8),
        ("n-speed", "../img/nodes/node-speed.webp", 210, 640, 146, 192, 190, -2, "6.5 ms Speed", "speed", 9),
        ("n-lock", "../img/nodes/node-lock.webp", 300, 1054, 240, 168, 226, 8, "Linear Locks", "lock", 8),
        ("n-dag", "../img/nodes/node-dag.webp", 390, 196, 650, 166, 232, -7, "Pure DAG", "dag", 10),
        ("n-daemon", "../img/nodes/node-zero-daemon.webp", 480, 1068, 652, 196, 204, 7, "Zero Daemon", "daemon", 10),
        ("n-agents", "../img/nodes/node-agents.webp", 570, 640, 810, 236, 170, 2, "Drop-In Agents", "agents", 11),
    ]

    for nid, asset, tin, tx, ty, w, h, rot, label, event, par in orbit:
        nodes.append({
            "id": nid,
            "kind": "image",
            "asset": asset,
            "in_ms": tin,
            "w": w,
            "h": h,
            "x": [{"t": tin, "v": 640, "ease": "spring_pop"}, {"t": tin + 680, "v": tx}],
            "y": [{"t": tin, "v": 495, "ease": "spring_pop"}, {"t": tin + 680, "v": ty}],
            "scale": [{"t": tin, "v": 0.42, "ease": "spring_pop"}, {"t": tin + 620, "v": 1.0}],
            "rot": [{"t": tin, "v": rot * 2.2, "ease": "spring_settle"}, {"t": tin + 680, "v": rot}],
            "opacity": [{"t": tin, "v": 0.0, "ease": "crisp"}, {"t": tin + 180, "v": 1.0}],
            "interact": {
                "parallax": par,
                "hover_lift": 14,
                "hover_scale": 1.06,
                "press_scale": 0.92,
                "select_lift": 22,
                "select_scale": 1.13,
                "dim_unselected": 0.56,
                "clickable": True,
                "label": label,
                "event": event,
            },
        })

    return {
        "id": "bleeds-hero",
        "width": 1280,
        "height": 960,
        "fps": 30,
        "duration_ms": 1500,
        "looping": False,
        "bg": "transparent",
        "poster_ms": 1500,
        "nodes": nodes,
    }


def main() -> None:
    scene = build_hero_scene()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(scene, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({len(scene['nodes'])} nodes)")


if __name__ == "__main__":
    main()
