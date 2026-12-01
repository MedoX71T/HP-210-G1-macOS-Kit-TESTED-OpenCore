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

Historical project guides also credit the [Arabic Hackintosh Team](https://github.com/ARhackintosh/ARtutorial) and [Dortania](https://dortania.github.io/OpenCore-Install-Guide/).

## OpenCore 1.0.8 upstream notice

From the [versioned OpenCorePkg license](https://github.com/acidanthera/OpenCorePkg/blob/1.0.8/LICENSE.txt), reproduced below for the matching binaries. This notice does not relicense other components.

```text
Copyright (c) 2016-2017, The HermitCrabs Lab
Copyright (c) 2016-2020, Download-Fritz
Copyright (c) 2017-2020, savvas
Copyright (c) 2016-2020, vit9696

All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```
