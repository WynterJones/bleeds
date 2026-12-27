#!/usr/bin/env python3
"""Generate cohesive PS2-inspired Bleeds web assets via Astra (Codex built-in image_gen)."""

from __future__ import annotations

import concurrent.futures
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANCHOR_ICON = ROOT / "brand" / "bleeds-icon.png"
ANCHOR_SPLASH = ROOT / "brand" / "bleeds-splash.png"

ASSETS: list[dict[str, str]] = [
    # 6 transparent-BG PS2 clickable <cels-player> cutout nodes
    {
        "id": "node-sqlite",
        "out": str(ROOT / "site/img/nodes/node-sqlite.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "yes",
        "prompt": (
            "Generate a single isolated glossy 2.5D sticker-style icon on a genuinely TRANSPARENT background (1:1 square). "
            "Match the EXACT obsidian translucent plastic, crimson crystal glow, thick dark outlines, and crisp bright white outer die-cut sticker border of the attached BLEEDS reference icon. "
            "Subject: a sleek PlayStation 2 style translucent smoked-obsidian memory card dock holding a glowing crimson-and-pearl crystalline database disk stack with a tiny cyan LED glint. "
            "Centered, bold simple silhouette that reads at small size, ZERO text or letters anywhere, genuine alpha transparency outside the white sticker border."
        ),
    },
    {
        "id": "node-speed",
        "out": str(ROOT / "site/img/nodes/node-speed.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "yes",
        "prompt": (
            "Generate a single isolated glossy 2.5D sticker-style icon on a genuinely TRANSPARENT background (1:1 square). "
            "Match the EXACT obsidian translucent glass, crimson crystal glow, thick dark outlines, and crisp bright white outer die-cut sticker border of the attached BLEEDS reference icon. "
            "Subject: three rising translucent obsidian PlayStation 2 startup crystal towers ascending diagonally like a speed bar chart, lit from within by bright crimson energy streaks and a tiny cyan specular edge. "
            "Centered, chunky silhouette, ZERO text or numbers, genuine alpha transparency outside the white sticker border."
        ),
    },
    {
        "id": "node-lock",
        "out": str(ROOT / "site/img/nodes/node-lock.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "yes",
        "prompt": (
            "Generate a single isolated glossy 2.5D sticker-style icon on a genuinely TRANSPARENT background (1:1 square). "
            "Match the EXACT obsidian translucent plastic, crimson crystal glow, brushed steel pins, thick dark outlines, and crisp bright white outer die-cut sticker border of the attached BLEEDS reference icon. "
            "Subject: a chunky PlayStation 2 style translucent obsidian-glass hardware padlock with a heavy brushed-steel shackle and a radiant glowing crimson crystal keyhole core. "
            "Centered, unmistakable padlock silhouette, ZERO text or letters, genuine alpha transparency outside the white sticker border."
        ),
    },
    {
        "id": "node-dag",
        "out": str(ROOT / "site/img/nodes/node-dag.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "yes",
        "prompt": (
            "Generate a single isolated glossy 2.5D sticker-style icon on a genuinely TRANSPARENT background (1:1 square). "
            "Match the EXACT obsidian translucent plastic, glowing crimson crystal cubes, thick dark outlines, and crisp bright white outer die-cut sticker border of the attached BLEEDS reference icon. "
            "Subject: a branching task-graph mini-sculpture made of four glossy ruby-crimson crystal cubes connected by sleek obsidian glass rails and one tiny cyan ready-node prism at the top. "
            "Centered, bold chunky silhouette, ZERO text or letters, genuine alpha transparency outside the white sticker border."
        ),
    },
    {
        "id": "node-zero-daemon",
        "out": str(ROOT / "site/img/nodes/node-zero-daemon.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "yes",
        "prompt": (
            "Generate a single isolated glossy 2.5D sticker-style icon on a genuinely TRANSPARENT background (1:1 square). "
            "Match the EXACT obsidian translucent plastic, crimson crystal glow, brushed metal prongs, thick dark outlines, and crisp bright white outer die-cut sticker border of the attached BLEEDS reference icon. "
            "Subject: a chunky glossy obsidian-black retro console power plug cleanly unplugged in midair with bright metallic prongs and a crisp glowing crimson X spark hovering beside it, symbolizing zero background server daemon. "
            "Centered, clean bold silhouette, ZERO text or letters, genuine alpha transparency outside the white sticker border."
        ),
    },
    {
        "id": "node-agents",
        "out": str(ROOT / "site/img/nodes/node-agents.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "yes",
        "prompt": (
            "Generate a single isolated glossy 2.5D sticker-style icon on a genuinely TRANSPARENT background (1:1 square). "
            "Match the EXACT obsidian translucent plastic, crimson crystal glow, thick dark outlines, and crisp bright white outer die-cut sticker border of the attached BLEEDS reference icon. "
            "Subject: a chunky stylized translucent obsidian PlayStation 2 style DualShock game controller with glossy ruby-crimson D-pad/action crystal jewels and a tiny cyan analog status LED. "
            "Centered, playful chunky silhouette, ZERO text or logos, genuine alpha transparency outside the white sticker border."
        ),
    },
    # 4 escalating 16:9 PS2 "Psychoscript" Scroll-Narrative Art Plates
    {
        "id": "act1-brochure",
        "out": str(ROOT / "site/img/acts/act1-brochure.png"),
        "ref": str(ANCHOR_ICON),
        "transparent": "no",
        "prompt": (
            "Generate a moody 16:9 widescreen editorial illustration (1536x864 or 16:9 aspect). "
            "Style: calm, museum-grade 2001 Sony PlayStation 2 industrial hardware brochure photography meets high-craft obsidian 3D render. "
            "Subject: a sleek matte-and-translucent obsidian-black PS2 memory cartridge (inspired by the attached reference icon's translucent housing and internal ruby crystal cubes, WITHOUT any white sticker border) resting calmly on dark brushed slate anodized aluminum with soft directional studio rim lighting and a faint crimson reflection. "
            "Deep #05070E obsidian shadows, generous clean negative space, understated precision, ZERO text, ZERO letters, ZERO UI HUD overlays."
        ),
    },
    {
        "id": "act2-towers",
        "out": str(ROOT / "site/img/acts/act2-towers.png"),
        "ref": str(ANCHOR_SPLASH),
        "transparent": "no",
        "prompt": (
            "Generate an atmospheric 16:9 widescreen editorial illustration (1536x864 or 16:9 aspect). "
            "Style: iconic 2001 PlayStation 2 BIOS startup screen reimagined as tactile high-resolution obsidian glass cinema, matching the tower aesthetic of the attached splash reference WITHOUT any text or foreground sticker icon. "
            "Subject: towering translucent smoky-obsidian glass rectangular monoliths rising asymmetrically from rolling midnight-indigo mist, with soft ruby-crimson crystal data cubes suspended inside the glass shafts and tiny drifting cyan optical light motes. "
            "Deep #05070E to #0B1224 background, dramatic vertical depth, sculptural and dreamlike, ZERO text, ZERO letters, ZERO logos."
        ),
    },
    {
        "id": "act3-rsod",
        "out": str(ROOT / "site/img/acts/act3-rsod.png"),
        "ref": str(ANCHOR_SPLASH),
        "transparent": "no",
        "prompt": (
            "Generate a dramatic 16:9 widescreen editorial illustration (1536x864 or 16:9 aspect). "
            "Style: iconic PlayStation 2 Red Screen of Death fever dream — deep velvet crimson-and-obsidian abyss with volumetric fog and specular glass reflections. "
            "Subject: a colossal heavy bloated matte-gray server monolith fracturing and shattering into drifting shards on the left, while a razor-sharp small glowing ruby-crimson obsidian crystal cartridge slices cleanly through the crimson void on the right, trailing crisp crystalline light. "
            "Unforgettable high-contrast visual metaphor of a 144 MB bloated server shattering beside a 5.5 MB native crystal, ZERO text, ZERO numbers, ZERO letters."
        ),
    },
    {
        "id": "act4-cosmos",
        "out": str(ROOT / "site/img/acts/act4-cosmos.png"),
        "ref": str(ANCHOR_SPLASH),
        "transparent": "no",
        "prompt": (
            "Generate a surreal, impossibly weird, unforgettable 16:9 widescreen editorial illustration (1536x864 or 16:9 aspect). "
            "Style: PlayStation 2 BIOS zero-gravity fever dream meets M.C. Escher impossible obsidian architecture — hyper-polished sculptural 3D rendering in deep obsidian #05070E, crimson #E11D48, liquid chrome, and faint icy cyan #38BDF8. "
            "Subject: dozens of translucent smoked-glass memory monoliths, levitating liquid-mercury chrome orbs, and sixteen glowing ruby crystal task-cube rings orbiting in impossible non-Euclidean gravity around a luminous floating crimson prism core suspended in deep velvet space. "
            "Trippy, dreamlike, sharply rendered, ZERO text, ZERO letters, ZERO messy neon cyberpunk grid."
        ),
    },
]


def inspect_png(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    if len(data) < 26 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG: {path}")
    w, h = struct.unpack(">II", data[16:24])
    ct = data[25]
    return {"path": str(path), "width": w, "height": h, "size_bytes": len(data), "has_alpha": ct in (4, 6) or (b"tRNS" in data[:4096])}


def find_fallback(started_at: float) -> Path | None:
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    gen_dir = codex_home / "generated_images"
    if not gen_dir.is_dir():
        return None
    cands = [p for p in gen_dir.rglob("*.png") if p.is_file() and p.stat().st_mtime >= started_at - 2]
    if not cands:
        return None
    cands.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return cands[0]


def generate_one(spec: dict[str, str]) -> dict[str, object]:
    out_path = Path(spec["out"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.is_file() and out_path.stat().st_size > 10000:
        return {"id": spec["id"], "status": "cached", **inspect_png(out_path)}

    ref_path = Path(spec["ref"])
    prompt = f"""Use ONLY your built-in `image_gen` tool (never switch to CLI fallback or ask for OPENAI_API_KEY).
Honor the attached image ({ref_path.name}) as the visual material & style reference.

Brief:
{spec["prompt"]}

Execution rules:
1. Call `image_gen` to produce the exact image described above.{" Request a genuinely transparent PNG background." if spec["transparent"] == "yes" else ""}
2. Inspect it with `view_image`. Ensure there is ZERO text/letters anywhere and that the composition matches the brief. If text leaked in or transparent background failed, do ONE quick regeneration.
3. Copy the final PNG to the exact path:
   {out_path}
4. Confirm the file exists and reply concisely.
"""

    with tempfile.NamedTemporaryFile(prefix=f"codex-{spec['id']}-", suffix=".txt", delete=False) as tf:
        last_msg = Path(tf.name)

    cmd = [
        "codex",
        "exec",
        "--ephemeral",
        "--skip-git-repo-check",
        "-s",
        "workspace-write",
        "-c",
        'model_reasoning_effort="low"',
        "-C",
        str(out_path.parent),
        "-i",
        str(ref_path),
        "-o",
        str(last_msg),
        "-",
    ]
    t0 = time.time()
    try:
        proc = subprocess.run(cmd, input=prompt, text=True, capture_output=True, timeout=240, check=False)
        msg = last_msg.read_text(encoding="utf-8", errors="replace").strip() if last_msg.exists() else ""
    finally:
        last_msg.unlink(missing_ok=True)

    if not out_path.is_file() or out_path.stat().st_size < 1000:
        fb = find_fallback(t0)
        if fb:
            shutil.copy2(fb, out_path)

    if not out_path.is_file() or out_path.stat().st_size < 1000:
        return {
            "id": spec["id"],
            "status": "error",
            "rc": proc.returncode,
            "msg": msg[-300:],
            "err": "\n".join(proc.stderr.splitlines()[-10:]),
        }

    return {"id": spec["id"], "status": "ok", "elapsed_s": round(time.time() - t0, 1), **inspect_png(out_path)}


def main() -> int:
    selected = sys.argv[1:]
    todo = [a for a in ASSETS if not selected or a["id"] in selected]
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futs = {pool.submit(generate_one, s): s["id"] for s in todo}
        for f in concurrent.futures.as_completed(futs):
            res = f.result()
            results.append(res)
            print(json.dumps(res), flush=True)
    ok = all(r.get("status") in ("ok", "cached") for r in results)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
