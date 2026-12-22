# Provenance and reuse

ASPRO does not reimplement a CPU, LCD controller or keyboard matrix. It
builds MAME's existing AlphaSmart driver with a reduced target.

## Upstream

- Driver: `src/mame/skeleton/alphasma.cpp` from `SamDelorean/mame-as3k`,
  originally by Sandro Ronco, `// license:BSD-3-Clause`. One file implements
  both the Pro (`alphasmart_state`, machine `asmapro`) and the 2000
  (`asma2k_state`) with their own memory maps, the MC68HC11D0 CPU, the
  16-column keyboard matrix, two KS0066 LCD controllers, banked RAM and
  persistence.
- Base tree used for release builds: `SamDelorean/mame-as3k` commit
  `1dc2180181a3b1a21e8761ae40b50a9f55ac4a5b` (MAME 0.289).
- The PC keyboard receiver used for Send (Set-2 decoder, key mapping and UTF-8
  output) is reused unchanged from the AlphaSmart 2000 emulator work; see
  [pc-send.md](pc-send.md).

## What this repository adds

- `src/alphasma.cpp`: the driver with a Pro-specific keyboard injection
  table, a PC-connect input, the Send capture sink and the UI control queue.
- `src/proven_hc11/`: the MC68HC11 CPU device files with the D0 special
  bootstrap mode (see [sci-bootstrap.md](sci-bootstrap.md)).
- `src/frontend/`: the GTK window and session launcher.

## What is not included

No ROM, firmware, NVRAM image or captured data is part of this repository.
