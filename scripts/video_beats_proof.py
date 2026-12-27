"""Chapters 4-7 (20.5-45s) for the 45s Bleeds Cels kinetic typography film."""

from __future__ import annotations

from video_beats_intro import (
    BG, CARD, CARD2, CRIMSON, CRIMSON_DARK, CYAN, EMERALD,
    F_ALT, F_BODY, F_COND, F_WIDE, INK, MUTED, SLATE,
    fade, slide_x, slide_y,
)


def add_proof_beats(nodes: list[dict]) -> None:
    # =========================================================================
    # BEAT 4 (20500 - 27500 ms): LIVE BENCHMARK BAR RACE (6.5 ms · 122x)
    # =========================================================================
    nodes.extend([
        {
            "id": "b4-kicker",
            "kind": "text",
            "text": "80-ISSUE REPO BENCHMARK  ·  MEDIAN OF 7 RUNS",
            "font": F_ALT,
            "font_size": 22,
            "line_height": 28,
            "align": "left",
            "fill": CYAN,
            "in_ms": 20420,
            "out_ms": 27550,
            "w": 900,
            "h": 32,
            "x": 546,
            "y": 82,
            "opacity": fade(20420, 27550, 200, 240),
        },
        {
            "id": "b4-head",
            "kind": "text",
            "text": "SPEED THAT FEELS LIKE HARDWARE.",
            "font": F_COND,
            "font_size": 76,
            "line_height": 78,
            "align": "left",
            "fill": INK,
            "in_ms": 20480,
            "out_ms": 27550,
            "w": 1080,
            "h": 84,
            "x": 636,
            "y": slide_y(20480, 176, 142, 380, "spring_pop"),
            "opacity": fade(20480, 27550, 200, 240),
        },
    ])

    bars = [
        # (id, y, tin, op, old_ms, old_w, new_ms, new_w, mult)
        ("r1", 268, 21100, "status --json", "381 ms", 410, "6.4 ms", 18, "60x FASTER"),
        ("r2", 398, 22100, "ready --limit 25", "224 ms", 250, "6.8 ms", 19, "33x FASTER"),
        ("r3", 528, 23100, "ready + work lanes", "823 ms", 740, "6.7 ms", 18, "122x FASTER"),
    ]
    for rid, y, tin, op, old_s, old_w, new_s, new_w, mult in bars:
        bar_x0 = 330
        nodes.extend([
            {
                "id": f"b4-{rid}-op",
                "kind": "text",
                "text": op,
                "font": F_BODY,
                "font_size": 24,
                "line_height": 30,
                "align": "left",
                "fill": INK,
                "in_ms": tin,
                "out_ms": 27450,
                "w": 240,
                "h": 34,
                "x": 216,
                "y": y,
                "opacity": fade(tin, 27450, 180, 240),
            },
            # Old bd bar (gray)
            {
                "id": f"b4-{rid}-old",
                "kind": "rect",
                "fill": "#334155",
                "radius": 6,
                "in_ms": tin + 100,
                "out_ms": 27450,
                "w": old_w,
                "h": 26,
                "x": [{"t": tin + 100, "v": bar_x0, "ease": "glide"}, {"t": tin + 680, "v": bar_x0 + old_w / 2.0}],
                "y": y - 16,
                "scale_x": [{"t": tin + 100, "v": 0.05, "ease": "glide"}, {"t": tin + 680, "v": 1.0}],
                "opacity": fade(tin + 100, 27450, 120, 240),
            },
            {
                "id": f"b4-{rid}-oldlbl",
                "kind": "text",
                "text": f"bd (Dolt): {old_s}",
                "font": F_BODY,
                "font_size": 18,
                "line_height": 22,
                "align": "left",
                "fill": MUTED,
                "in_ms": tin + 480,
                "out_ms": 27450,
                "w": 200,
                "h": 24,
                "x": min(1150, bar_x0 + old_w + 114),
                "y": y - 15,
                "opacity": fade(tin + 480, 27450, 180, 240),
            },
            # New bleeds crimson bar
            {
                "id": f"b4-{rid}-new",
                "kind": "rect",
                "fill": CRIMSON,
                "radius": 6,
                "in_ms": tin + 220,
                "out_ms": 27450,
                "w": new_w,
                "h": 28,
                "x": bar_x0 + new_w / 2.0,
                "y": y + 20,
                "opacity": fade(tin + 220, 27450, 120, 240),
            },
            {
                "id": f"b4-{rid}-newlbl",
                "kind": "text",
                "text": f"bleeds: {new_s}   ·   {mult}",
                "font": F_ALT,
                "font_size": 24,
                "line_height": 28,
                "align": "left",
                "fill": CYAN if rid != "r3" else "#FB7185",
                "in_ms": tin + 340,
                "out_ms": 27450,
                "w": 420,
                "h": 30,
                "x": bar_x0 + new_w + 224,
                "y": y + 21,
                "opacity": fade(tin + 340, 27450, 180, 240),
            },
        ])

    nodes.append({
        "id": "b4-foot",
        "kind": "text",
        "text": "ZERO COLD-START DAEMON. ZERO SERVER SOCKETS. JUST READ THE FILE.",
        "font": F_ALT,
        "font_size": 22,
        "line_height": 28,
        "align": "center",
        "fill": MUTED,
        "in_ms": 24800,
        "out_ms": 27450,
        "w": 1100,
        "h": 34,
        "x": 640,
        "y": 646,
        "opacity": fade(24800, 27450, 220, 240),
    })

    # =========================================================================
    # BEAT 5 (27500 - 34500 ms): 16 AGENTS RACE · 1 WINS · 0 CORRUPTION
    # =========================================================================
    nodes.extend([
        {
            "id": "b5-kicker",
            "kind": "text",
            "text": "LINEAR FILE LOCKS  +  BEGIN IMMEDIATE CAS",
            "font": F_ALT,
            "font_size": 21,
            "line_height": 26,
            "align": "center",
            "fill": CYAN,
            "in_ms": 27550,
            "out_ms": 34450,
            "w": 900,
            "h": 30,
            "x": 640,
            "y": 78,
            "opacity": fade(27550, 34450, 180, 240),
        },
        {
            "id": "b5-head",
            "kind": "text",
            "text": "16 PARALLEL AGENTS. 1 BEAD.",
            "font": F_COND,
            "font_size": 84,
            "line_height": 86,
            "align": "center",
            "fill": INK,
            "in_ms": 27650,
            "out_ms": 34450,
            "w": 1120,
            "h": 92,
            "x": 640,
            "y": slide_y(27650, 174, 144, 380, "spring_pop"),
            "opacity": fade(27650, 34450, 180, 240),
        },
    ])

    # 4x4 grid of 16 agent tiles; agent #7 (index 6) wins at t=32100!
    winner_idx = 6
    for idx in range(16):
        row = idx // 4
        col = idx % 4
        cx = 265 + col * 250
        cy = 256 + row * 82
        tin = 28000 + idx * 140
        is_win = idx == winner_idx
        nodes.append({
            "id": f"b5-ag-{idx}",
            "kind": "rect",
            "fill": "#0E2F26" if is_win else CARD,
            "stroke": EMERALD if is_win else "#E11D4866",
            "stroke_w": 3 if is_win else 2,
            "radius": 12,
            "in_ms": tin,
            "out_ms": 34450,
            "w": 220,
            "h": 62,
            "x": cx,
            "y": slide_y(tin, cy + 28, cy, 300, "spring_pop"),
            "scale": (
                [{"t": tin, "v": 0.75, "ease": "spring_pop"}, {"t": tin + 280, "v": 1.0}, {"t": 32050, "v": 1.0, "ease": "spring_pop"}, {"t": 32400, "v": 1.12}]
                if is_win
                else [{"t": tin, "v": 0.75, "ease": "spring_pop"}, {"t": tin + 280, "v": 1.0}]
            ),
            "opacity": (
                fade(tin, 34450, 140, 240)
                if is_win
                else [
                    {"t": tin, "v": 0.0, "ease": "crisp"},
                    {"t": tin + 150, "v": 1.0},
                    {"t": 32050, "v": 1.0, "ease": "crisp"},
                    {"t": 32350, "v": 0.35},
                    {"t": 34200, "v": 0.35, "ease": "exit"},
                    {"t": 34450, "v": 0.0},
                ]
            ),
        })
        nodes.append({
            "id": f"b5-ag-txt-{idx}",
            "kind": "text",
            "text": f"AGENT {idx + 1:02d}  ·  CLAIMED" if is_win else f"AGENT {idx + 1:02d}  ·  --claim",
            "font": F_ALT,
            "font_size": 19,
            "line_height": 24,
            "align": "center",
            "fill": EMERALD if is_win else MUTED,
            "in_ms": tin + 40,
            "out_ms": 34450,
            "w": 208,
            "h": 26,
            "x": cx,
            "y": slide_y(tin + 40, cy + 30, cy + 2, 300, "spring_pop"),
            "opacity": (
                fade(tin + 40, 34450, 140, 240)
                if is_win
                else [
                    {"t": tin + 40, "v": 0.0, "ease": "crisp"},
                    {"t": tin + 180, "v": 1.0},
                    {"t": 32050, "v": 1.0, "ease": "crisp"},
                    {"t": 32350, "v": 0.42},
                    {"t": 34200, "v": 0.42, "ease": "exit"},
                    {"t": 34450, "v": 0.0},
                ]
            ),
        })

    # Resolution banner at exact chime 32100ms
    nodes.extend([
        {
            "id": "b5-res-bg",
            "kind": "rect",
            "fill": "#091E1A",
            "stroke": EMERALD,
            "stroke_w": 2,
            "radius": 14,
            "in_ms": 32100,
            "out_ms": 34450,
            "w": 960,
            "h": 76,
            "x": 640,
            "y": slide_y(32100, 650, 616, 320, "spring_pop"),
            "opacity": fade(32100, 34450, 160, 240),
        },
        {
            "id": "b5-res-txt",
            "kind": "text",
            "text": "1 WINNER.  15 CLEAN REJECTS.  0 LOCK ERRORS.  0 CORRUPTION.",
            "font": F_COND,
            "font_size": 42,
            "line_height": 46,
            "align": "center",
            "fill": INK,
            "in_ms": 32150,
            "out_ms": 34450,
            "w": 940,
            "h": 48,
            "x": 640,
            "y": slide_y(32150, 654, 620, 320, "spring_pop"),
            "opacity": fade(32150, 34450, 160, 240),
        },
    ])

    # =========================================================================
    # BEAT 6 (34500 - 40000 ms): DROP-IN `bd` COMPATIBILITY
    # =========================================================================
    nodes.extend([
        {
            "id": "b6-kicker",
            "kind": "text",
            "text": "ZERO REWRITES FOR YOUR WORKFLOW",
            "font": F_ALT,
            "font_size": 22,
            "line_height": 28,
            "align": "left",
            "fill": CYAN,
            "in_ms": 34550,
            "out_ms": 39950,
            "w": 760,
            "h": 30,
            "x": 476,
            "y": 90,
            "opacity": fade(34550, 39950, 200, 240),
        },
        {
            "id": "b6-head",
            "kind": "text",
            "text": "KEEP EVERY bd COMMAND.\nDROP THE SERVER.",
            "font": F_COND,
            "font_size": 60,
            "line_height": 64,
            "align": "left",
            "fill": INK,
            "in_ms": 34650,
            "out_ms": 39950,
            "w": 560,
            "h": 144,
            "x": 376,
            "y": slide_y(34650, 244, 204, 400, "spring_pop"),
            "opacity": fade(34650, 39950, 200, 240),
        },
        # Left terminal block
        {
            "id": "b6-term",
            "kind": "rect",
            "fill": "#090D18",
            "stroke": "#38BDF855",
            "stroke_w": 2,
            "radius": 18,
            "in_ms": 35100,
            "out_ms": 39950,
            "w": 556,
            "h": 292,
            "x": 374,
            "y": slide_y(35100, 520, 466, 420, "spring_pop"),
            "opacity": fade(35100, 39950, 200, 240),
        },
        {
            "id": "b6-term-txt",
            "kind": "text",
            "text": "$ bd prime\n$ bd ready --lanes --json\n$ bd create \"Ship auth\" -p1\n$ bd update bd-42 --claim\n$ bd export --allow-stale",
            "font": F_ALT,
            "font_size": 25,
            "line_height": 46,
            "align": "left",
            "fill": "#E2E8F0",
            "in_ms": 35250,
            "out_ms": 39950,
            "w": 500,
            "h": 240,
            "x": 384,
            "y": slide_y(35250, 526, 472, 420, "spring_pop"),
            "opacity": fade(35250, 39950, 200, 240),
        },
    ])

    compat = [
        ("b6-p1", 198, 35500, "CLAUDE CODE HOOKS", "SessionStart & PreCompact bd prime"),
        ("b6-p2", 322, 36000, "CODEX & AGENTS.MD", "Structured JSON + ready lanes"),
        ("b6-p3", 446, 36500, "GIT WORKTREES", "Shared repo DB, zero drift"),
        ("b6-p4", 570, 37000, "AUTO-MIGRATES .beads/", "Reads existing JSONL backups cleanly"),
    ]
    for pid, py, tin, title, desc in compat:
        nodes.extend([
            {
                "id": f"{pid}-card",
                "kind": "rect",
                "fill": CARD,
                "stroke": "#E11D4855",
                "stroke_w": 2,
                "radius": 14,
                "in_ms": tin,
                "out_ms": 39950,
                "w": 490,
                "h": 100,
                "x": slide_x(tin, 1020, 945, 380, "spring_pop"),
                "y": py,
                "opacity": fade(tin, 39950, 180, 240),
            },
            {
                "id": f"{pid}-t",
                "kind": "text",
                "text": title,
                "font": F_COND,
                "font_size": 34,
                "line_height": 36,
                "align": "left",
                "fill": INK,
                "in_ms": tin + 40,
                "out_ms": 39950,
                "w": 440,
                "h": 38,
                "x": slide_x(tin + 40, 1028, 953, 380, "spring_pop"),
                "y": py - 14,
                "opacity": fade(tin + 40, 39950, 180, 240),
            },
            {
                "id": f"{pid}-d",
                "kind": "text",
                "text": desc,
                "font": F_BODY,
                "font_size": 20,
                "line_height": 26,
                "align": "left",
                "fill": MUTED,
                "in_ms": tin + 80,
                "out_ms": 39950,
                "w": 440,
                "h": 28,
                "x": slide_x(tin + 80, 1028, 953, 380, "spring_pop"),
                "y": py + 24,
                "opacity": fade(tin + 80, 39950, 180, 240),
            },
        ])

    # =========================================================================
    # BEAT 7 (40000 - 45000 ms): ONE-LINE INSTALL FINALE
    # =========================================================================
    nodes.extend([
        {
            "id": "b7-bg-plate",
            "kind": "image",
            "asset": "../site/img/acts/act4-cosmos.webp",
            "in_ms": 39950,
            "out_ms": 45000,
            "w": 1280,
            "h": 720,
            "x": 640,
            "y": 360,
            "opacity": [{"t": 39950, "v": 0.0, "ease": "crisp"}, {"t": 40500, "v": 0.25}],
        },
        {
            "id": "b7-logo",
            "kind": "image",
            "asset": "../site/img/brand/bleeds-logo-clean.png",
            "in_ms": 40050,
            "out_ms": 45000,
            "w": 640,
            "h": 214,
            "x": 640,
            "y": slide_y(40050, 260, 212, 460, "spring_pop"),
            "scale": [{"t": 40050, "v": 0.72, "ease": "spring_pop"}, {"t": 40520, "v": 1.0}],
            "opacity": [{"t": 40050, "v": 0.0, "ease": "crisp"}, {"t": 40350, "v": 1.0}],
        },
        {
            "id": "b7-cmd-box",
            "kind": "rect",
            "fill": "#0B1020",
            "stroke": CRIMSON,
            "stroke_w": 3,
            "radius": 16,
            "in_ms": 40700,
            "out_ms": 45000,
            "w": 920,
            "h": 84,
            "x": 640,
            "y": slide_y(40700, 470, 412, 420, "spring_pop"),
            "opacity": [{"t": 40700, "v": 0.0, "ease": "crisp"}, {"t": 40960, "v": 1.0}],
        },
        {
            "id": "b7-cmd-txt",
            "kind": "text",
            "text": "curl -fsSL https://bleeds.wynter.ai/install.sh | sh",
            "font": F_ALT,
            "font_size": 30,
            "line_height": 34,
            "align": "center",
            "fill": INK,
            "in_ms": 40780,
            "out_ms": 45000,
            "w": 890,
            "h": 38,
            "x": 640,
            "y": slide_y(40780, 474, 416, 420, "spring_pop"),
            "opacity": [{"t": 40780, "v": 0.0, "ease": "crisp"}, {"t": 41040, "v": 1.0}],
        },
        {
            "id": "b7-url",
            "kind": "text",
            "text": "bleeds.wynter.ai",
            "font": F_WIDE,
            "font_size": 44,
            "line_height": 50,
            "align": "center",
            "fill": CYAN,
            "in_ms": 41600,
            "out_ms": 45000,
            "w": 760,
            "h": 56,
            "x": 640,
            "y": slide_y(41600, 578, 536, 380, "spring_pop"),
            "opacity": [{"t": 41600, "v": 0.0, "ease": "crisp"}, {"t": 41860, "v": 1.0}],
        },
        {
            "id": "b7-foot",
            "kind": "text",
            "text": "Pure Blood  ·  Local SQLite  ·  Drop-in bd  ·  Zero daemon",
            "font": F_BODY,
            "font_size": 22,
            "line_height": 28,
            "align": "center",
            "fill": MUTED,
            "in_ms": 42100,
            "out_ms": 45000,
            "w": 860,
            "h": 32,
            "x": 640,
            "y": 612,
            "opacity": [{"t": 42100, "v": 0.0, "ease": "crisp"}, {"t": 42400, "v": 1.0}],
        },
    ])
