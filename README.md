# ASPRO-emu: development notes

This branch holds the development history of the ASPRO emulator that is not
needed to build or use it. The released emulator is on
[`main`](../../tree/main).

| Path | Contents |
| --- | --- |
| `docs/development-log.md` | What was built and verified, phase by phase |
| `src/mame/skeleton/alphasma.cpp` | The diagnostic driver (`asprodiag`) used to qualify the Pro firmware before the stable build |
| `tools/` | ROM audit, isolated build and test runners, Lua observers and test campaigns used with that driver |

The tools expect private input files (the Pro 2.1.2 ROM and the KS0066 F05
character ROM). They are not included and must never be committed.
