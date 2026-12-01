---
version: alpha
name: HP 210 G1 OpenCore Field Notes
description: The original Ventura desktop on MedoX71T’s HP 210 G1, a low horizon of stage light, and the notes that explain the build.
colors:
  sky: "#101220"
  on-sky: "#f7f5f9"
  sky-note: "#ced0e1"
  sky-link: "#e4e6ff"
  cobalt: "#303d71"
  rose: "#c487a7"
  lit: "#f8f6f8"
  paper: "#f8f6f8"
  ink: "#1b1d2e"
  muted: "#4c4e60"
  line: "#c9c8d2"
  link: "#343f84"
  focus: "#724467"
  sky-focus: "#ffc7de"
  night-sky: "#080a12"
  night-on-sky: "#f5f4fa"
  night-sky-note: "#c3c5d7"
  night-sky-link: "#dfe3ff"
  day-sky: "#eeeaf0"
  day-on-sky: "#191b2d"
  day-sky-note: "#45475d"
  day-sky-link: "#313c7a"
  day-sky-focus: "#72355f"
typography:
  display:
    fontFamily: "'Allerta Stencil', 'Trebuchet MS', sans-serif"
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: -0.03em
  display-compact:
    fontFamily: "'Allerta Stencil', 'Trebuchet MS', sans-serif"
    fontSize: 2.4rem
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: -0.03em
  title:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 1.45rem
    fontWeight: 450
    lineHeight: 1.24
    letterSpacing: -0.025em
  headline:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 1.9rem
    fontWeight: 620
    lineHeight: 1.12
    letterSpacing: -0.035em
  body:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.6
  opening:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 1.06rem
    fontWeight: 400
    lineHeight: 1.55
  project-link:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 0.93rem
    fontWeight: 400
    lineHeight: 1.6
  caption:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 0.88rem
    fontWeight: 400
    lineHeight: 1.6
  cue:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 0.93rem
    fontWeight: 400
    lineHeight: 1.55
  cue-checked:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 0.93rem
    fontWeight: 650
    lineHeight: 1.55
  hardware-value:
    fontFamily: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif
    fontSize: 1rem
    fontWeight: 570
    lineHeight: 1.6
  code:
    fontFamily: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace
    fontSize: 0.9em
  banner-signature:
    fontFamily: Helvetica Neue, Helvetica, Arial, sans-serif
    fontSize: 42px
    fontWeight: 600
    letterSpacing: -0.7px
rounded:
  square: 0px
spacing:
  mast-gap: 1rem
  cue-gap: 1.05rem
  entry-stack-gap: 1.15rem
  files-gap: 1.3rem
  procedure-indent: 1.4rem
  row-inset: 0.46rem
  edge-min: 1rem
  edge-max: 4.75rem
components:
  project-navigation:
    backgroundColor: '{colors.sky}'
    textColor: '{colors.sky-note}'
    typography: '{typography.project-link}'
  model-designation:
    textColor: '{colors.on-sky}'
    typography: '{typography.display}'
  desktop-frame:
    rounded: '{rounded.square}'
  desktop-caption:
    textColor: '{colors.sky-note}'
    typography: '{typography.caption}'
  original-link:
    textColor: '{colors.sky-link}'
    typography: '{typography.caption}'
  backdrop-option:
    textColor: '{colors.sky-note}'
    typography: '{typography.cue}'
    rounded: '{rounded.square}'
  backdrop-option-checked:
    textColor: '{colors.on-sky}'
    typography: '{typography.cue-checked}'
  hardware-row:
    backgroundColor: '{colors.paper}'
    textColor: '{colors.muted}'
    typography: '{typography.body}'
  hardware-value:
    textColor: '{colors.ink}'
    typography: '{typography.hardware-value}'
  usb-procedure:
    backgroundColor: '{colors.paper}'
    textColor: '{colors.ink}'
    typography: '{typography.body}'
  repository-signature:
    textColor: '{colors.lit}'
    typography: '{typography.banner-signature}'
---

# Design System: HP 210 G1 OpenCore Field Notes

## Overview

**Creative North Star: "The stage wash"**

The desktop is the evidence. MedoX71T’s screenshot shows Ventura 13.7.8 on one patched HP 210 G1. Both entrances give the whole frame more room than the owner signature, the model name or the instructions that follow.

The theatrical cyclorama sits outside the picture. A low band of cobalt and rose meets pale reading paper. Above it, the owner identifies the machine; below it, short headings, ruled facts and numbered steps explain what is in the EFI and what is already installed on the laptop.

**Key Characteristics:**

- One unaltered desktop, with a direct link to its original PNG.
- One stencil model name; plain sans for the owner and the notes.
- A changeable stage above a fixed, single reading measure.

## Colors

| Role | Where it belongs |
| --- | --- |
| Primary: cobalt | The low blue horizon joins the website, GitHub signature and favicon. Reading links use the separate indigo `link` ink, not the decorative cobalt. |
| Secondary: rose | A narrow warm band in the Dawn wash. It mixes into `lit`, which meets `paper` at the same color. Rose is not a warning or an action state. |
| Neutral: stage | In Dawn, `sky` carries `on-sky` lettering, `sky-note` for secondary facts and `sky-link` for links. Night pairs a near-black blue with pale type; Day pairs a pale sky with dark type. The `night-` and `day-` tokens record just those overrides. Day also has its own focus color. |
| Neutral: reading paper | `ink` is for headings and facts; `muted` is for field names and the footer. `line` separates entries. `focus` is the outline on paper, distinct from `sky-focus` on the stage. None of the lighting choices changes these reading colors. |

**The Surround Rule.** Change the light around the desktop, not the pixels in it or the paper beneath it.

The frontmatter records colors from [the stylesheet](docs/assets/field-notes.css); the tonal strips in the companion file are swatch previews, not extra production tints.

## Typography

Allerta Stencil is a locally served 400-weight face, preloaded with `font-display: swap`; Trebuchet MS and sans-serif are its fallbacks. The website uses the system sans stack for reading, not a second downloaded family. The SVG byline has its own Helvetica Neue / Helvetica / Arial stack so GitHub does not need the website font.

- **Model and title.** A plain lead-in (“macOS Ventura on my”) and **HP 210 G1** form one heading. On the wide layout the model scales with `clamp(2.85rem, 4.25vw, 4.45rem)`; the `display` token deliberately leaves size fluid. In the single column the model is `1.5em` alongside the lead-in; at `32rem` and below it takes its own line at `2.4rem`.
- **Reading.** Section headings use a close line height (1.12) and weight 620. They step from `1.9rem` to `1.65rem` on a phone. Body copy is `1rem` at 1.6; the opening is a little larger on wide screens. The source dimensions sit below the picture, not over it.
- **Technical detail.** Use the mono stack for identifiers such as `MacBookAir8,1` and file paths. Dimensions, build numbers and hardware values use tabular figures without turning whole sentences into code.

**The Model Rule.** Set the physical model in stencil. Keep the sentence around it, the owner’s name and the instructions in sans.

## Layout

The masthead, desktop and notes share the same left and right edges: a centered wrapper capped at `82rem`, with a gutter of `clamp(1rem, 4.4vw, 4.75rem)` on each side. The horizon alone runs edge to edge.

| Width | Desktop and introduction | Reading column |
| --- | --- | --- |
| Above `56rem` | Picture and caption span both rows on the left. A `2fr` picture track faces a `.86fr` text track (minimum `17.5rem`). The model sits above the introduction; the introduction stops at `37ch`. | A narrow heading column faces a wider body column (`.63fr / 1.37fr`). Text and spec rows stop at `68ch`. |
| At or below `56rem` | One column: title, complete picture with caption, then introduction and lighting choices. The title can run across one line; radio labels have a `44px` minimum height. | Section title above its text; keep the same `68ch` limit. |
| At or below `32rem` | Smaller signature mark, tighter navigation and a two-line title. The caption can wrap rather than squeeze the image. | Section headings shrink; the label/value rows keep two columns, with a `6rem` minimum for the label. |

Check the image bounds, not just the presence of the title. The reviewed `1366 × 768` viewport shows the complete image from about y=111 to 578; at `390 × 844`, from y=163 to 363. These are checks on the composition, not fixed heights.

## Elevation & Depth

Dawn runs from the dark sky through cobalt, a violet middle and rose into the paper. Night ends in blue slate; Day is a pale wash into paper. The band is shallow (`clamp(2.5rem, 5.4vw, 5.25rem)`). Night and Day crossfade as layers **inside the band**, not across the figure. There are no box shadows, floating cards or entrance animations.

**The Horizon Rule.** Let the band of light carry the depth. Neither the screenshot nor the reading sections cast a shadow.

## Shapes

The desktop is a square-cornered rectangle at its native proportions. It has no bezel or radius. The reading surface uses space and straight `1px` rules rather than card outlines. The small [favicon and signature mark](docs/assets/field-mark.svg) is the exception: a square `32 × 32` drawing with a five-unit corner radius on its dark ground and a horizontal slice of light. That radius is not a panel token.

## Components

**Masthead.** The horizon mark and “MedoX71T” link to the owner at left. “Hardware”, “USB setup” and “GitHub” stay visible at right; only the repository link carries an outward arrow. The header is at least `4.1rem` tall (`3.5rem` on a phone); each link keeps a `44px` minimum height. Links gain an underline on hover. A skip link visible on focus reaches the main content; focus uses a `2px` outline, offset `4px` from the target.

**Desktop figure.** [The website](docs/index.html#desktop) displays `assets/Ventura.png`; [the README](README.md) displays `docs/assets/Ventura.png`. These resolve to **the same owner-approved, already-blurred original**. Keep its intrinsic `1366 × 768` dimensions, `width: 100%`, automatic height and `object-fit: contain`. On the site the image itself links to the file with a zoom-in cursor; below it, “My desktop · 1366 × 768” sits opposite the underlined **Open original PNG** link. Keep the alt text about the physical HP and the About This Mac window. [The compatibility record](docs/compatibility.json) owns the dimensions and SHA-256; do not embed provenance by changing the PNG.

**Backdrop.** A fieldset labeled “Backdrop” has three native radios, in order: **Night / Dawn / Day**. Selection adds weight and a `2px` underline; it does not depend on hue. Arrow keys keep their native behavior. Keyboard focus outlines the visible label with a `3px` offset. [The script](docs/assets/backdrop.js) reads `?light=night`, `?light=dawn` or `?light=day`. Missing or invalid values select Dawn. A change replaces the URL entry, keeping other parameters and the fragment; selecting Dawn removes `light`. Back/forward navigation reads the address again.

Only the masthead and stage colors and the horizon transition (`400ms`, `cubic-bezier(.16,1,.3,1)`). Reduced motion makes changes immediate. Without JavaScript, Dawn and all the content and links are already in the HTML; the unused fieldset stays hidden. Forced colors hides the horizon and provides a system-color indication for selection and focus. Print also omits the controls and wash, keeping the screenshot and notes on white.

**Reading entries.** “Inside this HP” pairs plain labels with slightly heavier values in a definition list. “EFI files” distinguishes the active template from the untested-for-this-release archive. “Try it on USB” uses a numbered list with bold action phrases: keep a known-good recovery USB, personalize a *second* USB, then try the existing installation. Write in the owner’s voice: the pictured installation is Ventura 13.7.8 (22H730), OpenCore 1.0.8 is the bootloader, and the Haswell system-volume patches are not installed by copying the EFI. `MacBookAir8,1` is a profile, not the hardware model.

**GitHub signature.** [The banner](docs/assets/field-notes.svg) is a `1100 × 72` SVG: “MedoX71T” at left, “OpenCore Field Notes” at right, both on one baseline above a low spill of light. It is a byline, not an illustrated cover. In the README it is followed by the model heading, the actual desktop, then the owner’s paragraph and original-file link. GitHub supplies the Markdown typography; there is no simulated backdrop control or replacement preview there. The separate `docs/assets/social-preview.png` is for link sharing, never the displayed desktop.

## Do's and Don'ts

### Do:

- Do display the same original PNG on both entrances and keep a text link to the file beside the evidence.
- Do identify the physical HP, the patched Ventura build and its owner before giving USB instructions.
- Do use labeled native controls and keep the evidence, navigation and reading order useful without JavaScript.

### Don't:

- Don't crop, mask, tint, overlay, re-blur, regenerate or rewrite the metadata of the desktop; a thumbnail that links to the original is still the wrong display image.
- Don't put a badge row, oversized banner or download pitch ahead of the desktop.
- Don't present the archived configuration as retested, or one running desktop as proof of a clean install, every peripheral or another notebook.
