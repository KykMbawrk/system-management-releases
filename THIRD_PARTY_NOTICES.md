# Third-party notices

System Management includes the following third-party components. They are used without
modification, each under its own license. The source code and license text of each component
are available at the linked address.

## Included in the app

| Component | Version | License | Source |
|---|---|---|---|
| LibreHardwareMonitorLib | 0.9.6 | MPL-2.0 | <https://github.com/LibreHardwareMonitor/LibreHardwareMonitor> |
| PawnIO modules (inside LibreHardwareMonitorLib) | as shipped with 0.9.6 | LGPL-2.1 | <https://github.com/namazso/PawnIO_modules> |
| DiskInfoToolkit (drive SMART, used by LibreHardwareMonitorLib) | 1.1.2 | MPL-2.0 | <https://github.com/Blacktempel/DiskInfoToolkit> |
| RAMSPDToolkit-NDD (memory SPD, used by LibreHardwareMonitorLib) | 1.4.2 | MPL-2.0 | <https://github.com/Blacktempel/RAMSPDToolkit> |
| HidSharp | 2.6.4 | Apache-2.0 | <https://software.seekye.com/hidsharp> |
| 7-Zip standalone console (`7za.exe`, unpacks the portable version) | 26.02 | GNU LGPL-2.1, parts BSD-3-Clause | <https://www.7-zip.org/> |
| Microsoft Edge WebView2 Runtime, fixed version | 150.0.4078.99 | Microsoft Software License Terms | <https://developer.microsoft.com/microsoft-edge/webview2/> |
| Microsoft.Web.WebView2 SDK | 1.0.3179.45 | BSD-3-Clause (Microsoft) | <https://aka.ms/webview> |
| Windows App SDK (WinUI 3) | 1.8 | Microsoft Software License Terms | <https://github.com/microsoft/windowsappsdk> |
| .NET runtime and libraries, including System.Management | 10.0 | MIT | <https://dot.net/> |

MPL-2.0 and LGPL-2.1 components are distributed unmodified. If any of their files were ever
modified, the modified source would be published under the same license.

## Not included

**PawnIO driver** (GPL-2.0-or-later, <https://pawnio.eu/>) is an optional system component that
the user installs separately. System Management does not ship, install or remove it. When it is
installed, the app uses it for motherboard sensors and fan control; without it the app works
and says which sensors are unavailable.

Before version 1.0.1 the app shipped LibreHardwareMonitorLib 0.9.4 with the WinRing0 and InpOut
drivers. WinRing0 has a known vulnerability (CVE-2020-14979), and both drivers were removed in
1.0.1.