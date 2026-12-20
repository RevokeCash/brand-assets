#!/usr/bin/env python3
"""
Generate all Revoke.cash logomarks and wordmarks in SVG (outlined vector paths)
and high-resolution PNG across all brand colorways:
  - brand       (self-contained #fdb952 background with #0f0f0f foreground; light or dark backgrounds)
  - brand-dark  (#fdb952 foreground on transparent; dark backgrounds only)
  - mono-light  (#0f0f0f foreground on transparent; light or #fdb952 backgrounds)
  - mono-dark   (#ffffff foreground on transparent; dark backgrounds)

Requires:
  - Python 3 (standard library only)
  - Inkscape CLI (`inkscape`) for crisp PNG rasterization (or pass `--skip-png`)
"""

import argparse
import subprocess
from pathlib import Path

COLORS = {
    "yellow": "#fdb952",
    "black": "#0f0f0f",
    "white": "#ffffff",
}

# Canonical Revoke "r" glyph inside a 1024x1024 square frame.
ICON_R_PATH = "M504.966 403.12V800H368V272H689V403.12H504.966Z"
ICON_CUTOUT_PATH = "M1024 0H0V1024H1024V0ZM504.966 800V403.12H689V272H368V800H504.966Z"

# Canonical outlined lowercase "revoke" wordmark paths inside a 1000x230 viewBox.
WORDMARK_PATHS = [
    "M42.0515 104.769V226.194H0V64.627H98.5706V104.769H42.0515Z",
    "M200.505 60.9694C242.203 60.9694 278.145 89.082 283.242 133.249C284.255 141.738 283.712 148.098 283.065 153.239H160.01C161.464 178.179 178.59 194.071 201.929 194.13C220.069 194.13 235.623 184.245 239.501 166.664H282.727C276.133 206.394 241.043 229.851 201.738 229.851C152.798 229.851 117.268 193.396 117.268 145.498C117.268 97.601 153.004 60.9987 200.475 60.9841L200.505 60.9694ZM201.224 95.486C182.394 95.53 167.897 107.104 163.006 125.156H239.046C235.139 105.297 218.159 95.486 201.21 95.486H201.224Z",
    "M354.36 226.194L300.015 64.627H343.565L379.491 175.932L415.418 64.627H458.968L404.622 226.194H354.375H354.36Z",
    "M643.742 145.425C643.727 194.057 606.641 229.837 559.58 229.851C512.535 229.851 475.389 193.822 475.389 145.396C475.389 96.9697 513.123 60.955 559.566 60.955C606.053 60.955 643.727 96.7494 643.742 145.425ZM517.881 145.425C517.881 172.025 536.256 189.827 559.566 189.827C583.096 189.827 601.235 172.084 601.235 145.44C601.235 118.987 583.037 101.009 559.551 101.068C536.109 101.024 517.852 118.943 517.867 145.44L517.881 145.425Z",
    "M768.926 64.6268H821.641L756.647 142.355L827.193 226.194H773.993L717.386 158.644V226.194H675.334V0H717.386V128.651L768.926 64.6268Z",
    "M916.701 60.9694C958.4 60.9694 994.341 89.082 999.438 133.249C1000.45 141.738 999.908 148.098 999.262 153.239H876.206C877.66 178.179 894.787 194.071 918.126 194.13C936.265 194.13 951.82 184.245 955.697 166.664H998.924C992.329 206.394 957.24 229.851 917.935 229.851C868.995 229.851 833.465 193.396 833.465 145.498C833.465 97.601 869.2 60.9987 916.672 60.9841L916.701 60.9694ZM917.406 95.486C898.576 95.53 884.079 107.104 879.188 125.156H955.227C951.32 105.297 934.341 95.486 917.391 95.486H917.406Z",
]


def build_mark_filled(background: str, foreground: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" '
        'width="1024" height="1024" fill="none" role="img" aria-label="Revoke.cash">\n'
        f'  <rect width="1024" height="1024" fill="{background}"/>\n'
        f'  <path d="{ICON_R_PATH}" fill="{foreground}"/>\n'
        '</svg>\n'
    )


def build_mark_cutout(fill: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" '
        'width="1024" height="1024" fill="none" role="img" aria-label="Revoke.cash">\n'
        f'  <path fill-rule="evenodd" clip-rule="evenodd" d="{ICON_CUTOUT_PATH}" fill="{fill}"/>\n'
        '</svg>\n'
    )


def build_wordmark_plain(fill: str) -> str:
    paths = "\n".join(f'    <path d="{path_data}"/>' for path_data in WORDMARK_PATHS)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 230" '
        'width="1000" height="230" fill="none" role="img" aria-label="Revoke.cash">\n'
        f'  <g fill="{fill}">\n'
        f'{paths}\n'
        '  </g>\n'
        '</svg>\n'
    )


def build_wordmark_boxed(background: str, foreground: str) -> str:
    # Matches the optical padding of the revoke.cash header logo (px-4 pt-2 pb-3 around a 130x30 wordmark).
    pad_x = 120
    pad_top = 60
    pad_bottom = 90
    width = 1000 + 2 * pad_x
    height = 230 + pad_top + pad_bottom
    paths = "\n".join(f'    <path d="{path_data}"/>' for path_data in WORDMARK_PATHS)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" fill="none" role="img" aria-label="Revoke.cash">\n'
        f'  <rect width="{width}" height="{height}" fill="{background}"/>\n'
        f'  <g fill="{foreground}" transform="translate({pad_x} {pad_top})">\n'
        f'{paths}\n'
        '  </g>\n'
        '</svg>\n'
    )


def export_pngs_batch(items: list[tuple[Path, Path, int]]) -> None:
    if not items:
        return
    commands = []
    for svg_path, png_path, width in items:
        png_path.parent.mkdir(parents=True, exist_ok=True)
        commands.append(
            f'file-open:{svg_path}; export-type:png; export-filename:{png_path}; '
            f'export-width:{width}; export-background-opacity:0; export-do; file-close'
        )
    commands.append("quit")
    subprocess.run(
        ["inkscape", "--shell"],
        input="\n".join(commands) + "\n",
        text=True,
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Revoke.cash brand assets")
    parser.add_argument("--skip-png", action="store_true", help="Skip PNG rasterization")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent

    assets = [
        # (relative_folder, filename_stem, png_width, svg_content)
        ("logomarks/filled", "revoke-mark-filled-brand", 1024, build_mark_filled(COLORS["yellow"], COLORS["black"])),
        ("logomarks/cutout", "revoke-mark-cutout-brand-dark", 1024, build_mark_cutout(COLORS["yellow"])),
        ("logomarks/cutout", "revoke-mark-cutout-mono-light", 1024, build_mark_cutout(COLORS["black"])),
        ("wordmarks/plain", "revoke-wordmark-plain-brand-dark", 2000, build_wordmark_plain(COLORS["yellow"])),
        ("wordmarks/plain", "revoke-wordmark-plain-mono-light", 2000, build_wordmark_plain(COLORS["black"])),
        ("wordmarks/plain", "revoke-wordmark-plain-mono-dark", 2000, build_wordmark_plain(COLORS["white"])),
        ("wordmarks/boxed", "revoke-wordmark-boxed-brand", 2000, build_wordmark_boxed(COLORS["yellow"], COLORS["black"])),
    ]

    png_queue: list[tuple[Path, Path, int]] = []
    for folder, stem, png_width, svg_content in assets:
        svg_dir = repo_root / folder / "svg"
        png_dir = repo_root / folder / "png"
        svg_dir.mkdir(parents=True, exist_ok=True)
        svg_path = svg_dir / f"{stem}.svg"
        svg_path.write_text(svg_content, encoding="utf-8")
        if not args.skip_png:
            png_queue.append((svg_path, png_dir / f"{stem}.png", png_width))

    if png_queue:
        export_pngs_batch(png_queue)

    print(f"Generated {len(assets)} SVGs and {len(png_queue)} PNGs in {repo_root}")


if __name__ == "__main__":
    main()
