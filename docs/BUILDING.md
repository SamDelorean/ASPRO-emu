# Building from source

ASPRO is MAME with a reduced single-driver target. The release packages are
built from a pinned MAME-derived tree plus the three files in `src/`.

## Requirements

A POSIX build environment able to build MAME 0.289 (a C++17 compiler, GNU
make, Python 3 and the SDL2 development files), and about 2 GB of free disk
space. On machines with little RAM build with `-j1`.

## Steps

```sh
# 1. Base tree (MAME 0.289 with the AlphaSmart driver)
git clone https://github.com/SamDelorean/mame-as3k.git
cd mame-as3k
git checkout 4ad2a4b449e5c602d6533d1709538060d32bdcc2

# 2. Overlay the ASPRO sources (from this repository)
cp /path/to/ASPRO-emu/src/alphasma.cpp                src/mame/skeleton/alphasma.cpp
cp /path/to/ASPRO-emu/src/proven_hc11/mc68hc11.cpp    src/devices/cpu/mc68hc11/mc68hc11.cpp
cp /path/to/ASPRO-emu/src/proven_hc11/mc68hc11.h      src/devices/cpu/mc68hc11/mc68hc11.h

# 3. Build the reduced target
make -j1 NOWERROR=1 TARGET=mame SUBTARGET=aspro \
     SOURCES=src/mame/skeleton/alphasma.cpp REGENIE=1 USE_QTDEBUG=0
```

The result is an executable named `aspro` in the top-level directory.

## Checks

```sh
./aspro -validate
./aspro -listfull | grep asmapro     # the Pro machine must be listed
python3 /path/to/ASPRO-emu/tests/test_pro_ui_matrix.py
python3 /path/to/ASPRO-emu/tests/test_stable_lcd_frontend.py
```

`tests/smoke_stable_bridge.py` additionally runs the built binary with your
own ROM files and checks that keys typed through the frontend's command queue
change the LCD; it needs `--binary` and `--private` arguments.

## Installing

```sh
sudo scripts/install.sh /path/to/mame-as3k/aspro
```

This installs the core to `/usr/local/libexec/aspro/`, the frontend next to it,
a launcher at `/usr/local/bin/aspro` and a desktop entry. The release
packages ship their own `install.sh` that also supports a per-user prefix.
