# ASPRO-emu

An emulator for the AlphaSmart Pro portable word processor. It is built on
[MAME](https://www.mamedev.org/) and wrapped in a small GTK window with a
menu bar, an LCD view and on-screen function keys.

ASPRO runs the original AlphaSmart Pro 2.1.2 firmware on an emulated
MC68HC11D0 CPU with the two-controller 40x4 LCD, the keyboard matrix, banked
battery-backed RAM and the PC-keyboard "Send" transfer.

## Install

Download the package for your platform from the
[Releases](../../releases) page, check it against the `.sha256` file, then:

```sh
tar xzf aspro-1.0-linux-arm64.tar.gz
cd aspro-1.0-linux-arm64
./install.sh            # installs to /usr/local (uses sudo if needed)
./install.sh ~/.local   # or install for the current user only
```

Run `aspro` or start **ASPRO Emulator** from the application menu.

| Platform       | Status       |
| -------------- | ------------ |
| Linux arm64    | Available    |
| Linux x86_64   | Available    |
| Windows x86_64 | Experimental, untested on Windows (Setup and portable ZIP) |

Requirements: Python 3, PyGObject with GTK 3 (`python3-gi`, `gir1.2-gtk-3.0`)
and SDL2.

### Windows (experimental)

`aspro-1.0-windows-x86_64-setup.exe` installs ASPRO with its own Python and
GTK 3 (from MSYS2) and adds a Start menu entry. `aspro-1.0-windows-x86_64-portable.zip`
is the same application as a folder you can unpack and run with `aspro.vbs`.
Neither needs anything else installed. Put your ROMs in `%APPDATA%\aspro`.
If the window does not open, run `aspro-debug.cmd` to see the error.
These packages are built without a Windows machine and have not been tested
on Windows yet. The older `aspro-1.0-windows-x86_64-core.zip` contains only
the emulator core without the GTK window.

## Files you must provide

ROMs and firmware are not distributed with ASPRO and are your responsibility.
Place these files in `~/.config/aspro/`:

| File              | Contents                         | Size        | SHA-1                                      |
| ----------------- | -------------------------------- | ----------- | ------------------------------------------ |
| `firmware.bin`    | AlphaSmart Pro 2.1.2 system ROM  | 32768 bytes | `c3c6a421c9ced92db97431d04b4a3f09a39de716` |
| `ks0066_f05.bin`  | KS0066 F05 LCD character ROM    | 4096 bytes  | `0196e871584ee5d370856e7307c0f9d1466e3e51` |

`firmware.bin` can also be installed from the menu: **File > Open Pro ROM...**
An optional bootstrap payload (1 to 192 bytes) can be loaded with
**File > Open bootstrap payload...**; it is stored as `payload0_pro.bin`.
**Settings > Open ROM and payload folder** opens the directory.

## Using the emulator

| Menu     | Items                                                                 |
| -------- | --------------------------------------------------------------------- |
| File     | Open Pro ROM, Open bootstrap payload, Normal boot, Save screenshot, Quit |
| Machine  | Reset AlphaSmart Pro, PC connected                                    |
| View     | LCD scale, Full screen                                                |
| Settings | Open ROM and payload folder                                           |
| Help     | About                                                                 |

With **Machine > PC connected** enabled, pressing Send on the emulated Pro
transfers the current file as keystrokes, and ASPRO saves the received text
as UTF-8. See [docs/pc-send.md](docs/pc-send.md).

The menus and dialogs are available in English and Spanish. They follow the
system language; set `ASPRO_LANG=en` or `ASPRO_LANG=es` to force one.

The [user manual](docs/manual) covers installation, daily use and troubleshooting. The PDFs, in
English and Spanish, are attached to the [release](../../releases).

In version 1.0 the eight files are lost when the window closes: send out what you want to keep first.

## Building from source

See [docs/BUILDING.md](docs/BUILDING.md).

## Repository layout

```
src/              MAME driver, HC11 CPU core and the GTK frontend
scripts/          Installer
tests/            Static and smoke tests (no ROM required, except the smoke test)
docs/             Build instructions and technical notes
```

Development notes and diagnostic logs are kept on the
[`notes`](../../tree/notes) branch.

## About

ASPRO 1.0. Copyright (C) 2026 Samuel Corona, <https://samuelcorona.ing>.
The same text is shown in **Help > About**.

ROMs and firmware are not included and must be supplied by the user.
AlphaSmart is a trademark of its owner. This project is not affiliated with
or endorsed by them.

## License

ASPRO-emu is licensed under the GNU General Public License, version 2 or
later (see [LICENSE](LICENSE)). The MAME driver and HC11 CPU files in `src/`
come from MAME and keep their original `BSD-3-Clause` license headers.
