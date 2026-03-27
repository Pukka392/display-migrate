# DisplayMigrate 🖥️

A lightweight Windows utility designed to instantly move all open windows between monitors with different resolutions and aspect ratios. 

Perfect for setups with mismatched high-resolution displays (e.g., **3840x1600** and **3840x2160**).

## Features

- **Window Migration:** Moves Windows from one monitor to another, allowing you to turn off a monitor without having to manually rearrange windows first.
- **System Tray Integration:** Runs silently in the background with a color-coded icon (Blue for Primary, Orange for Secondary).
- **Single Instance Lock:** Prevents multiple copies from running and clashing over hotkeys.

## Installation

1. Download `DisplayMigrate.exe` from the [Releases](https://github.com/Pukka392/display-migrate/releases) page.
2. Move the `.exe` to a permanent folder on your PC.

## Auto-Start 🚀

To have the app start automatically with Administrator privileges (required to move all windows) without a UAC prompt on every login:

1. Open **Task Scheduler** and click **Create Task**.
2. Under the **General** tab:
   - Name it `DisplayMigrate`.
   - Check **Run with highest privileges**.
3. Under the **Triggers** tab:
   - Click **New** and set "Begin the task" to **At log on**.
4. Under the **Actions** tab:
   - Click **New**, select **Start a program**, and browse to your `DisplayMigrate.exe`.
5. Under the **Settings** tab:
   - Uncheck "Stop the task if it runs longer than...".
6. Click **OK**.

## Usage

- **Hotkeys:** Press `Ctrl + Alt + M` to migrate all visible windows to the other monitor.
- **Tray Icon:** - **Blue Icon (1):** Windows are on the Primary monitor.
  - **Orange Icon (2):** Windows have been migrated to the Secondary monitor.
  - **Right-Click:** Manual migration or Exit.

## Development & Build

If you want to modify the script (requires python):

1. Clone the repo: `git clone https://github.com/Pukka392/display-migrate.git`
2. Create a venv and install dependencies:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install pystray Pillow pywin32 keyboard pyinstaller

# Disclaimer

I vibe-coded this for my specific use case.  I make no warranties as to the performance or security of this software, nor do I make any commitments to maintain it beyond my own needs.