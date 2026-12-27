#!/usr/bin/env python3
"""Optimize generated brand, node, and narrative PNGs into crisp WebP/PNG web assets (cleaning stray alpha speckles)."""

from __future__ import annotations

import subprocess
from collections import deque
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


def clean_transparent_sticker(src: Path, dst_png: Path, dst_webp: Path, max_dim: int) -> None:
    """Remove isolated stray translucent speckles outside the main sticker silhouette and save clean PNG + WebP."""
    img = Image.open(src).convert("RGBA")
    w, h = img.size
    px = img.load()

    # Keep only alpha pixels >= 28; clear faint ghost fringe
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 28:
                px[x, y] = (0, 0, 0, 0)

    # Connected component filter: keep components >= 0.4% of total non-transparent pixels
    visited = bytearray(w * h)
    comps: list[list[tuple[int, int]]] = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] > 0 and not visited[y * w + x]:
                q = deque([(x, y)])
                visited[y * w + x] = 1
                comp: list[tuple[int, int]] = []
                while q:
                    cx, cy = q.popleft()
                    comp.append((cx, cy))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < w and 0 <= ny < h and not visited[ny * w + nx] and px[nx, ny][3] > 0:
                            visited[ny * w + nx] = 1
                            q.append((nx, ny))
                comps.append(comp)

    if comps:
        biggest = max(len(c) for c in comps)
        min_keep = max(400, int(biggest * 0.015))
        for comp in comps:
            if len(comp) < min_keep:
                for cx, cy in comp:
                    px[cx, cy] = (0, 0, 0, 0)

    # Tight crop with 6px safety margin
    bbox = img.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        pad = 8
        img = img.crop((max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad)))

    # Scale preserving aspect ratio
    img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    dst_png.parent.mkdir(parents=True, exist_ok=True)
    dst_webp.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst_png, "PNG", optimize=True)
    img.save(dst_webp, "WEBP", quality=90, method=6)
    print(f"sticker: {dst_webp.name} {img.size} ({dst_webp.stat().st_size // 1024} KB)")


def optimize_plate(src: Path, dst_webp: Path, max_w: int = 1600) -> None:
    img = Image.open(src).convert("RGB")
    if img.width > max_w:
        new_h = int(img.height * (max_w / img.width))
        img = img.resize((max_w, new_h), Image.Resampling.LANCZOS)
    dst_webp.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst_webp, "WEBP", quality=86, method=6)
    print(f"plate: {dst_webp.name} {img.size} ({dst_webp.stat().st_size // 1024} KB)")


def main() -> None:
    brand_dir = ROOT / "brand"
    if (brand_dir / "bleeds-icon-transparent.png").is_file():
        clean_transparent_sticker(
            brand_dir / "bleeds-icon-transparent.png",
            ROOT / "site/img/brand/bleeds-icon-clean.png",
            ROOT / "site/img/brand/bleeds-icon.webp",
            640,
        )
    if (brand_dir / "bleeds-logo-transparent.png").is_file():
        clean_transparent_sticker(
            brand_dir / "bleeds-logo-transparent.png",
            ROOT / "site/img/brand/bleeds-logo-clean.png",
            ROOT / "site/img/brand/bleeds-logo.webp",
            720,
        )
    if (brand_dir / "bleeds-splash.png").is_file():
        optimize_plate(brand_dir / "bleeds-splash.png", ROOT / "site/img/brand/bleeds-splash.webp", 1600)

    for p in sorted((ROOT / "site/img/nodes").glob("node-*.png")):
        clean_transparent_sticker(
            p,
            ROOT / "site/img/nodes" / f"{p.stem}-clean.png",
            ROOT / "site/img/nodes" / f"{p.stem}.webp",
            420,
        )
    for p in sorted((ROOT / "site/img/acts").glob("act*.png")):
        optimize_plate(p, ROOT / "site/img/acts" / f"{p.stem}.webp", 1536)


if __name__ == "__main__":
    main()
