# AlphaSmart Pro 2.1.2 hardware map

What the emulator models and the evidence for each point. Sources: the
Pro 2.1.2 system ROM, photographs of the original board, and the MAME
driver `src/mame/skeleton/alphasma.cpp` (BSD-3-Clause, by Sandro Ronco) as of
`SamDelorean/mame-as3k` commit `250cbca39688480bfdd77c3751f5bb4c9824a749`.

| Property | Value |
| --- | --- |
| ROM | 32768 bytes. SHA-1 `c3c6a421c9ced92db97431d04b4a3f09a39de716`, SHA-256 `286000f3ffdd4802b4b1446032e108300c1fd6df7386c731b36dba00aef2d99e`, CRC32 `896ddf1c` |
| ROM address range | `$8000-$FFFF` |
| Reset | Vector at `$FFFE` points to `$C000` |
| First instruction | `$C000: LDS #$00FF` (bytes `8E 00 FF`) |
| RAM | 128 KiB, battery-backed, 4 banks of 32 KiB |
| RAM window | `$0000-$7FFF` (HC11 internal registers are handled by the CPU device) |
| Bank select | Port A: `((PA>>3)&1) \| ((PA>>4)&2)`, values 0 to 3 |
| CPU | MC68HC11D0P, 8 MHz crystal |
| Keyboard | 16-column active-low matrix, IRQ on change; `$8000` reads/writes the high columns, `$C000` writes the low columns |
| LCD | 2 x KS0066F05 controllers with 8 x HD44100H segment drivers, 40x4 characters, rendered as 240x36 pixels |
| LCD I/O | 4-bit data on port D; control lines through the high keyboard register and port A edges (see [pro-lcd-ports.md](pro-lcd-ports.md)) |
| NVRAM | Battery-backed; memory is not cleared on reset |
| Computer link | The board has a PC AT/PS2 keyboard port and a Macintosh/IIGS ADB port. The firmware has attached, Send and transfer-speed modes. Only the PC (PS/2) path is emulated; see [pc-send.md](pc-send.md) |
| Power | 2 AA cells, optional NiCad pack, external DC, CR2032 for SRAM, low-battery flag on PA1. The driver models NVRAM and normal/low battery only |

## Not present on the stock Pro

USB, physical RS-232, direct printer output, a buzzer and infrared are not
documented for the stock Pro and are not emulated. The infrared module cited
in the documentation belongs to the AlphaSmart 2000/3000.

## Cautions

- Do not attribute the PDIUSBD11D / ISP1161ABD USB parts in the generic
  specification sheet to the Pro without a photograph of the board; they may
  come from another AlphaSmart generation.
- The MAME driver flags both models as `MACHINE_NOT_WORKING`, so inherited
  code is not evidence that the firmware boots.
- `AlphaSmart001.HEX` covers a different address range and is not a Pro ROM.
- `$C000` is both the reset entry point (ROM read) and the low-column
  keyboard select (write). The driver separates the two by access type.
