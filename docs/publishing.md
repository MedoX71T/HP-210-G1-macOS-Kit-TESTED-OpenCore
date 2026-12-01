# Publishing the field notes

The repository README is the public source of record. Keep its first paragraph, the [OS status data](compatibility.json), the [documentation index](llms.txt) and the [optional static page](index.html) consistent. Keep every hardware claim tied to the OS build and the actual test result.

## GitHub About and social preview

For MedoX71T’s repository settings:

- **Description:** MedoX71T’s HP 210 G1 Hackintosh: OpenCore 1.0.8 EFI for macOS Ventura 13.7.8 on Intel HD 4400, with the original desktop screenshot and USB setup notes.
- **Suggested topics:** `hp-210-g1`, `hackintosh`, `hackintosh-laptop`, `opencore`, `efi`, `haswell`, `intel-hd-4400`, `macos-ventura`, `airportitlwm`.
- **Social preview:** use [the 1280 × 640 artwork](assets/social-preview.png) in the repository’s social-preview setting. The [README banner](assets/field-notes.svg) lives in Git, so it travels with forks and archives.
- **Optional GitHub Pages:** the static entry is `docs/index.html`, with no build dependencies. Publish from `/docs` on the default branch if wanted. The page points back to the repository as the canonical source; do not advertise a Pages URL until it is live.

The site self-hosts [Allerta Stencil](https://fonts.google.com/specimen/Allerta+Stencil) for the model lettering. Its [SIL Open Font License](assets/fonts/Allerta-Stencil-OFL.txt) travels with the font. MedoX71T’s [original screenshot](assets/Ventura.png) is byte-pinned: its native dimensions and SHA-256 are in the [compatibility record](compatibility.json), rather than written into the PNG. The share card embeds the method used to create it. The browser’s fallback icon is derived from [the horizon mark](assets/field-mark.svg).

## Publication checks

1. Run the [template and archive checks](../RELEASE_CHECKSUMS.md). Resolve upstream validator findings or document their scope; don’t interpret a green ZIP check as a hardware pass.
2. Review the [third-party notices](../THIRD-PARTY.md) and any source, notice or redistribution obligations before releasing binary assets.
3. Check the new tree for private fields. Earlier Git history and release downloads are separate from this cleanup: review them independently and retire exposed private identities. Never attach an unredacted rollback archive to a release.

Search terms to spot-check after publication: “HP 210 G1 Ventura OpenCore EFI”, “HP 210 G1 Intel HD 4400 Ventura”, and “i3-4010U HD 4400 Hackintosh USB boot”. Check that the result identifies MedoX71T’s Ventura configuration and distinguishes it from the Monterey archive. Search indexing, rankings and AI recommendations are not guaranteed.
