#!/bin/bash
# picotts's test against a native .mpy on a stock Unix port, through py/'s
# picotts.py and the real voice files, which it downloads first. MICROPYTHON
# is the port and NATMOD_RUN the folder holding _picotts.mpy; the release
# workflow sets both.
set -euo pipefail
timeout 120 python3 tests/fetch_voice.py "$NATMOD_RUN/voice"
MICROPYPATH="$NATMOD_RUN:py" timeout 300 "$MICROPYTHON" -X heapsize=12M tests/test_picotts.py "$NATMOD_RUN/voice"
