# SPDX-FileCopyrightText: 2026 PyDevices
#
# SPDX-License-Identifier: MIT
"""Download the voice files voices/en-US.json names into a folder.

    python3 tests/fetch_voice.py <folder>

The tests read en_US_ta.bin and en_US_lh0_sg.bin from that folder.
"""

import json
import pathlib
import sys
import urllib.request

dest = pathlib.Path(sys.argv[1])
dest.mkdir(parents=True, exist_ok=True)
spec = pathlib.Path(__file__).resolve().parent.parent / "voices" / "en-US.json"
for name, url in json.loads(spec.read_text())["urls"]:
    target = dest / name.split("/")[-1]
    urllib.request.urlretrieve(url, target)
    print(target, target.stat().st_size, "bytes")
