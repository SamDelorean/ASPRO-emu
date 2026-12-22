# PC connection and Send capture

When the emulated Pro is attached to a "PC", its Send key transmits the
current file as PS/2 keyboard scan codes. ASPRO decodes them and writes the
text as UTF-8, instead of emulating a host computer.

## How it works

1. **Attach.** *Machine > PC connected* sets the `PC_CONNECTED` input. The
   driver reports the host as present on port A (PA0 and PA2 high) and
   raises one IRQ so the firmware notices the change immediately, without a
   key press. The host-sense levels are an assumption taken from the
   AlphaSmart 2000 and have not been measured on a real Pro.
2. **Transmit.** The firmware clocks data out on PD0 (clock, rising edge)
   and PD1 (inverted data). The decoder reads 11-bit frames (start bit, 8
   data bits, odd parity, stop bit) and interprets scan-code set 2,
   including `F0` (break), `E0`/`E1` (extended) and modifiers. Shift,
   Caps Lock and Alt composition map the US layout to Unicode.
3. **Capture.** The first valid frame opens `send.txt` in the process
   snapshot directory. Text is written only from decoded frames, never from
   the LCD, NVRAM or ROM.
4. **Detach.** Clearing `PC_CONNECTED` raises one IRQ, closes the capture
   and returns the firmware to the editor without a key press.

One connection is one capture session: connecting opens it and
disconnecting closes it. Pressing Send several times while connected appends
to the same file.

The Pro's Send key is column 7, bit `0x01` of the keyboard matrix. The
AlphaSmart 2000 uses a different bit in the same column.

## Verification

In a headless run with the Pro 2.1.2 firmware, a file containing `abc` was
sent twice in one connection. The capture was a single `send.txt` of
exactly six bytes, `abcabc`; the host closed on detach and the firmware
returned to the editor with no extra key press.

## Scope

Only the PS/2 path is implemented. ADB (Macintosh/IIGS) uses a different
single-wire protocol and is not emulated.

## Reused code

The frame decoder, scan-code tables and UTF-8 sink come from the AlphaSmart
2000 emulator (`asma2k_state` in `SamDelorean/AS2K-Emulator`, BSD-3-Clause)
and were moved to the Pro driver without logic changes: `pc_keyboard_reset`,
`pc_clock_rising`, `pc_set2_byte`, `pc_key_event` and `send_sink_codepoint`.
