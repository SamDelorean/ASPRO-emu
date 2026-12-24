# If something goes wrong

| What you see | What to do |
|---|---|
| `Missing valid original ROM` | A ROM file is missing or has a wrong size. Check it |
| `Unexpected SHA-1 for original ROM` | The file is another version or is damaged. Use the original 2.1.2 |
| `ASPRO core missing` | The installation is incomplete. Install ASPRO again |
| `Invalid ROM: 32768 bytes required` | The file you chose is not a ROM of the Pro |
| `Invalid payload: 192-byte limit` | The program is empty or too long |
| The screen is blank or stuck | `Machine > Reset AlphaSmart Pro` |
| The keys do nothing | Click on the window of ASPRO, and try again |
| Send does nothing | Choose `Machine > PC connected` first |
| Your files are gone | They are lost when the window closes. See "Your files" |
| Linux: missing module `gi` | Install `python3-gi` and `gir1.2-gtk-3.0` |
| Windows: no window opens | Run `aspro-debug.cmd` and read the message |

If the problem goes on, look at the log, `aspro-stable-core.log`. It is in the folder of the sent text
(see "The folders of ASPRO").

## The folders of ASPRO

`Settings > Open ROM and payload folder` opens the first one.

| What | Linux | Windows |
|---|---|---|
| ROM files and settings | `~/.config/aspro` | `%APPDATA%\aspro` |
| Sent text and log | `~/.local/share/aspro` | `%LOCALAPPDATA%\aspro` |
