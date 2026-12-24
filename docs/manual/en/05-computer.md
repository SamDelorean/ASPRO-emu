# With the computer

## Sending a text to the computer

The Pro sends its texts as if it were a keyboard. ASPRO receives them and writes them in a file.

1. Open the file you want to send, with **F1** to **F8**.
2. Choose `Machine > PC connected`. The Pro answers on its screen:

![The Pro is connected and waits for the Send key](img/pc-connected.png)

3. Press **Send** in the window and wait until it ends.
4. Choose `Machine > PC connected` again to disconnect. The Pro returns to your text.
5. Copy `send.txt` to another folder, or give it another name.

::: warning
Every time you connect the PC, ASPRO starts `send.txt` again and **erases what it had**. Copy
it before you connect again.
:::

While the PC stays connected, everything you send is added to the same file, one text after another.

## Where the text is

| System | File |
|---|---|
| Linux | `~/.local/share/aspro/output/send.txt` |
| Windows | `%LOCALAPPDATA%\aspro\output\send.txt` |

It is plain text, in UTF-8.
