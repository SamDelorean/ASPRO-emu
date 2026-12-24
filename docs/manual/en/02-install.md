# Installing ASPRO

## What you need

- **A computer** with Linux (ARM64 or Intel/AMD of 64 bits) or Windows of 64 bits.
- **The ASPRO package** for your system, from the [Releases page](https://github.com/SamDelorean/ASPRO-emu/releases)
  of `github.com/SamDelorean/ASPRO-emu`. Compare it with the `.sha256` file next to it.
- **Your own two ROM files**, unmodified.

## On Linux

ASPRO needs Python 3, PyGObject with GTK 3 (`python3-gi` and `gir1.2-gtk-3.0`) and SDL2.

1. Unpack the `.tar.gz` file and open a terminal in its folder.
2. Run `./install.sh` to install it for everybody; it uses `sudo` if needed. To install it only for you, run
   `./install.sh ~/.local`.

## On Windows

::: note
The Windows packages are experimental. They have not been tested on a computer with Windows yet.
:::

Python and GTK are included. Choose one of the two packages:

- **Installer** (`.exe`). Run it. It adds ASPRO to the Start menu.
- **Portable** (`.zip`). Unpack the folder and open `aspro.vbs`.

## The two ROM files

Put both files in the folder of ASPRO before you start it for the first time. Create the folder if it does not exist.

| System | Folder |
|---|---|
| Linux | `~/.config/aspro/` |
| Windows | `%APPDATA%\aspro` |

| File | What it is | SHA-1 |
|---|---|---|
| `firmware.bin` | Firmware 2.1.2 of the AlphaSmart Pro, 32,768 bytes | `c3c6a421c9ced92db97431d04b4a3f09a39de716` |
| `ks0066_f05.bin` | Characters of the screen (KS0066 F05), 4,096 bytes | `0196e871584ee5d370856e7307c0f9d1466e3e51` |

ASPRO checks the size and the SHA-1 of both every time it starts. It does not start with other versions.

## The first start

On Linux, run `aspro` or open **ASPRO Emulator** in the menu of applications. On Windows, open it from the
Start menu, or with `aspro.vbs`.

The window opens and the Pro starts, ready to write.
