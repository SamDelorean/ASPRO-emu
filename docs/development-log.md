# Development log

Chronological summary of the ASPRO work, from the first static analysis to
the first public release. Dates are 2026. "Verified" means observed in a real
MAME run with the Pro 2.1.2 firmware; "static" means checked in source only.

## Approach

ASPRO reuses MAME's existing AlphaSmart driver instead of rebuilding a CPU,
LCD or keyboard model. The first goal was a separate diagnostic build
(`asprodiag`) to qualify the Pro firmware; the stable GTK product came after
that was proven. Nothing from the AlphaSmart 2000 emulator was modified; it
was used only as a code reference.

## Phases

### AP-01 Static analysis (19 Oct)
- Found that the existing MAME driver already contains the Pro (`asmapro`).
- Documented the memory map, reset vector (`$C000`), keyboard matrix and the
  two KS0066 LCD controllers; added a ROM and Intel HEX auditor and an
  isolated build and run recipe. See `main:docs/hardware-map.md`.
- Result: static only, no emulation yet.

### AP-02 Isolated build and runner (19 Oct)
- Pinned MAME source export, a build recipe for a reduced one-driver target
  (`SUBTARGET=asprodiag`) and a runner with timeouts and cleanup.
- An existing, already validated MAME diagnostic binary was adopted as the
  engine after checking that it lists `asmapro`.

### AP-03 Boot and editor (20 Oct)
- Verified: the Pro firmware boots to the empty editor. The `Testing RAM...`
  screen seen earlier was only an early screenshot (3.0 s and 4.8 s); the
  editor is visible from 8 s on.
- Verified: pressing A at 27.6 s shows an `a` and moves the cursor.

### AP-04 Files and NVRAM (20 Oct)
- Verified: files F1 to F8 open, hold distinct text (`a` to `h`) and the
  content is identical after stopping and restarting MAME with the same
  battery-backed RAM image (24 screenshots compared).

### AP-05 Peripheral audit (20 Oct)
- Confirmed from the manuals, photos and ROM: the Pro has a PC keyboard (AT
  or PS/2) port and a Macintosh/IIGS ADB port, and its firmware has attached
  and Send modes. USB, infrared, RS-232 and a printer port are not part of the
  stock Pro. The MAME driver implemented no host side.

### AP-06 PC Send to text (20 Oct)
- Moved the PS/2 frame decoder, scan-code tables and UTF-8 sink from the
  AlphaSmart 2000 emulator into the Pro driver unchanged (5 of 5 routines
  compared textually identical).
- Session rule: connecting a PC opens one capture, every Send adds to it,
  disconnecting closes it.
- Verified: two Send operations of `abc` in one connection produced a single
  `send.txt` of exactly six bytes, `abcabc`
  (SHA-256 `bbb59da3af939f7af5f360f2ceb80a496e3bae1cd87dde426db0ae40677e1c2c`).
- Fixes found along the way:
  - A toggle-type `PC_CONNECTED` input kept reading high after a disconnect
    request; it became an explicit high/low state.
  - The firmware only noticed connect and disconnect after a key press. The
    driver now raises one IRQ per host edge, which returns the firmware to the
    editor immediately.
- The same defect exists in the AlphaSmart 2000 stable emulator: its
  `PC ON` / `PC OFF` commands do not raise an IRQ (found by reading its
  source; not changed).
- A GCC 15 internal compiler error in MAME's `luaengine` was worked around by
  rebuilding single-threaded.

### AP-07 HC11D0 bootstrap mode (20 Oct)
- Documented the D0 special bootstrap contract from the datasheets (see
  `main:docs/sci-bootstrap.md`) and added the CPU-side support. Payload
  development is outside this repository.

### AP-08 Timing (22 Oct)
Measured on an x86_64 machine, no throttling, firmware 2.1.2:

| Indicator | Cold start | Warm start |
| --- | ---: | ---: |
| Whole process | 0.555 s | 0.504 s |
| 8 emulated seconds reached | 0.403 s | 0.403 s |
| Pixels changed after pressing A | 24 | 24 |
| 128 KiB NVRAM check | pass | pass |

GTK performance on the ARM targets was not measured at that point.

### AP-09 and AP-10 Stable build (21 to 23 Oct)
- Corrected the GTK virtual keyboard table to the native Pro matrix: 78 keys
  derived from `INPUT_PORTS_START(alphasmart)`. The Pro has no Find key, so it
  is unmapped. A ROM-free regression test checks all 78 positions.
- Replaced the per-pixel Python LCD loop with a cached byte expansion of the
  240 x 36 framebuffer.
- Added a bridge smoke test that types `ABC123` through the frontend's command
  queue and requires the LCD to change.
- Installed and verified natively on two ARM machines:

| Machine | Core SHA-256 |
| --- | --- |
| ARM64 Linux | `0f801f002175711bb5e6f733d798f2186cdc86cfbf0bda2987793a824c7773de` |
| ARMv7 Linux (musl) | `28e13681c57ed1f9e09735f101077aca302b836d82193fc0721dc0ac5c2cfc9b` |

- Frontend blob `64c411a616224d53754e92eef077eaa9a94bf9aa` is identical on both.
- Builds use a pinned public source,
  `c3b1b2bd42788265b44b1a0bbdcc086e22ee3b1c`.

### Release 1.0 (22 Dec)
- Linux arm64 package built from the unchanged sources on MAME base commit
  `1dc2180`, with an installer and a README for the files the user supplies.
- The UI, menus and documentation were translated to English and the
  repository reorganized: released sources on `main`, these notes here.
- Pending: x86_64 and Windows packages.

## Decisions
- ASPRO stays a separate product from the AlphaSmart 2000 emulator.
- ROMs, firmware and payloads are never distributed or committed; users supply
  them.
- The diagnostic build is the reference for behaviour; the stable build must
  match it.
