<div align="center">

<img src="assets/icon.png" width="128" height="128" alt="System Management">

# System Management

**Windows PC maintenance and monitoring — in one window**

Sensors and fans, processor energy efficiency, disk cleanup, data transfer, apps and startup, power and recovery.
Every risky action runs only after a review and your confirmation. Updates install in one click.

[![Latest version](https://img.shields.io/github/v/release/KykMbawrk/system-management-releases?label=version&color=0ea5e9&style=for-the-badge)](https://github.com/KykMbawrk/system-management-releases/releases/latest)
[![Windows 10 / 11](https://img.shields.io/badge/Windows-10%20%2F%2011%20x64-0078D4?style=for-the-badge&logo=windows&logoColor=white)](#-requirements)
[![Downloads](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FKykMbawrk%2Fsystem-management-releases%2Fbadges%2Fdownloads.json&style=for-the-badge)](https://github.com/KykMbawrk/system-management-releases/releases)

<a href="https://github.com/KykMbawrk/system-management-releases/releases/latest"><img src="https://img.shields.io/github/v/release/KykMbawrk/system-management-releases?label=Download&color=16a34a&labelColor=15803d&style=for-the-badge" width="260" alt="Download the latest version"></a>

<sub>Opens the latest release: choose the <b>installer</b> or the <b>portable</b> version</sub>

[Questions and ideas](https://github.com/KykMbawrk/system-management-releases/discussions) · [Report a bug](https://github.com/KykMbawrk/system-management-releases/issues/new/choose) · [Security policy](SECURITY.md)

</div>

---

## 📸 Screenshots

| | |
|---|---|
| ![PC Overview: hardware, health and system information](docs/screenshots/overview.png) | ![Sensors: temperatures with live history](docs/screenshots/sensors.png) |
| **PC Overview** — hardware, health and system information | **Sensors** — temperatures, load, fans and power in real time |
| ![Disk Cleanup: tasks with their sizes](docs/screenshots/cleanup.png) | ![Cooling: Auto, Manual or Curve mode for every fan](docs/screenshots/cooling.png) |
| **Disk Cleanup** — every task with its size | **Cooling** — Auto, Manual or Curve mode for every fan |
| ![Schedule: create a cleanup profile](docs/screenshots/schedule-profile.png) | ![Drive details: SMART health](docs/screenshots/drive-details.png) |
| **Schedule** — create a cleanup profile right in the schedule window | **Details** — SMART health of the drive |
| ![Energy efficiency: processor modes with measured frequency and power](docs/screenshots/energy.png) | |
| **Energy efficiency** — processor modes with the measured frequency and power of each | |

---

## ✨ Features

### 🖥️ System & Monitoring

| | |
|---|---|
| **PC Overview** | CPU, motherboard, graphics card, memory, drives and system status on one screen. **Details** shows SMART for the drive (health, remaining life, temperature limits, data written, power-on hours) and the memory modules with their SPD timings. Problems are shown as a list, many with a button that opens the right section. |
| **Sensors** | Temperatures, load, fans, power and network in real time, with 60-second and 5-minute charts. Overheating alerts with a shared threshold or a separate one for each sensor — also while the window is minimized. Export to CSV. |
| **Displays** | Connected displays with their resolution and refresh rate; the **Identify** button shows which screen is which. New display settings are applied on trial: unless you confirm them, the previous ones come back after a few seconds. |

### 🧹 Cleanup & Storage

| | |
|---|---|
| **Disk Cleanup** | Temporary files of every user, app caches, Windows maintenance and compression. Windows' own Disk Cleanup runs with all of its categories except your **Downloads** folder. Ready-made **Recommended** and **Maximum cleanup** presets. Scan and review first, then confirm — **nothing is deleted without your consent**. While it runs, the top bar shows the current task, the percent and its place in the queue on any tab; **Cancel** interrupts the running command at once. The report for every run tells completed, skipped and failed tasks apart. |
| **Schedule** | Automatic cleanup on a schedule, without opening the window, with the task profile you choose — a cleanup profile can be created, edited and deleted right in the schedule window. System cleanup and app cache cleanup are set up in the same window, which shows the task list and the next and last run. A missed run is performed later, also on battery power. |
| **Data Transfer** | Move large folders to another local NTFS drive: a link stays in the old place, so programs notice nothing. Checks before the move, and you can move a folder back at any time: the progress is shown, and the operation can be canceled. The list of moved folders has search and filters. |
| **Explorer** | A file manager with full rights: sees hidden and system items, bulk rename with a preview of the result, finds the largest files and folders, attributes and ownership. Protected system folders can't be changed — not even by accident. |
| **Recovery** | Windows restore point, undoing compression, bringing back Windows settings disabled by the cleanup, a journal of the changes made by the app and moving transferred folders back. Each operation runs separately; answers to common questions are right there. |

### 📦 Apps & Startup

| | |
|---|---|
| **Applications** | Installed programs and their removal, one after another; a program counts as removed only when its entry is gone from Windows. Leftovers in AppData and the registry are on the **Leftover Data** tab: folders go to the Recycle Bin, and every registry key is saved to a .reg file first. Windows components such as Edge and OneDrive; built-in Windows apps — the ones Windows needs are not listed and can't be removed. |
| **Startup** | Startup programs, scheduled tasks and third-party services. Disabling is a safe action that you can undo at any time. Programs without a digital signature and services with a delayed start are marked. |

### 🌡️ Hardware & Cooling

| | |
|---|---|
| **Cooling** | Motherboard fan control: calibration, **Quiet (30%)**, **Balanced (50%)** and **Maximum (100%)** presets, your own presets and curves. Fans get readable numbered names — **CPU Fan**, **Case Fan 2**, **Pump** — and **Find fans** spins quiet connectors up for 5 seconds to show what is plugged in. Every fan has three modes: in **Auto** the motherboard (BIOS/UEFI) keeps control, in **Manual** the slider sets the speed, and in **Curve** the speed follows an averaged CPU temperature and rises to 100% at the processor temperature limit. The app controls the fans only while it is running; one button returns control to the board (BIOS/UEFI). Enabled curves resume after the app restarts, and the speeds and curves you set are restored after the computer wakes from sleep. A switch in the section header hands all fans over to the board and back: manual speeds and curves are kept for the next time it is turned on. The first time the section runs, it offers once to calibrate the fans. Graphics cards are not touched. |
| **Energy efficiency** | Less heat, noise and power draw: **Quiet**, **Eco**, **Balanced**, **Max** and **Auto** processor modes, a maximum frequency slider and turbo boost. Idle parking and parking under load, slowing down background programs like Task Manager's efficiency mode. A built-in CPU test measures the frequency, peak power and savings of every step; the first time the section runs, it offers once to run the test. The original power plan values are saved before the first change, and **Restore original** brings them back; you choose whether the mode stays after the app closes and which Windows power plan to switch to then. The mode is kept when the power plan changes. A switch in the section header turns the whole section on and off: while it is off, the original processor settings are restored and the section settings are kept for the next time it is turned on. On hybrid Intel processors (LGA1700), limits apply to both P-cores and E-cores; where **Maximum processor state** cannot lower the clock below the base frequency (several Ryzen models on AM4, for example), the CPU test measures frequency limits below it and **Quiet** uses them. |
| **Power Management** | Shutdown or restart timer (from 1 minute to 24 hours) that is visible in every section and can still be canceled after the app restarts. Lock, sleep, hibernate, sign out. Power plans, including the hidden **Ultimate Performance**. Restart to BIOS/UEFI, one-time Safe Mode, battery wear report. |

### ⚙️ Settings

The gear icon at the bottom of the sidebar: English and Russian interface; light, dark or system theme; interface scale (Auto or 80–150 %); what closing the window does — ask, minimize to the notification area or exit the app; automatic update checks and one-click updates, What's New, readiness diagnostics that show what the app needs and what to do if something is missing, logs, export and import of settings, PowerShell and Windows Terminal updates, settings reset.

**Start with Windows.** The app can start when you sign in; by default only its icon appears in the notification area.

**Minimize to the notification area.** Closing the window asks **Minimize to the notification area?** with **Minimize** and **Exit** buttons and a **Do not ask again** checkbox. The icon is in the notification area from the start of the app; if closing the window is set to exit the app, the icon is not shown. In the notification area the app keeps running — Energy efficiency modes and manual fan control stay on; click the icon to open the window, right-click for **Open System Management**, the **Energy efficiency** switch, the processor modes (**Quiet**, **Eco**, **Balanced**, **Max**, **Auto**; the active one is marked) and **Exit**. If a cleanup, a data transfer or an uninstall is running, the app offers to wait for it or to interrupt it before it closes.

---

## 🔒 Security and updates

- **Signed updates.** The app verifies every update with the developer's signature (ECDSA P-256) and every file by size and SHA-256. A forged, damaged or outdated update is rejected.
- **One-click updates.** The app checks for updates at every start and once a day while it is running. When a new version is out, it asks **Install System Management X?** (if the window is minimized to the notification area, a notification appears at the app icon first); choose **Update**, and it does the rest by itself: downloads, verifies, installs and restarts — for both the installed and the portable version. A portable copy updates in place — the same file under the same name — so your shortcuts keep working; a progress bar shows how far the update is. A running folder transfer or cleanup is never cut short: the restart waits for it.
- **Nothing without asking.** The app checks for updates, but downloads and installs one only after you choose **Update**.
- **No vulnerable drivers.** The old WinRing0 driver has been removed completely. Full access to motherboard sensors uses the optional, Microsoft-signed [PawnIO](https://pawnio.eu/) driver; without it the app still works and honestly shows which sensors are unavailable instead of false zeros.
- **Protection against mistakes.** System folders are protected from changes, risky actions need a separate confirmation, and most changes can be undone in **Recovery**.

---

## 📥 Installation

| | Installer | Portable |
|---|---|---|
| File | `System-Management-Setup-<version>.exe` | `System-Management-Portable-<version>.exe` |
| Setup | Installs into your user profile; desktop shortcut optional | None — a single file you can even carry on a USB stick |
| Updates | One click: the app downloads, installs and restarts itself | One click: the app replaces its own file in place (same name — shortcuts keep working) and restarts |
| First start | Normal | Slower: the app unpacks itself (~1 GB) into `%LOCALAPPDATA%`, after that it starts right away |
| Uninstalling | Windows **Settings → Apps**. The app's scheduled tasks are deleted and the original processor settings are restored; the app settings are kept | See [How do I remove the portable version?](#-faq) |

> [!NOTE]
> The files are not signed with a publisher certificate yet, so Windows may show "Unknown publisher".
> Click **More info → Run anyway**. The SHA-256 checksum of every file is listed on its release page.

## 🤝 Feedback

- **Questions and ideas** — [Discussions](https://github.com/KykMbawrk/system-management-releases/discussions).
- **Something does not work** — [open an issue](https://github.com/KykMbawrk/system-management-releases/issues/new/choose); the form asks for the app version, edition and Windows version.
- **A security problem** — report it privately, see the [security policy](SECURITY.md).
- **Third-party components and their licenses** — [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## 💻 Requirements

- Windows 10 or Windows 11, 64-bit
- Administrator rights — the app asks for them at startup (system maintenance needs them)
- About 1 GB of free space for the portable version
- Optional: [PawnIO](https://pawnio.eu/) for motherboard sensors and fans

## ❓ FAQ

<details>
<summary><b>Why does the app ask for administrator rights?</b></summary>

Cleaning system folders and managing services, startup, power and fans require administrator rights — Windows doesn't allow these actions otherwise.
</details>

<details>
<summary><b>Motherboard sensors or fans show as unavailable</b></summary>

Direct access to the motherboard controller needs the PawnIO driver. It's optional: the app neither installs nor removes it. Install PawnIO from its official website and restart the app.
</details>

<details>
<summary><b>How do I update the portable version?</b></summary>

Since version 1.0.3 it updates itself: when the app finds a new version, it asks **Install System Management X?** — choose **Update**, and it downloads the new version, verifies it, replaces its own file in place — the same file under the same name, so your shortcuts keep working — and restarts. To check right away: **Settings → App Update → Check for Updates**.

Version 1.0.2 and earlier: **Check for Updates**, then **Download** — the new file is saved to your **Downloads** folder; close the app and replace the old file with it, or simply run the new one.
</details>

<details>
<summary><b>How do I remove the portable version?</b></summary>

First undo what the app keeps in Windows: turn off the cleanup schedules in **Schedule**, turn off **Start System Management when signing in to Windows** in **Settings**, and turn off the **Energy efficiency** section — that restores the original processor settings. Then exit the app and delete its file and the `%LOCALAPPDATA%\SystemManagementPortableRuntime` folder with the unpacked files.
</details>

<details>
<summary><b>Which languages does the app support?</b></summary>

English and Russian. You can switch the language in **Settings**.
</details>

<details>
<summary><b>Where is the source code?</b></summary>

The source code is closed. This repository only publishes ready-made builds and signed update manifests.
</details>
