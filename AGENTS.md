# AGENTS.md

- The tests need the two en-US voice files: `python3 tests/fetch_voice.py DIR` downloads them from the URLs in `voices/en-US.json`. Run `tests/test_picotts.py DIR` with `-X heapsize=12M` on a MicroPython built from v1.29.0 with `USER_C_MODULES=<this folder>` and `MICROPYPATH=py`, or on CPython with the `_picotts` extension built in place and `PYTHONPATH=.:py` (CI's `cpython` job shows the build).
- `src/modpicotts.c` is both the firmware binding and the native module's; `src/cpython/_picotts.c` is the CPython one. Keep the three APIs the same, and see the [kit's traps](https://github.com/PyDevices/micropython-natmod) before adding statics.
- `py/picotts.py` is the `adafruit_picotts` API over `_picotts`; list any change from Adafruit's in its docstring.
- `third_party/svox/` is SVOX's engine, left as it came apart from what `ORIGIN.txt` lists: add any change there. Its warnings stay off rather than being fixed one by one.
- The native build needs `MPY_DIR`, pyelftools and `ar`; `NATMOD_KIT_REF` in `natmod/Makefile` pins the kit. The released architectures are the `archs` in `package.json`: a new one goes into `package.json` once it passes on a board.
- `OPT_IN` keeps picotts out of firmware built with every module: it needs PSRAM.
- Releases are tagged `vX.Y.Z` and each new one is marked latest.
- Examples follow one style. Start a file under `examples/` with the three REUSE licence lines, then a docstring: a one-line imperative summary, a short paragraph on what it shows, then `Needs:`, `Run it:` and `Tested on:` in that order, naming only where it ran. Put settings under `# Change these to match your setup.` and a full-sentence comment above each step. Leave out issue numbers, bench port names and session history. A style-only rewrite never changes behaviour.
