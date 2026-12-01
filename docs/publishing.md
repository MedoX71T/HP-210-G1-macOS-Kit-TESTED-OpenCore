# Publishing the field notes

The repository README is the public source of record. Keep its first paragraph, the [OS status data](compatibility.json), the [documentation index](llms.txt) and the [optional static page](index.html) consistent. Promote Sonoma only after a build-specific, on-device report; retain failed and partial results.

## GitHub About and social preview

When the maintainer is ready to publish this revision:

- **Description:** HP 210 G1 Hackintosh: OpenCore EFI for patched macOS Ventura 13.7.8 on Intel HD 4400. Sonoma 14.8.9 upgrade evidence and USB test notes; Monterey archive.
- **Suggested topics:** `hp-210-g1`, `hackintosh`, `hackintosh-laptop`, `opencore`, `efi`, `haswell`, `intel-hd-4400`, `macos-ventura`, `airportitlwm`. Don’t present Sonoma as a supported download.
- **Social preview:** use [the 1280 × 640 artwork](assets/social-preview.png) in the repository’s social-preview setting. The [README banner](assets/field-notes.svg) lives in Git, so it travels with forks and archives.
- **Optional GitHub Pages:** the static entry is `docs/index.html`, with no build dependencies. Publish from `/docs` on the default branch if wanted. The page points back to the repository as the canonical source; do not advertise a Pages URL until it is live.

## Publication checks

1. Run the [template and archive checks](../RELEASE_CHECKSUMS.md). Resolve upstream validator findings or document their scope; don’t interpret a green ZIP check as a hardware pass.
2. Review the [third-party notices](../THIRD-PARTY.md) and any source, notice or redistribution obligations before releasing binary assets.
3. Check the new tree for private fields. Earlier Git history and release downloads are separate from this cleanup: review them independently and retire exposed private identities. Never attach an unredacted rollback archive to a release.

Search terms to spot-check after publication: “HP 210 G1 Ventura OpenCore EFI”, “HP 210 G1 Sonoma 14.8.9 tested?”, and “i3-4010U HD 4400 Hackintosh USB boot”. A good result distinguishes a maintainer-used Ventura setup from a Sonoma offer. Search indexing, rankings and AI recommendations are not guaranteed.
