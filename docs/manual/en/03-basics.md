# The basics

## The window

![The window of ASPRO, here with its menus in Spanish](img/window.png){.window}

The picture shows the menus in Spanish. From top to bottom:

- **PC: ON** or **OFF** says whether the Pro is connected to the computer.
- **The menus** of ASPRO.
- **The screen** of the Pro.
- **The buttons** for keys that a computer may not have.
- **The last line** shows the last command or message.

## The keyboard

Write with the keyboard of your computer. The window of ASPRO must be the active one.

These buttons are in the window: **Esc**, **F1** to **F8**, **Clear**, **Send** and
**Enter**. On the Pro, Enter and Return are two different keys: the main Enter key of your computer is Return.

::: note
The **Command** key of the Pro is not available in this version.
:::

## The menus

| Menu | What it has |
|---|---|
| `File` | Open Pro ROM, Open bootstrap payload, Normal boot, Save screenshot, Quit |
| `Machine` | Reset AlphaSmart Pro, PC connected |
| `View` | LCD scale, from 1× to 4×, and Full screen |
| `Settings` | Open ROM and payload folder |
| `Help` | About ASPRO Emulator |

## The language

The menus use the language of your system: Spanish, or English for all the others. To choose one,
set the variable `ASPRO_LANG` to `en` or `es` before you start ASPRO. On Linux:

    ASPRO_LANG=en aspro

The texts of the Pro's screen are always the ones of its firmware.
