<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="wordmarks/plain/svg/revoke-wordmark-plain-brand-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="wordmarks/plain/svg/revoke-wordmark-plain-mono-light.svg" />
    <img alt="Revoke.cash" src="wordmarks/plain/svg/revoke-wordmark-plain-mono-light.svg" height="56" />
  </picture>
</p>

# Revoke.cash Brand Assets

Official logomarks, wordmarks, color tokens, and media assets for **Revoke.cash** (`revoke.cash`).

All SVGs use **outlined vector paths** (zero external font dependencies). All PNGs are high-resolution exports (`1024px` for square logomarks, `2000px` wide for wordmarks).

---

## Usage Guidelines

- **Default standalone logomark:** [`filled`](logomarks/filled/) (`#fdb952` square with `#0f0f0f` `r`) for avatars, app icons, GitHub org, Discord, social profiles, and partner tiles on either light or dark backgrounds.
- **Cutout logomark:** [`cutout`](logomarks/cutout/) (square mark with a transparent `r` cutout) for monochrome or custom surfaces where the underlying background shows through. Use `brand-dark` (`#fdb952`) on dark surfaces and `mono-light` (`#0f0f0f`) on light surfaces.
- **Default wordmark:** [`plain`](wordmarks/plain/) (transparent lowercase `revoke` wordmark) for docs, partner/sponsor walls, slides, and headers.
  - On **light backgrounds** or **Revoke Yellow (`#fdb952`)** surfaces, use `mono-light` (`#0f0f0f`).
  - On **dark backgrounds**, use `brand-dark` (`#fdb952`) or `mono-dark` (`#ffffff`).
  - Avoid placing the Revoke Yellow (`#fdb952`) wordmark directly on white or light backgrounds where contrast is insufficient.
- **Boxed wordmark lockup:** [`boxed`](wordmarks/boxed/) (`#0f0f0f` wordmark inside a solid `#fdb952` rectangle, matching the `revoke.cash` navigation header) when you want Revoke Yellow brand presence on light or dark backgrounds without sacrificing contrast.
- **Brand naming:** Write **Revoke.cash** or **Revoke** in prose, headings, and links. Reserve the all-lowercase `revoke` styling strictly for the graphical wordmark.

---

## Colorway Naming Convention

Assets use semantic colorway suffixes indicating their intended surface:

| Suffix | Intended Background | Background Fill | Foreground / Text |
| --- | --- | --- | --- |
| `brand` | Light or dark backgrounds (self-contained) | `#fdb952` | `#0f0f0f` |
| `brand-dark` | Dark backgrounds (Black, `#0f0f0f`) | Transparent | `#fdb952` |
| `mono-light` | Light backgrounds (White) or Revoke Yellow surfaces | Transparent | `#0f0f0f` |
| `mono-dark` | Dark backgrounds (Black, `#0f0f0f`) | Transparent | `#ffffff` |

---

## Logomarks

| Variant | Preview (adaptive) | Brand | Brand Dark | Mono Light |
| --- | :---: | --- | --- | --- |
| **Filled** *(Default)*<br>Solid Revoke Yellow square with `#0f0f0f` `r` (avatars, profiles, standalone) | <img alt="Filled logomark" src="logomarks/filled/svg/revoke-mark-filled-brand.svg" height="44" /> | [SVG](logomarks/filled/svg/revoke-mark-filled-brand.svg) · [PNG](logomarks/filled/png/revoke-mark-filled-brand.png) | - | - |
| **Cutout**<br>Square mark with transparent `r` cutout (monochrome or custom surfaces) | <picture><source media="(prefers-color-scheme: dark)" srcset="logomarks/cutout/svg/revoke-mark-cutout-brand-dark.svg" /><img alt="Cutout logomark" src="logomarks/cutout/svg/revoke-mark-cutout-mono-light.svg" height="44" /></picture> | - | [SVG](logomarks/cutout/svg/revoke-mark-cutout-brand-dark.svg) · [PNG](logomarks/cutout/png/revoke-mark-cutout-brand-dark.png) | [SVG](logomarks/cutout/svg/revoke-mark-cutout-mono-light.svg) · [PNG](logomarks/cutout/png/revoke-mark-cutout-mono-light.png) |

---

## Wordmarks

| Variant | Preview (adaptive) | Brand | Brand Dark | Mono Light | Mono Dark |
| --- | :---: | --- | --- | --- | --- |
| **Plain** *(Default)*<br>Transparent lowercase `revoke` wordmark | <picture><source media="(prefers-color-scheme: dark)" srcset="wordmarks/plain/svg/revoke-wordmark-plain-brand-dark.svg" /><img alt="Plain wordmark" src="wordmarks/plain/svg/revoke-wordmark-plain-mono-light.svg" height="32" /></picture> | - | [SVG](wordmarks/plain/svg/revoke-wordmark-plain-brand-dark.svg) · [PNG](wordmarks/plain/png/revoke-wordmark-plain-brand-dark.png) | [SVG](wordmarks/plain/svg/revoke-wordmark-plain-mono-light.svg) · [PNG](wordmarks/plain/png/revoke-wordmark-plain-mono-light.png) | [SVG](wordmarks/plain/svg/revoke-wordmark-plain-mono-dark.svg) · [PNG](wordmarks/plain/png/revoke-wordmark-plain-mono-dark.png) |
| **Boxed** *(Header Lockup)*<br>Black `revoke` inside a Revoke Yellow rectangle | <img alt="Boxed wordmark" src="wordmarks/boxed/svg/revoke-wordmark-boxed-brand.svg" height="44" /> | [SVG](wordmarks/boxed/svg/revoke-wordmark-boxed-brand.svg) · [PNG](wordmarks/boxed/png/revoke-wordmark-boxed-brand.png) | - | - | - |

---

## Brand Palette & Typography

Machine-readable tokens live in [`tokens.json`](tokens.json).

| Token | Hex | OKLCH | Usage |
| --- | --- | --- | --- |
| **Revoke Yellow** | `#fdb952` | `oklch(0.831 0.141 74.7)` | Primary brand accent, filled icon background, boxed wordmark background, dark-mode wordmark |
| **Revoke Black** | `#0f0f0f` | `oklch(0.168 0 0)` | Wordmark ink on light/yellow surfaces, `r` glyph on Revoke Yellow, dark banner surface |
| **Pure Black** | `#000000` | `oklch(0.000 0 0)` | Primary dark UI background |
| **Pure White** | `#ffffff` | `oklch(1.000 0 0)` | Primary light UI background & dark-mode monochrome wordmark |

- **Headings:** [Outfit](https://fonts.google.com/specimen/Outfit) (SemiBold `600`, customized on `revoke.cash` as `Outfit-Revoke` with Revoke's geometric lowercase `r`)
- **Body / UI:** System sans-serif (`system-ui`, `-apple-system`, `Segoe UI`, `Roboto`, `sans-serif`)
- **Monospace:** [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) (addresses, transaction hashes, and technical metadata)

---

## Additional Media

- [`media/revoke-cover-brand.png`](media/revoke-cover-brand.png) (`3840x1920`) solid Revoke Yellow cover with black wordmark
- [`media/revoke-cover-wavy.jpg`](media/revoke-cover-wavy.jpg) (`2000x1200`) Revoke Yellow wavy-line cover with black wordmark
- [`media/revoke-banner-dark.png`](media/revoke-banner-dark.png) / [`media/revoke-banner-dark.svg`](media/revoke-banner-dark.svg) (`900x300`) dark wavy-line banner with Revoke Yellow wordmark
- [`media/revoke-og-light.jpg`](media/revoke-og-light.jpg) (`1200x630`) light wavy-line OpenGraph social card with black wordmark

---

## Repository Structure

```text
brand-assets/
├── README.md
├── tokens.json
├── logomarks/
│   ├── filled/{svg,png}/
│   └── cutout/{svg,png}/
├── wordmarks/
│   ├── plain/{svg,png}/
│   └── boxed/{svg,png}/
├── media/
└── scripts/
    └── generate.py
```

### Regenerating Assets

Requires Python 3 and [Inkscape](https://inkscape.org/) (pass `--skip-png` to regenerate SVGs only):

```bash
python3 scripts/generate.py
```
