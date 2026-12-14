<p align="center">
  <img src="Icon/icon.png" alt="AnyPS5 GUI logo" width="128">
</p>

<h1 align="center">AnyPS5 GUI</h1>

<p align="center">
  <strong>Dump → Convert → Play on PC</strong><br>
  <br>
  Every <a href="https://github.com/boykopovar/AnyPS5">AnyPS5</a> option, one window away.<br>
  Unwrap, convert (relink) and launch your own PS5 game dumps on PC:<br>
  simple enough for beginners, flexible enough for power users.
</p>

<p align="center">
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/releases/latest"><img src="https://img.shields.io/github/v/release/Lenny4250gh/AnyPS5-GUI?style=flat&label=LATEST%20VERSION&labelColor=20242B&color=1687F8&logo=github&logoColor=white" alt="Latest release"></a>
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/releases"><img src="https://img.shields.io/github/downloads/Lenny4250gh/AnyPS5-GUI/total?style=flat&label=DOWNLOADS&labelColor=20242B&color=16A36A&logo=github&logoColor=white" alt="Downloads"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/LICENSE-GPL--2.0--ONLY-64748B?style=flat&labelColor=20242B&logo=opensourceinitiative&logoColor=white" alt="GPL-2.0-only license"></a>
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lenny4250gh/AnyPS5-GUI/build.yml?style=flat&label=BUILD&labelColor=20242B&logo=githubactions&logoColor=white" alt="Build status"></a>
</p>

<p align="center">
  <a href="#download">Download</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-is-this-for">About</a> ·
  <a href="#who-is-it-for">Who is it for</a> ·
  <a href="#highlights">Highlights</a> ·
</p>

<p align="center">
  <a href="#feature-guide">Feature guide</a> ·
  <a href="#installation--requirements">Installation</a> ·
  <a href="#advanced-forks-and-custom-builds">Advanced</a> ·
  <a href="#build-from-source">Build</a> ·
  <a href="#support">Support</a> ·
  <a href="#about-this-projects-development">Development</a>
</p>

> [!WARNING]
> **Unofficial.** Not affiliated with Sony or with the AnyPS5 project. This tool contains **no games, no firmware, no keys and no decryption**. Use it only on software you legitimately own (your own dumps or homebrew).

> [!NOTE]
> **Built with AI assistance.**  
> Most of the code was written with the help of AI tools ("vibe coding"). I test everything as thoroughly as I can (on Windows), but bugs are still possible. Please report them with the **Report or suggest** button or open an [issue](https://github.com/Lenny4250gh/AnyPS5-GUI/issues).

---

## Download

<p align="center">
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/releases/latest/download/AnyPS5_GUI-windows.exe"><img src="https://img.shields.io/badge/WINDOWS-DOWNLOAD%20.EXE-20242B?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iIzAwQTRFRiIgZD0iTTEgNC4yIDEwLjUgMi45djguNkgxem0xMC43LTEuNUwyMyAxdjEwLjVIMTEuN3pNMSAxMi44aDkuNXY4LjZMMSAyMC4xem0xMC43IDBIMjN2MTAuNWwtMTEuMy0xLjZ6Ii8%2BPC9zdmc%2B" alt="Download for Windows"></a>&nbsp;&nbsp;
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/releases/latest/download/AnyPS5_GUI-linux"><img src="https://img.shields.io/badge/LINUX-DOWNLOAD%20BINARY-20242B?style=for-the-badge&logo=linux&logoColor=FCC624" alt="Download for Linux"></a>&nbsp;&nbsp;
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/releases/latest/download/AnyPS5_GUI-macos.zip"><img src="https://img.shields.io/badge/macOS-DOWNLOAD%20.ZIP-20242B?style=for-the-badge&logo=apple&logoColor=FFFFFF" alt="Download for macOS"></a>
</p>

<p align="center">
  <strong>Choose your operating system on the latest release page.</strong><br>
  Ready-to-run builds are provided for Windows, Linux and macOS. You don't need to install Python or compile the app.
</p>

| Operating system | What to download | After downloading |
|:--|:--|:--|
| **Windows** | The Windows executable (`.exe`) | Run the downloaded file. Windows may show a SmartScreen warning because the app is not code-signed. |
| **Linux** | `AnyPS5_GUI-linux` | Make it executable with `chmod +x AnyPS5_GUI-linux`, then run it. |
| **macOS** | The macOS archive (`.zip`) | Extract it and open the app. The first launch may require right-click → **Open** because it is not signed. |

<p align="center">
  <a href="https://github.com/Lenny4250gh/AnyPS5-GUI/releases"><strong>Browse all versions and release notes →</strong></a>
</p>

> [!TIP]
> The release page contains the detailed changelog for each version. This README is the stable guide to downloading, installing and using AnyPS5 GUI.

Need checksums, folders or portable mode? See [Installation & requirements](#installation--requirements).

---

## Table of contents

| Section | What you will find |
|:--|:--|
| [Download](#download) | Builds for Windows, Linux and macOS |
| [Quick start](#quick-start) | From dump to launch, starting from the Library |
| [What is this for?](#what-is-this-for) | What the GUI does and the typical flow |
| [Who is it for?](#who-is-it-for) | Beginners and experienced users |
| [Highlights](#highlights) | The best features at a glance |
| [Feature guide](#feature-guide) | Every page and setting, in detail |
| [Where the tools come from](#where-the-tools-come-from) | Local files, GitHub release or build from source |
| [Installation & requirements](#installation--requirements) | Verifying, folders, portable mode, upgrading, warnings |
| [Advanced: forks and custom builds](#advanced-forks-and-custom-builds) | Use any repository, branch or tag |
| [Build from source](#build-from-source) | Run or package the GUI yourself |
| [Support](#support) | Where to ask for help |
| [About this project's development](#about-this-projects-development) | How the app was made (AI-assisted) |
| [License, credits, disclaimer](#license) | Legal information |

---

## Quick start

1. **Open the app.** You land on **Library** (your games in one place).
2. **Add folders** once via **Folders…**: the folder with your PS5 dumps, and (optionally) where converted packages live. The default output folder is always included.
3. **Check the requirements** on the **Convert** tab if tools are missing. The app can download them for you. On the first run it already picks the system, `--to-intel` and `--to-rosetta` options that fit your computer.
4. **Convert a dump** from the Library (**Convert** / **Add to queue** / **Queue all**), or open the **Convert** tab for a single game step by step (folder or `.zip` / `.rar`). Run **Unwrap** if needed, then **Relink**. The result is a `<GAME>-<system>` package in your output folder.
5. **Launch** from the Library when the game shows as converted, or use **By path** only if the package is not listed yet.

The **Queue** button (top bar, with a badge showing how many games wait) opens a side panel for batch conversion from any tab. Adding a game from the Library opens it automatically.

Settings (runtime, input, appearance) can be changed at any time from their tabs.

Want to use a fork, or a different branch or tag? See [Advanced: forks and custom builds](https://github.com/Lenny4250gh/AnyPS5-GUI#advanced-forks-and-custom-builds).

---

## What is this for?

[AnyPS5](https://github.com/boykopovar/AnyPS5) is a command-line project that takes a **PS5 game dump you own** and turns it into a program that runs natively on a PC (Windows, Linux or macOS). It does this in a few separate steps, each with its own tool and its own options: unwrapping the executables, converting (relinking) them against replacement system libraries, and launching the result with the right environment variables.

**AnyPS5 GUI** brings all of those steps, and **all of their parameters**, into a normal window. Nothing is limited to a "basic mode": every relinker option, every runtime variable and every input setting is available, and an *Extra arguments* field lets you pass options that are newer than the GUI itself.

| | |
|:--|:--|
| **All of AnyPS5, not just the basics** | Every relinker option, runtime variable and input setting is available in the interface. Nothing is hidden behind a simplified view. |
| **No command line required** | You pick a folder, press a button, read the log. |
| **Everything in one place** | The tools (relinker, system libs, `unwrap_self.py`) are downloaded or built for you, kept up to date and checked before every run. |
| **Safe defaults, explained options** | Every relinker option has a short description and is automatically disabled when it does not fit the selected target (e.g. Windows-only flags). |
| **Less work than the terminal** | Saved settings, shortcuts, one-click tool updates and shareable setup files replace the usual pile of commands, scripts and environment variables. |
| **From dump to launch** | After converting, the same app launches the game, creates a shortcut and edits the controller mapping. |

### Who is it for?

AnyPS5 GUI is built for two kinds of users, and works for both without compromise.

| | |
|:--|:--|
| **If you do not use the command line** | Pick a folder, press a button, read the log. The app checks your PC, downloads the tools, picks sensible defaults for your system and explains every option in plain words, so you can go from dump to launch without writing a single command. |
| **If you do** | You keep full control and save time. All the relinker options and runtime variables are in one place, with the ones that do not fit the target disabled for you. There are no flags to remember and no long commands to retype: save a setup and reuse it, share it as a file, switch between the official repository, a fork, a branch or an older tag in a few clicks, pass anything the GUI does not know yet through *Extra arguments*, and export a ready-to-post bug report. See [Advanced: forks and custom builds](#advanced-forks-and-custom-builds). |

### The typical flow

```
game dump (folder / .zip / .rar)
        │  Unwrap   (SELF/fSELF → ELF, with backup)
        ▼
   Relink  ──►  <GAME>-<system>/   (app0 + libs + executable)
        │
        ▼
   Launch / shortcut   (runtime settings + input mapping)
```

> [!NOTE]
> The GUI does **not** do the conversion itself: it drives the official AnyPS5 tools and shows what they do.

---

## Highlights

What you get besides "a window instead of a command line":

### Control

- **Every option, in one place.** All relinker options, runtime variables and input settings are exposed, each with a short explanation, and disabled automatically when they do not fit the selected target. Options newer than the GUI can be passed through *Extra arguments*; debug variables without a dedicated control are available from the environment catalog and a free-form editor.
- **Interactive input editor.** Click a button on the controller, press a key, mouse button or wheel direction, done. Alternate inputs, stick deadzones, mouse-as-stick (sensitivity, curve, smoothing, decay), and the new Stick modifier/scale are all in the same screen. Prefer text? Edit `anyps5-input.ini` directly, with a validity check.
- **Runtime settings and shortcuts.** GPU, language, present mode, fonts, upscale/FSR, FPS limit, host volume, controller identify/port status, date/time format, save free-space policy, URL and PSN dialog policies, tracing and more — passed to the game as environment variables, or saved in a shortcut. A variable is only set when you change it from the default.
- **Share your settings as a file.** Export any section (conversion, runtime, input) as a small file and import someone else's. Handy to help a friend, or to post a working setup for a game.

### Tools and repositories

- **Use any repository, not only the official one.** Point the GUI at a fork, a branch or an older tag and it downloads that release or builds it from source. Each repository gets its own folder, so testing a fork never mixes files with the official one. See [Advanced: forks and custom builds](#advanced-forks-and-custom-builds).
- **Tools handled for you.** Relinker, system libs and `unwrap_self.py` are downloaded (checked with SHA-256) or built, and kept up to date.
- **Self-updating.** The app checks this repository's latest release and can replace itself and restart.
- **Asks before rebuilding.** When the repository has new commits and you already have a build, a popup shows the changes (commit titles and a link to GitHub) and lets you update and rebuild or keep your build.
- **Smarter, clearer builds.** Nothing is downloaded or built when the remote commit is the one you already have; builds show a progress bar with elapsed and remaining time, the conversion itself shows one real overall percentage (module being converted, elapsed and estimated remaining time), use Ninja and a compiler cache (ccache/sccache) when installed, and clone with parallel jobs.

### Safety and diagnostics

- **Safe unwrap.** Original files are backed up, with a *Restore backup* button.
- **Checks your computer.** The requirements list also tells you if your CPU (AVX2 and the other extensions AnyPS5 needs, Intel/AMD/Apple silicon), your GPU (Vulkan, software renderers, several GPUs) or, on Windows, your memory and page file are likely to cause trouble.
- **One-click test report.** *Export report…* saves a file with your system info, runtime variables, exit code, an automatic reading of the log and the full log, ready to attach to a Discord message or a GitHub issue.
- **Report or suggest.** A button in the top bar opens the GitHub issues of this project with your app version and system already filled in.

### Comfort

- **Library first.** Games, conversion and launch live in one home tab; the conversion queue is a side panel from any page. **Convert** is the manual / batch tool and **By path** is only for converted folders that are not in the Library; short hints and a `1 · Game → 2 · Mode → 3 · Convert` strip explain each page.
- **Always within reach.** When you scroll down, the top bar condenses into a floating pill (version, **Queue** with its badge, **Report**, **Settings**) and a round **Back to top** button appears at the bottom right. While something is running, a red **Stop** button appears in the top bar on every page (it is also in the log bar), so you can cancel a download, build, conversion or the queue without going back to the page that started it.
- **Visible feedback.** Launching a game, creating a shortcut or starting a conversion scrolls to the log with a short highlight; Starting a conversion from the Library keeps you on the Library and shows the log in place. The log follows new lines only while you are at the bottom: scroll up to read and a **↓ N new lines** button brings you back. Library buttons and status texts cross-fade when a game's actions change. All animations respect your system's reduced-motion setting.
- **Sound effects.** Short clicks and chimes, made by the app, with a volume slider (you can turn them off).

---

## Feature guide

Everything the app can do, organized by page.

| Page | Jump to |
|:--|:--|
| Library (home) | [Library](#library) · [Game data & screenshots](#converted-game-data-and-screenshots) |
| Convert | [Convert](#convert-a-game) · [Patches & fixed-base](#conversion-patches-and-fixed-base-options) · [Queue](#conversion-queue) |
| By path | [By path](#by-path) |
| Settings | [Settings](#settings) · [Runtime diagnostics & overlay](#runtime-diagnostics-and-overlay) |
| Input | [Input](#input) |
| Reports | [Test report](#test-report) |
| Updates | [Updates](#updates) |
| Look & integration | [Appearance](#appearance) · [Discord Rich Presence](#discord-rich-presence) |

### Convert a game

#### Steps

| Feature | Description |
|:--|:--|
| **Unwrap** | Already-decrypted SELF/fSELF → ELF, using the official `unwrap_self.py` (the original files are backed up, with a *Restore backup* button). |
| **Relink** | Builds the `<GAME>-<system>` package (app0 + libs + executable) for Windows, Linux or macOS. |
| **Output folder** | Converted games go to the output folder you choose in the settings. When it is empty, the default is a `Converted games` folder next to the program, created automatically. |
| **Conversion queue** | Opened from the **Queue** button in the top bar (side panel, available on every tab). Add several games from the Library or Convert, then convert or unwrap them one after the other with the Convert settings or with settings set for a single game. One confirmation at the start; a failed game does not stop the queue. *Pause* holds after the current game; *Stop* cancels the rest. See [Conversion queue](#conversion-queue). |
| **Game archives** | The game can be a folder or a `.zip` / `.rar` (`.rar` needs 7-Zip installed). Archives that sit in a **dump folder** of the Library are listed there like folder dumps; only the icon/artwork (`icon0` / `pic0`) is extracted on demand into a temporary cache cleared when the app closes. |
| **First-run defaults** | Without a config file, the system is set to your own, `--to-intel` is on for Intel CPUs and `--to-rosetta` is on for Apple silicon. |
| **Rosetta** | The *Apple silicon via Rosetta (--to-rosetta)* option sits under the system choice and is hidden when the Windows system is selected. |
| **Intel Mac without AVX2** | The *Intel Mac with AVX but no AVX2 (--to-avx)* option sits right below it. It only works with the macOS system and cannot be combined with Rosetta. The CPU line of the requirements check tells you when your Mac needs it. |
| **Tools source** | Choose where the relinker, libs and `unwrap_self.py` come from (see [Where the tools come from](#where-the-tools-come-from)). |

#### Options and arguments

| Feature | Description |
|:--|:--|
| **Options** | All relinker options, each marked with the systems it applies to. Options that do not fit the selected target are disabled automatically, and so are the ones the relinker you use does not list in `relinker --help` (a fork or an older build), marked *Not in this relinker*. Includes **`--function-symbol-roots`** (export validation / Windows–macOS code analysis) and Linux **`--omit-unavailable-dependencies`** (omit unused deps not on `--rpath`; use only when every system library is already on the run path). |
| **Extra arguments** | A free-text field to pass options of newer relinker versions that the GUI does not know yet (split like a shell command line). An option already set by the GUI is refused. |
| **Relinker version** | The *Relinker version* button runs `relinker --version`. After each conversion the version used, the source (release tag or commit), the repository and the target are saved in `conversion_info.json` inside the package (useful for support). |
| **Audit** | Runs `import_audit.py` (if present) after the relink and logs a one-line summary: how many imports are implemented, stubbed (load but throw when called) or absent (the game will not load), plus the first absent names. |

#### Requirements check

Shows what is missing before you start, and downloads the tools for you when needed. It also checks:

| Check | What it looks at |
|:--|:--|
| **CPU** | x86-64 with AVX2, FMA, F16C, BMI1/2, LZCNT and MOVBE. Apple silicon is reported (use the macOS system with `--to-rosetta`) and Intel CPUs are reminded to turn on `--to-intel`. |
| **GPU** | Detected through Vulkan. Warns about software renderers (very slow), a missing Vulkan loader on Linux, several GPUs (choose one with `ANYPS5_GPU`) or an `ANYPS5_GPU` value that matches nothing. |
| **Memory (Windows)** | Free commit (RAM + page file) against the direct memory a title can commit. |
| **NVIDIA driver** | Reads the driver version and warns about versions known to crash (currently 610.47, crash in `nvgpucomp64.dll`). |
| **`/dev/udmabuf` (Linux)** | Tells you if it is missing or not accessible and how to fix it (only needed with Mesa drivers, not with the proprietary NVIDIA driver). |

<p align="center">
  <img src="docs/screenshots/1.png" alt="Convert Page"><br>
  <img src="docs/screenshots/2.png" alt="Convert Page 2">
</p>

### Conversion queue

<a id="conversion-queue"></a>

The conversion queue is a **side panel** that slides in from the right, like a browser's download manager. It is opened from the **Queue** button in the top bar (the badge shows how many games are in it) and is available from every tab. **Esc** or a click outside closes it.

<p align="center">
  <img src="docs/screenshots/queue-screenshot.png" alt="Conversion queue panel">
</p>

| Feature | Description |
|:--|:--|
| **Add games** | From the Library (**Add to queue**, **Queue all**, or **Convert**), or from the panel's **Add games** section: **Current game** (the one selected in Convert), **Folder…** (a game folder, or a folder with several games) and **Archives…** (`.zip` / `.rar`). Adding from the Library opens the panel automatically. |
| **Run** | **Convert queue** (or **Unwrap queue**) processes the items one after the other with the Convert settings (or the game's own settings). One confirmation at the start (none when you start a single game with **Convert** from the Library). The panel closes by itself and the log slides into view. |
| **Live progress** | While the queue runs, the panel footer shows a progress bar with *Working on <game> · N%* that updates in real time. |
| **Icons** | Each row shows the game icon (grayscale while pending, full colour when finished). |
| **Settings per game** | The **Conversion settings** button on each row opens a pop-up with the options of that game only: mode (Convert / Unwrap only), system, automatic unwrap, Intel, Rosetta, keep the original game and extra arguments. What you do not change follows the Convert page. A *custom* tag marks the games that differ; **Use Convert page settings** resets them. Output folder and the other options stay global. A queue can mix conversions and unwraps (the main button then reads *Run queue*). |
| **.pkg / .fpkg** | **What about .pkg / .fpkg?** explains why these packages are not archives and cannot be queued directly, and points to the external tool pkg-to-anyps5. |
| **Pause / Resume** | **Pause** lets the current game finish, then holds the queue before the next one. **Resume** continues with the remaining (and any newly added) games. The progress label shows *Paused · next: …* while waiting. |
| **Stop / Remove / Clear** | **Stop** cancels the rest immediately. **Remove** and **Clear** are blocked while a game is actively converting; while the queue is **paused** you can still remove pending items, clear non-running ones, or add more games. A failed game does not stop the others. |

### Conversion patches and fixed-base options

- **`--patches`** accepts a patch file. If no explicit file is supplied, the relinker may use `relinker-patches.toml` next to `eboot.bin` when present.
- **Verify patches** checks the selected patch file against the selected unwrapped game executable without writing changes.
- **`--no-patches`** explicitly disables patches and conflicts with `--patches`.
- **`--linux-fixed-base`** and **`--macos-fixed-base`** are now exposed for their respective targets, alongside the existing Windows fixed-base option. Values are validated for address format, alignment and target compatibility; Linux fixed-base also conflicts with `--lazy-binding`.
- **`--function-symbol-roots`** treats defined function symbols as code entry points instead of trusting `st_size` ranges (export validation and Windows/macOS analysis).
- **`--omit-unavailable-dependencies`** (Linux only) omits bundled-module dependencies that no converted module provides and that are not on `--rpath`. Prefer this only when the run path already holds every needed system library.

### By path

Use this tab when you need to open a converted package that is **not** listed in the Library. Prefer the Library when the game is already registered. If the path is empty, the app tries the configured output folder using the game's name.


- **Compatibility** opens the AnyPS5 [Game bring-up](https://github.com/boykopovar/AnyPS5/discussions/categories/game-bring-up) discussions in your browser, searching the Title ID of the selected converted game.
- **Launch** a converted game with your current settings, or **create a shortcut** that starts it with the right variables. The shortcut is named after the real game title read from the game's `param.json` (e.g. *Dreaming Sarah* instead of `PPSA02929`); if the title can't be read, the folder name is used.
- **Browse PC game…** opens the folder picker directly in your output folder, where your converted games are.
- **Exit code explained:** when the game ends, the log shows its exit code in plain words (missing library, segmentation fault, access violation, timeout…).
- **Check before start:** before launching, the app checks the package (executable, `app0`, `sce_sys/param.json`, `.prx` files in `libs/` that are not Windows libraries on Windows (original PS5 modules, or the libs of another system; the AnyPS5 Windows libs are DLLs named `.prx` and are accepted)) and shows a plain message instead of a cryptic start-up error. On Linux/macOS it restores the execute permission lost after a zip or a download.
- **Launch protection (Windows):** if the MinGW runtime DLLs are missing from `libs/`, the game is not started and you get a clear message instead of error 126 on every library.

<p align="center">
  <img src="docs/screenshots/3.png" alt="Play Page">
</p>

### Library

The **Library** is the home screen: one place for your dumps and converted packages.

- **Dumps and converted games in one list.** One row (or card) per Title ID: a dump and its converted package are matched by Title ID (without one, by folder name). Add the folder with your dumps and the folder with your converted games from **Folders…**; the output folder is always included. Only those folders and their direct sub-folders are read: the whole disk is never scanned.
- **Toolbar.** One compact bar: **Folders**, refresh and grid/table icons, the filters **All · n** | **Done · n** | **Pending · n** (a sliding segment) and **Queue all**, shown only when there are dumps without a package. The search box sits next to the title. When the Library is empty or a filter shows nothing, the page offers direct actions (add folders, convert a game, open Queue, show all).
- **Table view:** columns scroll horizontally; the **Actions** column stays fixed on the right so Launch / Convert / queue controls remain visible. Long names and paths are cut with an ellipsis and stay inside their column. In grid view the buttons fill the width of each card.
- **Columns:** icon (`icon0.png`, or a default icon), name, serial (Title ID), game version, size (calculated in the background and cached; **Refresh** recalculates it), state (dump only / needs unwrap / converted), path, *Converted with* (from `conversion_info.json`), status (from the last `anyps5-report.json`) and your own comment. Click a column to sort; filter All / Done / Pending; search by name or serial; switch between grid view (the default) and table view. Drag the edge of a column header to resize it (double-click a handle to reset all columns); the widths are remembered, and so is the choice between table and grid view. Changing the filter, the view or the sorting animates the rows.
- **Converted games:** **Launch**, **Shortcut**, **Folders…** (package, `_sd`, `_sd_mem`, `_trophy`, screenshots, save backups, trophy reset) and **Settings…** (language, present mode, fullscreen, overlay, GPU, upscale, FPS limit, extra variables for that game only; the shortcut uses them too). If a game has packages for more than one system, a button switches between them.
- **Live states:** while the app works on a game, its Status shows what is happening right now instead of the last run: *In conversion queue* / *In unwrap queue*, *Converting…*, *Unwrapping…*, *Previewing conversion…*, *Restoring backup…*, *Launching…*, *Deleting PS5 dump…* and *Deleting converted game…*. A busy game cannot be launched, converted, queued or deleted until it finishes, and the Library is read again by itself when a conversion ends.
- **Dumps not converted yet:** with an empty [conversion queue](#conversion-queue), **Convert** starts the conversion right away (you confirm once, unless it is the only game; in grid view a small queue icon sits next to it) and **Add to queue** adds the game and opens the panel. As soon as the queue has games, **Add to queue** becomes the main action and turns into **Remove from queue** for games already in it. **Queue all** queues every dump without a package.
- **Delete:** **More…** has **Delete PS5 dump…** and **Delete converted game…** (red buttons, kept apart from the main actions), each with an "Are you sure?" window; the folder is deleted for good, not sent to the recycle bin. The Library folders themselves and a running game are protected. When a converted game is deleted, the shortcut the app made for it is deleted too (only if it really points to that package).
- **Move:** **More…** also has **Move PS5 dump…** and **Move converted game…**. Pick a destination folder (a folder, not a whole drive): on the same drive the move is instant; on another drive the game is copied, checked (file count and size) and only then the original is deleted. If anything goes wrong the partial copy is removed and the original stays untouched. The destination is added to the Library, and the per-game settings, saved size and comment follow the game; the shortcut of a converted game is rebuilt for the new location. A running game or an operation in progress blocks the move.
- **Duplicates:** a warning appears when the same Title ID is found twice (two dumps, or two packages for the same system).

<p align="center">
  <img src="docs/screenshots/libraryscreenshot.png" alt="Library (grid view)">
</p>

### Converted game data and screenshots

- **Converted package path.** The **By path** view has a separate path for the converted PC game package, independent from the PS5 source path used for conversion. Launch and shortcut creation use the selected converted package; when no path is selected, the app attempts the configured output folder (`Converted games` by default).
- **Game folders (saves, trophies and media)** lets you open `_sd`, `_sd_mem`, `_trophy`, the screenshots folder, the promotional artwork (`pic0`) and the menu theme audio (`snd0.at9`). **View trophies…** shows names, descriptions and icons. Save-data folders can be backed up as ZIP files; trophy data can be reset after a confirmation prompt.
- **Trophies:** after a run, the app counts the unlocked trophies in `_trophy` (PS5 and PS4 formats) and warns about damaged files, because the game stops when it reads one. **Trophies…** opens a viewer with names, descriptions, grades and icons from `sce_sys/trophy2/trophyNN.ucp`, marked unlocked/locked from `_trophy`.
- **Screenshots:** the runtime `ANYPS5_SCREENSHOTS` setting accepts an absolute folder. When empty, screenshots go to `anyps5-screenshots/` next to the game executable. The **Screenshot gallery** in the By path view shows the latest ones (click to open) and has a button for the folder; the folder may not exist until the first F12 screenshot.
- **Shader cache:** Runtime settings show the effective AnyPS5 shader-cache path and current size, allow a custom absolute path through `ANYPS5_SHADER_CACHE_DIR`, and provide a clear-cache action. Clearing removes the AnyPS5 cache at that configured path, not the graphics driver's cache. `ANYPS5_NO_SHADER_CACHE` disables the on-disk cache; shaders may need to be rebuilt on later runs.

### Settings

- **Sections:** Game and modules, Conversion, Source build, Runtime, Input, Appearance, Storage.
- **Runtime settings:** Language, GPU, present mode, fonts, video (upscale/FSR, FPS limit, video-out size hints), audio (host volume, mute on focus loss), controller (identify pulse, port 0 presence, status panel), locale (date/time format), system (save free space, open URLs, PSN dialogs), startup/debug (stall prompt, autorun no-pause, run report, net disconnected), tracing and more — all passed to the game as environment variables.
- **`ANYPS5_GPU`** suggests the GPUs detected on your computer.
- **Advanced environment variables:** a collapsible catalog of documented `ANYPS5_*` / `APS5_*` names (searchable) plus a free-form `NAME=value` editor for debug switches that have no dedicated control. These can make titles unstable or slower; leave them empty unless you need them.
- **Storage:** see where the app keeps its tools, builds, backups and `config.ini`, and move everything to another folder with one click.
- **Export:** any section of the settings can be exported as a shareable file.

<p align="center">
  <img src="docs/screenshots/7.png" alt="Runtime settings">
</p>

### Runtime diagnostics and overlay

- **Performance overlay:** can be enabled from the first frame and positioned in any corner. In-game **F10** toggles its visibility.
- **Runtime settings** (a variable is set only when you change it from the default):

  | Setting | Variable | Notes |
  |:--|:--|:--|
  | Upscale | `ANYPS5_UPSCALE` | empty = bilinear; `fsr` = FSR 1 when the window is larger than the buffer |
  | FSR sharpness | `ANYPS5_FSR_SHARPNESS` | 0.0–2.0; only applied with `UPSCALE=fsr` |
  | FPS limit | `ANYPS5_FPS_LIMIT` | 0 = no limit, or 0.5–1000000 |
  | Video-out max size | `ANYPS5_VIDEO_OUT_MAX_WIDTH` / `_HEIGHT` | Host display hints for unknown output modes |
  | Host volume | `ANYPS5_VOLUME` | 0–100; empty = not set |
  | Mute on focus loss | `ANYPS5_MUTE_ON_FOCUS_LOSS=1` | Mute host audio while the window is unfocused |
  | Pad identify | `ANYPS5_PAD_IDENTIFY` | `off` / `connect` / `always` |
  | Port 0 presence | `ANYPS5_PAD_PORT0_STATE` | `default` / `controller` |
  | Pad status panel | `ANYPS5_PAD_STATUS=1` | Show panel on connect / battery class change (F9 still works) |
  | Date / time format | `ANYPS5_DATE_FORMAT` / `ANYPS5_TIME_FORMAT` | `0` / `1` / `2` / `auto` (time: `0` / `1` / `auto`) |
  | Save free space | `ANYPS5_FREE_SPACE` | `fixed` / `host` |
  | Open URLs | `ANYPS5_OPEN_URLS` | `never` / `ask` / `always` |
  | PSN-only dialogs | `ANYPS5_PSN_DIALOGS` | `silent` / `show` |
  | Stall prompt | `ANYPS5_STALL_PROMPT=1` | Needs `APS5_STALL_WATCHDOG_SECS`; Wait/Quit on stall |
  | Autorun no pause | `ANYPS5_AUTORUN_NO_PAUSE=1` | Skip post-autorun exit prompt |
  | Run report JSON | `APS5_REPORT` | `0` / `1` for `anyps5-report.json` (separate from host report) |
  | Report no network | `APS5_NET_DISCONNECTED=1` | NetCtl / related queries report offline; sockets unchanged |
  | Controller vibration | `ANYPS5_RUMBLE` | 0–100 % |
  | Controller speaker gain | `APS5_PAD_SPEAKER_FALLBACK_DB` | 0 to −60 dB or mute |
  | Log file | `ANYPS5_LOG_FILE` | Absolute path |
  | Host game mode | `APS5_GAME_MODE` | Feral GameMode on Linux, activity on macOS; not used on Windows |
  | Host report | `ANYPS5_HOST_REPORT=1` | OS, CPU, GPU, driver and Vulkan support printed once at start; ON by default and used by *Copy for bug* |

- **PlayGo:** `APS5_PLAYGO_UNLISTED_CHUNKS` can be set to `installed` or `absent` to control how unlisted PlayGo chunks are treated.
- **Test diagnostics (for bug reports)** enables extra profiling/log timestamp variables and, on Windows, crash indirect-memory diagnostics. It can slow the game slightly, so leave it off for performance comparisons.
- **Automatic log interpretation** now calls out host-import memory-budget and texture-cache diagnostics, with notes about the corresponding tuning variables.

### Input

- **Visual controller editor:** click a button, then press a key, mouse button or wheel direction. Alternate inputs supported.
- **Controller button remapping:** on a second controller diagram, click a button and choose which PlayStation button it presses (for example swap Cross and Circle), or turn a button off with `None`. It is saved as `SDLButton:button = Button` lines and checked when you save or import.
- **Stick deadzones and mouse-as-stick settings** (sensitivity, curve, smoothing, decay).
- **Import / export** your settings, or edit `anyps5-input.ini` directly in text view (with validity check).

  <img src="docs/screenshots/4.png" alt="Input mapping">
  <img src="docs/screenshots/5.png" alt="Input deadzones and mouse settings">

### Test report

- **Export report…** (below the log) saves a text file with the points of `GAME_TESTING.md`: GUI build, title ID and content version, CPU, OS, GPU, power source, system, runtime variables, `--to-intel`, how far the game got, exit code and presents per 10 s. It also contains the full log (the title's own `anyps5.log` / `run.log` when present) and an automatic reading of it (software renderer, stalled title, device lost, GPU out of memory, missing permissions). Measured data and the automatic reading are kept apart. Fields the GUI cannot know are left as *(fill in)*. Known errors (NVIDIA driver crash, `/dev/udmabuf`, out of memory, error 126/193, lost execute permission, duplicate output names) are explained with what to do.
- **Copy for bug** copies a short report (versions, host report, last 60 log lines) to paste in a GitHub issue.
- **Debug package…** saves a zip with the bug report, the full report, your settings, the `.registry.json` files and, if there are any, the errors the app handled without showing them (also kept in `hidden-errors.log` in the data folder).
- In both, user name, computer name and home folder are hidden: **check the content before you share it.**
- **Report or suggest** (top bar) opens the GitHub issues of this project: report a bug (a form with your app version and system filled in), suggest something, or see the open issues. You need a GitHub account to post, and nothing else is sent.

### Updates

- **The app itself:** it checks the latest release of this repository and, when a newer one exists, can download it for your system, replace itself and restart.
- **New version of the tools repository:** with *Build from GitHub source*, the app compares the remote commit with the one you built (no download needed). If it is the same, nothing is fetched or built. If it is newer, a popup shows the date, the latest commit titles (read quickly, with a single small request for GitHub repositories and a lightweight commit-only fetch otherwise) and a link to all the changes on GitHub; the same popup is used for the libs; choose *Update and rebuild* or *Keep this build*. *Do not show this message again* saves your choice (see *Ask before updating and rebuilding* in [Advanced](#settings-reference)).

### Appearance

- **Main color** (presets or custom hex) and **animated background** (soft grid, orbs or none). It stops automatically if your system asks for reduced motion.
- **Animations:** option chips zoom softly on hover and press (can be turned off with the bubble-animation setting), collapsible sections open and close smoothly, and the queue panel slides in and out. Everything is disabled when your system asks for reduced motion.
- **Sound effects:** short sounds generated by the app (no audio files) for buttons, tabs, dialogs, success and errors. Turn them off or change the volume in Appearance. They play only while the window has focus.

<p align="center">
  <img src="docs/screenshots/9.png" alt="Appearance settings">
</p>

### Discord Rich Presence

While the app is open and Discord is running on the same computer, your profile shows *In the launcher* with the status *Idle*. During an operation it shows the current phase, with an elapsed-time counter:

| Operation | Shown on Discord |
|:--|:--|
| Conversion / unwrap | *Converting game* or *Unwrapping game*, with the current step (Copying game files, Unwrapping game files, Copying libs, Relinking, Checking imports, Finishing…) |
| Tools download | *Downloading tools* |
| Source build | *Building converter (relinker)* |
| Backup restore | *Restoring backup* (no timer) |
| Game running | *Playing a converted game* |

When the operation ends or is cancelled, the status goes back to *In the launcher*. It never shows which game you play. If Discord is not running, the presence is silently skipped.

The presence includes a *Get AnyPS5 GUI* button (also on the logo) that opens the [Download](#download) section of this README. Discord does not display this button on your own profile, only to other users.

Turn it off with *Disable Discord Rich Presence* in the Appearance settings: it takes effect immediately, no restart needed.

---

## Where the tools come from

The relinker, libs and `unwrap_self.py` are chosen in **Advanced: where the tools come from** (Convert a game page):

| Source | What it does |
|:--|:--|
| **Local files (manual)** | Uses the files you provide. Press **Import files…** and pick `unwrap_self.py`, `relinker-*` and `prx-*.zip` (optionally `nid_patcher`, `anyps5-input.ini`, fonts `.ttf`/`.otf`/`.ttc`, `import_audit.py` and `pad_input.py`): they are copied into the app folder (see [Installation](#installation--requirements)). If a file already exists you are asked whether to replace it. |
| **Release from GitHub repo (auto-update)** | Downloads the latest release (or a tag you choose) of a GitHub repository (**Download now**). The web input mapper (`tools/input-mapper`) is not a release file, so it is downloaded from the source of the same tag the first time you open it. |
| **Build from GitHub source (auto-update)** | Clones the repository and builds it (**Build now**); **Build libs** builds only the PRX libs from the same clone. Needs git, CMake and a C/C++ compiler. |

**Download now**, **Build now** and **Build libs** are disabled while an operation runs; the **Stop** button next to them cancels it. Only the controls that apply to the selected source are shown. By default both GitHub sources point to the official [AnyPS5](https://github.com/boykopovar/AnyPS5) repository, but the repository is just a setting: see [Advanced](#advanced-forks-and-custom-builds).

---

## Installation & requirements

### Install

1. Open the [**Releases**](https://github.com/Lenny4250gh/AnyPS5-GUI/releases/latest) page.
2. Download the file for your system:

   | System | File |
   |:--|:--|
   | Windows | `AnyPS5_GUI-windows.exe` |
   | Linux | `AnyPS5_GUI-linux` (then `chmod +x AnyPS5_GUI-linux`) |
   | macOS | `AnyPS5_GUI-macos.zip` |

3. *(Optional but recommended)* **verify the file**: compare its SHA-256 with the `sha256:` value GitHub shows next to each file on the release page:
   - Windows (PowerShell): `Get-FileHash .\AnyPS5_GUI-windows.exe -Algorithm SHA256`
   - Linux: `sha256sum AnyPS5_GUI-linux`
   - macOS: `shasum -a 256 AnyPS5_GUI-macos.zip`
4. **Run it.** The first time it creates an `AnyPS5_GUI` folder in your user data folder (so it survives updates), where it keeps the downloaded tools (relinker, libs, `unwrap_self.py`), `config.ini`, backups and so on. You can move it from **Settings → Storage**. To keep everything next to the program instead, put an empty file named `portable` next to it.

   | System | Default app folder |
   |:--|:--|
   | Windows | `%APPDATA%\AnyPS5_GUI` (Roaming) |
   | macOS | `~/Library/Application Support/AnyPS5_GUI` |
   | Linux | `~/.local/share/AnyPS5_GUI` |

> [!NOTE]
> All three files are built automatically by GitHub Actions on real Windows, macOS and Linux machines, straight from the source in this repository. You can inspect the [workflow](.github/workflows/build.yml) and the [build runs](https://github.com/Lenny4250gh/AnyPS5-GUI/actions).

### Requirements and warnings

| System | What to know |
|:--|:--|
| **Windows** | Needs the Microsoft Edge WebView2 runtime (already present on up-to-date Windows 10/11). SmartScreen or your antivirus may warn about the file: it is not code-signed, and PyInstaller one-file programs are often flagged as false positives. If you don't trust the binary, read the source and [build it yourself](#build-from-source) (it takes a minute). |
| **macOS** | The app is not signed. Right-click the app → **Open** the first time (or run `xattr -cr AnyPS5_GUI.app`). |
| **Linux** | The downloadable binary bundles its own Qt window backend: nothing to install. It is built on Ubuntu 22.04, so it runs on distributions with glibc 2.35 or newer (Ubuntu 22.04+, Linux Mint 21+, Debian 12+, Fedora 36+...). If you run the app **from source** instead, install the Qt backend with `pip install -r requirements.txt`, or use GTK from your distribution: `sudo apt install python3-gi gir1.2-gtk-3.0 gir1.2-webkit2-4.1` (on older releases the package is `gir1.2-webkit2-4.0`). |

### Release notes and version history

For the full notes of a specific version, open that version on the [GitHub Releases page](https://github.com/Lenny4250gh/AnyPS5-GUI/releases). This keeps long change lists on the release page instead of making the README harder to scan. Use this README for the current download, installation steps, requirements and documentation.

### Upgrading from an older version

The first versions kept a `Utilities/` folder next to the program. On startup the app moves it automatically to the new location (your user data folder, or the one chosen in **Settings → Storage**):

- Only what the app itself uses is moved: tools (`unwrap_self.py`, `relinker-*`, `prx-*.zip`, `tools/`), `config.ini`, `anyps5-input.ini`, backups, fonts and 7-Zip files.
- Items that already exist in the new folder are not overwritten, and any other file you left in the old folder stays where it is.
- The old folder is removed (sent to the trash) only if nothing else is left in it.
- The big folders `release/`, `source/`, `toolchain/`, `extracted/` and `update/` are moved only if the old and new folders are on the same drive; otherwise they stay behind and are downloaded or rebuilt when needed.

---

## Advanced: forks and custom builds

The **Repository URL** field is not tied to AnyPS5. You can point the GUI at a **fork** or at any repository that follows the same layout, and the app will download its releases or build it from source. This is useful to try a fork with extra fixes, a branch that is still in development, or an older version.

<a id="settings-reference"></a>

### Settings reference

| Setting | Used by | Meaning |
|:--|:--|:--|
| **Repository URL** | Release, Build | Accepts `https://github.com/owner/repo`, `github.com/owner/repo` or just `owner/repo`. Empty = the official AnyPS5 repository. The **Release** source only works with `github.com` URLs; the **Build** source also accepts any URL `git` can clone (`https`, `ssh`, `git`, `file`, `user@host:path`). |
| **Release tag** | Release | Empty = latest release. Set e.g. `v0.1.2` to pin a version. |
| **Check for a newer release before every run** | Release | ON = asks GitHub which release is current and downloads only the missing files. OFF = reuses what was already downloaded (works offline). |
| **Branch or tag** | Build | Empty = the repository's default branch. |
| **CMake target** | Build | Empty = tries the target `relinker` first and, if it does not exist, builds everything. Also used as the name of the executable to pick up. |
| **Extra CMake arguments** | Build | Added to the configure step, e.g. `-G Ninja -DCMAKE_CXX_COMPILER=clang++`. Without your own choice, the GUI adds the Ninja generator (Linux/macOS, if `ninja` is installed) and a compiler cache (`ccache` or `sccache`, if installed). |
| **Check for updates before every relink** | Build | ON = checks the latest commit and rebuilds only if it changed. OFF = reuses the existing build. |
| **Ask before updating and rebuilding** | Build | ON (default) = when a build already exists and the repository is newer, a popup asks whether to update or keep the build. OFF = no question: it follows *Check for updates before every relink*. |
| **Extra arguments (passed as they are)** | Conversion | Relinker options the GUI does not know yet, e.g. `--new-option 1`. Quotes allowed. An option already set by the GUI is refused. |
| **Build the libs (.prx) from the repository** | Build | ON = also builds the `libs` target and uses those libs instead of a `prx-*.zip`. Much slower (full CMake configuration, downloads FFmpeg, needs the SDL/Vulkan build dependencies). |
| **Build jobs (parallel compilers)** | Build | Empty = automatic: about half of your CPU threads, more if you have a lot of RAM. A higher number (e.g. 12 or 16 on a 16-thread CPU) builds faster but uses more RAM; if the PC slows down or freezes, lower it. An interrupted build resumes where it stopped. |

### Folder layout

Each repository gets its own folder, so switching between the official repo and a fork does not mix files:

```
AnyPS5_GUI/              (the app folder)
├── release/<repo>/<tag>/    files downloaded from a GitHub release
├── source/<repo>-<hash>/    clone + CMake build of a repository
└── ...                      files imported manually (Local source)
```

### What a repository must contain

<details open>
<summary><strong>For the Release source</strong></summary>

<br>

The GUI asks the GitHub API for the release (`latest`, or the tag you set) and looks at its **assets** by name. Names are matched case-insensitively:

| Asset | Required | Rules |
|:--|:-:|:--|
| `relinker-*` | yes | The relinker executable **for the OS the GUI runs on**. On Windows it must end in `.exe`; on Linux/macOS it must have no extension (so `relinker-v0.1.2` is fine, `relinker-v0.1.2.zip` or `.md`, `.txt`, `.json`, `.sha256`… are ignored). If several match, the last one in alphabetical order (the newest version) is used. |
| `prx-*.zip` | yes | The system libs. The zip must contain a folder named `libs` or `libs-<system>` (`libs-windows`, `libs-linux`, `libs-macos`; the system-specific one is preferred). The zip is read as it is, no need to extract it. If the name contains `windows` or `linux` the right one is chosen for the selected target (**macOS uses the `linux` zip**); otherwise any `prx-*.zip` is used. |
| `USAGE.md`, `INPUT_MAPPING.md`, `release-notes.md` | no | Small documentation files, downloaded if present. |
| `unwrap_self.py` | no (see below) | Not read from the assets. |

`unwrap_self.py` is **not** a release asset: it is downloaded from `tools/unwrap_self.py` **at the same tag** of the repository. If that tag does not contain it, the GUI falls back to the default branch (and warns you); if it is not there either, it falls back to the copy in the app folder.

Downloads are verified against the SHA-256 that GitHub publishes for each asset. If GitHub cannot be reached, the release already downloaded is reused. GitHub allows about 60 API requests per hour without a token: set the `GITHUB_TOKEN` (or `GH_TOKEN`) environment variable to raise the limit.

Minimal example of a compatible release:

```
v1.2.3
├── relinker-v1.2.3.exe        (Windows build of the relinker)
├── relinker-v1.2.3            (Linux/macOS build, no extension)
├── prx-windows-v1.2.3.zip     (contains libs/ or libs-windows/)
├── prx-linux-v1.2.3.zip       (contains libs/ or libs-linux/)
└── USAGE.md                   (optional)
```

and, in the repository at the same tag: `tools/unwrap_self.py`.

</details>

<details open>
<summary><strong>For the Build from source option</strong></summary>

<br>

The GUI runs a shallow `git clone --recurse-submodules --depth 1` (without tags, with parallel jobs) (adding `--branch <ref>` if you set one), then CMake in `Release` mode. Your repository needs:

- A **`CMakeLists.txt` in the root**. Without it the build stops with an error.
- A CMake target that produces the relinker executable, by default named **`relinker`** (or set your own in *CMake target*). The GUI finds the built executable by looking for a file whose name contains the target name. If the target does not exist and you did not set one, it builds everything and searches again.
- Support for the CMake option **`-DANYPS5_RELINKER_ONLY=ON`**, which the GUI passes automatically so the relinker is built without SDL, Vulkan and FFmpeg. (If you pass your own `-DANYPS5_RELINKER_ONLY=…` in the extra arguments, yours wins.)
- The AnyPS5 folder layout: the folders `core/`, `3rdparty/`, `cmake/` and `tools/` are expected. A missing one is only a warning, but a very different layout probably will not work.
- **`tools/unwrap_self.py`**, used for the Unwrap step (the cloned copy replaces the one in the app folder).
- Optional: `tools/pad_input.py` (controller helper) and `tools/import_audit.py` (audit after relink), picked up from the clone if present.

If you also enable **Build the libs from the repository**, the repo must have a CMake target **`libs`** whose output goes to `<build>/core/libs/libs/*.prx`. Only the `.prx` files that match the folder names under `core/libs/prx/` are kept, the same selection as the official `tools/package_release.py`.

The build is remembered by **commit and target**: the GUI reads the remote commit without downloading anything, and if it did not change and you did not change the target or the build settings, the existing relinker is reused and nothing is fetched or rebuilt. The build log shows a progress bar with elapsed and remaining time, and the total time at the end. The libs build follows the same rules: it checks for a newer commit first (and asks before updating, like the relinker), and nothing is rebuilt when the commit is the one the libs were built from. If CMake fails with *no known features for CXX compiler* because of a stale cache, the build folder is cleaned and configured again once automatically.

**Tools needed to build.** `git`, `cmake` and a C/C++ compiler must be in your `PATH` (on Debian/Ubuntu: `sudo apt install git cmake build-essential`). On Windows the project supports only the MinGW-w64 GCC 15.2.0 (WinLibs, with Ninja) toolchain, and the GUI can install git, CMake and that toolchain for you with one click (the toolchain is about 270 MB, saved in `toolchain/` inside the app folder). Visual Studio cannot link this project.

**Paths with spaces.** The repository's CMake passes the `-include` path of the libs build to the compiler without quotes. When the folder path contains a space (e.g. `AnyPS5 GUI`), the GUI quotes it for you in its cloned copy before configuring. If you still get path errors, use a short folder without spaces (e.g. `C:\AnyPS5`).

</details>

### Quick checklist for a fork

1. **Fork** [AnyPS5](https://github.com/boykopovar/AnyPS5) and push your changes; don't rename `tools/unwrap_self.py`, the `relinker` target or the top-level folders.
2. **To test from source:** in the GUI choose *Build from GitHub source*, enter `your-name/AnyPS5` as the repository, optionally a branch in *Branch or tag*, then press **Build now**.
3. **To distribute a version:** create a GitHub release and attach `relinker-<version>[.exe]` and `prx-<system>-<version>.zip` files named as in the tables above. Anyone can then choose *Release from GitHub repo*, enter your repository and get it.
4. **Switching back** to the official repository is just a matter of clearing the field.

> [!CAUTION]
> Only point the GUI at repositories you trust: both options download and then **run** code (the relinker, and `unwrap_self.py`) from that repository on your computer.

---

## Build from source

Requires Python 3.9+ (3.11 is what the CI uses).

```bash
git clone https://github.com/Lenny4250gh/AnyPS5-GUI.git
cd AnyPS5-GUI
pip install -r requirements.txt
python AnyPS5_GUI.py          # run directly
```

`AnyPS5_GUI.py` only starts the app: the code is in the `anyps5_gui/` folder next to it, so keep the two together when you run it from source. `git clone` already gives you both.

To build the executable you also need PyInstaller and Pillow:

```bash
pip install pyinstaller pillow
python build.py               # asks for the target OS
python build.py 3             # no questions: 1 = Windows, 2 = macOS, 3 = Linux
```

`build.py` embeds `index.html` into the executable and calls PyInstaller. PyInstaller cannot cross-compile: it always packages for the system it runs on, so build **on** the system you are targeting (or let GitHub Actions do it). The result is in `dist/`.

When running from source on Linux, pywebview needs a GUI backend: Qt (installed by `pip install -r requirements.txt`) or GTK and WebKitGTK from your distribution, see the [pywebview docs](https://pywebview.flowrl.com/guide/installation.html). If none is found, the app shows a message explaining what to install.

---

## Support

| Problem with… | What to do |
|:--|:--|
| **This GUI** (it doesn't open, a button does nothing, a wrong option) | Use the **Report or suggest** button in the app, or open an [issue](https://github.com/Lenny4250gh/AnyPS5-GUI/issues). Please include your OS, the GUI version and any error shown, and paste **Copy for bug** or attach the file from **Export report…** / **Debug package…** if it is about a game. |
| **AnyPS5 itself** (a game doesn't start, crashes, missing library functions) | This GUI cannot fix them. Attach the report from **Export report…** and ask in the official [AnyPS5 Discord](https://discord.gg/BHFztBPUe) or in the [Game bring-up discussions](https://github.com/boykopovar/AnyPS5/discussions/categories/game-bring-up), and read the [usage guide](https://github.com/boykopovar/AnyPS5/blob/main/docs/user/USAGE.md). |

---

## About this project's development

AnyPS5 GUI was built with "vibe coding": I described what I wanted and used AI tools to write much of the code, then tested and adjusted the result myself. Because of this, the code may contain mistakes or non-idiomatic solutions that a hand-written project might not.

If something does not work as expected, please [open an issue](https://github.com/Lenny4250gh/AnyPS5-GUI/issues) and include the GUI version, your OS and, if it is about a game, the report from **Export report…** or **Copy for bug**. Pull requests and suggestions are welcome.

---

## License

GPL-2.0-only, see [LICENSE](LICENSE). The GUI loads the official `unwrap_self.py` from the AnyPS5 project (GPL v2 only) and does not contain a copy of it. If you redistribute it together with the GUI, include its license and sources.

## Credits

[AnyPS5](https://github.com/boykopovar/AnyPS5) by its authors, which does the real work (relinker, system libraries, `unwrap_self.py`). This GUI only makes it easier to use.

## Disclaimer

For interoperability, research, preservation and compatibility purposes only. This project does not include, distribute or require copyrighted software, firmware, cryptographic keys or proprietary libraries. You are responsible for obtaining and using any binaries in accordance with applicable laws and license terms. Provided "as is", without warranty.
