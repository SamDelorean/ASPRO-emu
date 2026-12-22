# Pro LCD wiring as emulated

How the MAME driver connects the two KS0066 controllers. This describes the
driver's wiring, not electrical continuity measured on a physical Pro.

## Differences from the AlphaSmart 2000

The 2000 writes `LCDCFG` at `$2000` and `CTRL` at `$4000`; neither controls
the Pro LCD. Do not reuse the 2000's PA6 selector or DictROM logic. The Pro
uses the HC11 internal PORTA and PORTD callbacks and the keyboard register at
`$8000`. It has two KS0066 F05 devices, each configured as 2 x 40.

## Bit assignments

- **Data:** a PORTD write latches `m_port_d`; the LCD data nibble is
  `(m_port_d << 2) & 0xF0`, so PD5..PD2 drive LCD D7..D4.
- **Enable:** a rising edge on PA7 (`$80`) pulses controller 0; a rising edge
  on PA5 (`$20`) pulses controller 1.
- **Register select and direction:** a write to the high keyboard register at
  `$8000` sets `m_matrix[1]`. Bit 1 (`$02`) is RS (0 instruction, 1 data).
  Bit 2 (`$04`) is read (1) or write (0); a write pulse needs it clear.
- **Bank select:** `port_a_w` also selects the SRAM bank from PA3 and PA5.
  Because PA5 is shared, pulsing controller 1 can change the bank. A first
  minimal test should pulse PA7 only.

## Access sequence

1. Write `$8000` to select RS and direction.
2. Write the data nibble to PORTD.
3. Write PORTA with PA7 and PA5 low.
4. Raise PA7 (or PA5) to latch.

Leave PA3, PA4 and other board signals unchanged unless needed.

## Memory map

`$0000-$7FFF` is the external banked RAM and `$8000-$FFFF` is ROM, with the
keyboard register overlapping `$8000` for access and a low-column write at
`$C000`. In bootstrap mode the HC11 internal registers and RAM take priority
over the external map; the driver's map alone does not show that priority, so
check it for any code that relies on it.
