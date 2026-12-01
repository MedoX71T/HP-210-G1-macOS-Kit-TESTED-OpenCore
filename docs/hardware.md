# HP 210 G1 hardware and patch record

**Scope:** the maintainer’s HP 210 G1 on patched macOS Ventura 13.7.8. Similar HP notebooks can have different radios, panels, USB wiring and firmware. A matching name on the lid is not enough to transplant an EFI.

| Item | What is known | Source |
| --- | --- | --- |
| CPU | Intel Core i3-4010U, 1.70 GHz, Haswell | Running system’s CPU brand string; prior project hardware record |
| Graphics / panel | Intel HD Graphics 4400; system reports 1536 MB shared graphics memory and 1366 × 768 | Display profiler and [About This Mac crop](assets/ventura-13-7-8.png); allocated memory does not prove Metal acceleration |
| RAM | 8 GB, reported as 1600 MHz DDR3 | About This Mac and the configured memory device |
| Wireless | Intel Wireless-AC 7260 listed for the original notebook; verify your own card | Previous hardware record; the EFI contains AirportItlwm and Intel Bluetooth components |
| Boot identity | `MacBookAir8,1` | `PlatformInfo → Generic → SystemProductName` in the [public template](../EFI/OC/config.example.plist); this is not an Apple laptop |
| OS | Ventura 13.7.8, build `22H730` | `sw_vers` on the running machine; screenshot independently shows Ventura 13.7.8 |

## Which OpenCore and Wi-Fi binaries are in this EFI?

**OpenCore 1.0.8 RELEASE, X64.** `BOOTx64.efi`, `OpenCore.efi`, `OpenCanopy.efi`, `OpenRuntime.efi` and `ResetNvramEntry.efi` matched the corresponding files from [Acidanthera’s 1.0.8 release](https://github.com/acidanthera/OpenCorePkg/releases/tag/1.0.8) byte for byte. The downloaded release ZIP also matched GitHub’s published SHA-256. Its `ocvalidate` returned **No issues found** for both the original Ventura config and the public template. This checks OpenCore’s configuration rules, not whether Sonoma boots.

**The supplied Wi-Fi kext is not a verified stock variant.** It identifies as AirportItlwm 2.3.0. Its executable and `Info.plist` do not match the [upstream v2.3.0](https://github.com/OpenIntelWireless/itlwm/releases/tag/v2.3.0) Ventura, Monterey, Sonoma 14.0 or Sonoma 14.4 stable packages. It is preserved exactly as supplied; its build provenance is unresolved. Don’t swap it in the working EFI or assume it will serve Sonoma because of its version number.

## What the Ventura config enables

| Subsystem | Configuration present | What still needs a functional test |
| --- | --- | --- |
| ACPI | 8 enabled SSDTs and 7 enabled ACPI patch entries. `SSDT-WMIS.aml` is disabled; the accompanying `.dsl` is source, not an enabled table. | Sleep/resume, lid events, battery reporting |
| Display | Lilu, WhateverGreen, framebuffer properties, SSDT-PNLF and BrightnessKeys | Acceleration in an actual workload, brightness keys and wake |
| Audio | AppleALC with **`alcid=13`** in this config. The older README’s layout 3 is not the baseline here. | Speakers, headphones and microphone separately |
| Input and ports | VoodooPS2Controller and its plugins; notebook-specific `USBMap.kext` | Keyboard, trackpad and every physical port after wake |
| Networking | AirportItlwm 2.3.0, IntelBluetoothFirmware, IntelBTPatcher, BlueToolFixup and RealtekRTL8111 | Association, data transfer, Bluetooth reconnect and Ethernet |

The active template has **26 enabled `Kernel → Add` entries** (including nested plugins) and **4 enabled UEFI drivers**. These are inventory counts, not test results. The previous release’s Monterey benchmarks do not measure this Ventura setup, and there is no Sonoma performance figure for this EFI.

## What had already been patched on Ventura?

The running Ventura installation’s `/System/Library/CoreServices/OpenCore-Legacy-Patcher.plist` records **OpenCore Legacy Patcher v2.5.1** and **PatcherSupportPkg v1.9.7** for build `22H730`. It names **Intel Haswell**, **Metal 3802 Common**, **Metal 3802 Common Extended**, **Monterey GVA** and **Monterey OpenCL**. These are labels from the installed system’s patch record, not a recipe for Sonoma or a new performance measurement. Those system files are **not** in this EFI.

## Reproducibility and limits

- The public snapshot preserves the supplied boot files and the order and values of all non-identity settings. The maintained [manifest](../manifests/ventura-sha256.txt) checks every public EFI file.
- The original `config.plist` is represented by `config.example.plist` with blank serial/MLB, a zero UUID and a six-byte zero ROM. Finder metadata and the spare `oldConfig.plist` are not part of the active EFI. The legacy Monterey templates also omit identities.
- Because the machine was already patched, a successful desktop on the owner’s installation is not a promise about a fresh installation. The exact system-volume patch set is not included in the EFI; no patching utility was run as part of this refresh.
- See the [Sonoma evidence and test plan](sonoma.md) and the [USB preparation guide](first-boot.md) before trying a different OS.
