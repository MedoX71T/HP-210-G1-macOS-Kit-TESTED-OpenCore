# Sonoma 14.8.9 on the HP 210 G1: upgrade test record

**Status: offered, not boot-tested with the current Ventura EFI.** [Software Update](assets/sonoma-update-offer.png) displayed macOS Sonoma **14.8.9** and an **Upgrade Now** button. The [other screenshot](assets/ventura-13-7-8.png) shows Ventura 13.7.8 running. Neither shows Sonoma installed. The former Sonoma 14.8 EFI was a different configuration and was removed from the current tree.

## Before a Sonoma trial

1. **Prove recovery first.** Back up your data separately from your working EFI. Boot the existing Ventura installation from an independent, known-good USB. If that test fails, stop. Recovering an EFI does **not** downgrade an updated OS or restore user data.
2. **Isolate the trial.** Use a separate test disk for Sonoma and a separate test USB for its EFI. Keep the working Ventura installation and recovery USB unchanged. Do not merge files from the old Sonoma pack or change the Ventura baseline to make a trial start.
3. **Check two version-specific dependencies.** The Intel Wi-Fi project distributes different AirportItlwm builds for Ventura and Sonoma, and splits Sonoma at 14.4 because of an API change. For 14.8.9, review its 14.4+ variant, not just the shared `2.3.0` number.[1] The [supplied Wi-Fi kext](hardware.md) did not byte-match the upstream Ventura or Sonoma stable assets. Test Wi-Fi on the separate candidate; do not replace the working copy. Record the exact graphics patch set and compatibility with the target OS build; an HD 4400 appearing in System Information is not a Metal test. OpenCore Legacy Patcher documents support for specific Intel Macs, not the physical HP 210 G1.[2]
4. **Run the checks on the private candidate.** Use a matching `ocvalidate`, inspect enabled file paths and keep a private change log. If an OS build, graphics patch or network driver cannot be identified, mark it *unknown*, not working. Do not lower security settings as a generic troubleshooting step.

## Evidence needed to change the status

All rows below are **not yet recorded on Sonoma with this EFI**. Enter an actual result and any required patch version; leave anything you didn’t test explicitly untested.

| Test | What to record |
| --- | --- |
| Install and boot | Exact Sonoma version/build from `sw_vers`, EFI revision, patch versions, one cold boot and one restart from the test USB |
| Display | Panel resolution, Metal/acceleration check in a real application, brightness controls and post-wake display |
| Input and audio | Keyboard, trackpad, internal speakers, headphones, microphone |
| Connectivity and ports | Wi-Fi transfer, Bluetooth reconnect, Ethernet and each physical USB port |
| Power and recovery | Battery readout, a sleep/wake cycle, and a return boot to the untouched Ventura disk using the known-good EFI |

**If it fails:** power down, disconnect the test disk/USB and select the existing Ventura boot device. If the original OS or data was changed, use your separate recovery/backup plan; replacing boot files is not a rollback of the OS. Share a [redacted field report](../CONTRIBUTING.md), never a full EFI or machine serial.

## Sources

[1] https://github.com/OpenIntelWireless/itlwm/releases/tag/v2.3.0 — OpenIntelWireless: itlwm v2.3.0 release notes
[2] https://dortania.github.io/OpenCore-Legacy-Patcher/MODELS.html — Dortania: OpenCore Legacy Patcher supported models
