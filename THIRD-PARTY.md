# Upstream components and licensing

The repository’s [MIT license](LICENSE) covers original project material, not the operating system or every binary in `EFI/`. The Ventura snapshot preserves the maintainer’s supplied files; a matching checksum establishes byte identity, not authorship, redistribution rights or upstream endorsement. The kit contains no macOS installer or Apple system-volume patch payloads.

| Components in this EFI | Project or reference |
| --- | --- |
| OpenCore, OpenRuntime, OpenCanopy, ResetNvramEntry | [Acidanthera / OpenCorePkg](https://github.com/acidanthera/OpenCorePkg) |
| Picker artwork, fonts and UEFI resources; HFS driver reference | [Acidanthera / OcBinaryData](https://github.com/acidanthera/OcBinaryData), [Dortania’s driver notes](https://dortania.github.io/OpenCore-Install-Guide/ktext.html). Do not assume `HfsPlus.efi` is covered by the project MIT license. |
| Lilu and plugins | [Lilu](https://github.com/acidanthera/Lilu), [WhateverGreen](https://github.com/acidanthera/WhateverGreen), [AppleALC](https://github.com/acidanthera/AppleALC), [RestrictEvents](https://github.com/acidanthera/RestrictEvents), [HibernationFixup](https://github.com/acidanthera/HibernationFixup), [FeatureUnlock](https://github.com/acidanthera/FeatureUnlock), [BrightnessKeys](https://github.com/acidanthera/BrightnessKeys) |
| SMC and battery support | [VirtualSMC and SMC plugins](https://github.com/acidanthera/VirtualSMC), [ECEnabler](https://github.com/averycblack/ECEnabler) |
| Keyboard and trackpad | [VoodooPS2](https://github.com/acidanthera/VoodooPS2), [VoodooInput](https://github.com/acidanthera/VoodooInput) |
| Wi-Fi and Bluetooth | [OpenIntelWireless / itlwm](https://github.com/OpenIntelWireless/itlwm), [IntelBluetoothFirmware](https://github.com/OpenIntelWireless/IntelBluetoothFirmware), [BrcmPatchRAM / BlueToolFixup](https://github.com/acidanthera/BrcmPatchRAM) |
| Ethernet and card reader | [Mieze / RTL8111 driver](https://github.com/Mieze/RTL8111_driver_for_OS_X), [Sinetek-rtsx (cholonam fork)](https://github.com/cholonam/Sinetek-rtsx) |
| Port map and patching context | [USBToolBox](https://github.com/USBToolBox/tool), [Dortania / OpenCore Legacy Patcher](https://github.com/dortania/OpenCore-Legacy-Patcher) (AMFIPass context; the application is not included) |

The ACPI tables, port map and configuration are specific to this notebook. Third-party software, fonts, firmware and imagery retain their respective terms. Review upstream license, notice, firmware and source-availability requirements before redistributing binaries; this credits list is not a substitute for those requirements. Apple, HP and Intel are trademarks of their respective owners. Independent community project; no vendor affiliation.
