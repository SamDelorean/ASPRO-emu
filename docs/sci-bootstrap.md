# HC11D0 special bootstrap mode

The MC68HC11D0P in the AlphaSmart Pro has no internal user ROM and starts
from the external 32 KiB firmware. Like other HC11Dx parts it also has a
special bootstrap mode in which a small boot ROM receives a program over the
serial port (SCI) into internal RAM and runs it. ASPRO emulates this mode so
that a user-supplied payload can be loaded; the payload itself is not
distributed.

## Sources

- Freescale MC68HC11D3 Technical Data, section 4.1.4 (`HPRIO`).
- Freescale MC68HC711D3 / MC68HC11D3 / MC68HC11D0 datasheet rev. 2.1,
  appendix A: the D0 has no on-chip ROM and operates only in expanded
  multiplexed and special bootstrap modes.
- Freescale AN1060, *M68HC11 Bootstrap Mode*, rev. 1.1, table 2: boot ROM
  behaviour, `$FF` sync byte and character timing.

Do not use the PLCC44 pinout, the AlphaSmart 2000's D0FN signals or the D3's
internal-ROM jump to `$F000`; none of these applies to the D0 in the Pro.

## Hardware contract

| Item | Value |
| --- | --- |
| Mode select at reset | `MODB=0`, `MODA=0` (only when bootstrap is requested) |
| `HPRIO` on entry | `RBOOT=1`, `SMOD=1`, `MDA=0` (`$C0`) |
| Boot ROM | `$BF40-$BFFF`, 192 bytes, with vectors in the `$BFxx` area |
| Internal RAM | `$0040-$00FF` (192 bytes), registers at `$0000-$003F` untouched |
| SCI | `PD0/RxD` in, `PD1/TxD` echo; DIP40 pins `RESET=13`, `RxD=15`, `TxD=16`, `MODB=36`, `MODA=37` |
| Sync | First byte sent is `$FF`; the boot ROM measures it to set the baud rate |
| Download | 1 to 192 bytes; the `$FF` sync byte is not counted |
| End of download | After 192 bytes, or after an idle gap of at least four characters |
| Start | Execution begins at `$0040` |
| Clock | 8 MHz crystal gives `E = 2 MHz` |

A payload must be at most 192 bytes and is loaded at `$0040`. A zero-byte
download is rejected. Normal boot from the external ROM is unchanged when
bootstrap is not requested.

## In ASPRO

The frontend accepts a payload through *File > Open bootstrap payload...*
(1 to 192 bytes, stored as `payload0_pro.bin`) and passes its path to the
core, which then runs the download over an emulated SCI link. *File > Normal
boot* clears it. The CPU side lives in `src/proven_hc11/` (`HPRIO`,
`diag_bootstrap_*`).
