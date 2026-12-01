# Contributing a field report

Start with the exact **laptop variant, CPU/iGPU, Wi-Fi card, macOS version/build and EFI revision**. Tell us which booted: the internal EFI or a separately selected USB. A report for an earlier Sonoma or Monterey configuration does not establish support for this Ventura baseline.

- Use the bug template for regressions. For a Sonoma result, complete the [on-device checklist](docs/sonoma.md) and state what was *not* tested.
- Include a redacted error line or a tight screenshot crop, not an EFI archive, full config, system log, NVRAM dump or IORegistry export. Never share machine identifiers or Apple account details.
- Keep binary changes separate from cosmetic cleanups. State the upstream project, version, source and reason. Test on USB before proposing a change to the Ventura baseline.
- Run `python3 scripts/efi.py verify` and `python3 -m unittest discover -s tests -v` from the checkout. For changes to known-good EFI files, review the differences first, then follow [the manifest procedure](RELEASE_CHECKSUMS.md).

For private reports, see [Security](SECURITY.md). For community expectations, see the [code of conduct](CODE_OF_CONDUCT.md).
