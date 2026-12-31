# picotts — text to speech on the board

`import picotts` makes a board with PSRAM speak, with no network and no PC.
It is the SVOX Pico engine, an en-US voice at 16 kHz that handles numbers,
abbreviations and dates, behind the API of Adafruit's
[`adafruit_picotts`](https://github.com/adafruit/Adafruit_CircuitPython_PicoTTS),
so [Adafruit's text-to-speech guide](https://learn.adafruit.com/circuitpython-text-to-speech)
applies with two changes: the import name, and the audio output you hand it.

```python
import board_peripherals
import picotts
from audiodev import AudioFormat

audio = board_peripherals.audio_out(AudioFormat(16000, 1, 16))
tts = picotts.TTS(audio)
tts.say("Doctor Smith read 1,234 pages on the 1st of May.")
```

[`examples/picotts_simpletest.py`](examples/picotts_simpletest.py) says three
sentences and prints how long each took.

## What you need

- **A board with PSRAM.** The engine's work area is 1.1 MB and the voice
  1.43 MB, about 2.5 MB together. With picotts built into firmware, `TTS()`
  on a board without PSRAM raises `MemoryError` saying so before it
  allocates anything; the native `.mpy` can't tell, so it fails with a
  plain `MemoryError` when the allocation does. An ESP32-S3 or P4
  with 8 MB or more has room for the data (an S3 also needs the block
  below), and so does an RP2350 board with 8 MB of
  PSRAM, such as the Pimoroni Pico Plus 2 W, whose release firmware has it.
- **On an ESP32-S3, room for the native code.** The `xtensawin` engine
  loads into one free block of about 145 KB of executable memory, which is
  separate from PSRAM. Some stock S3 firmware has less: on official v1.29.0
  for the FeatherS3 the largest block is 98,304 B, so the import raises
  `MemoryError`. Firmware built with picotts doesn't need that block.
- **Firmware built with picotts, or a native `.mpy` on stock MicroPython.**
  [Building it into firmware](#build-it-into-firmware) adds about 170 KB of
  engine code to the image. MicroPython only: on CircuitPython, use
  Adafruit's library, which is the same engine as a native `.mpy`.
- **The two en-US voice files.** Download `en_US_ta.bin` (650 KB) and
  `en_US_lh0_sg.bin` (777 KB) from the pinned URLs in
  [the voice manifest](voices/en-US.json). For picotts built into firmware,
  copy the files to `/lib/picotts/` with `mpremote cp` or `mcuctl put`. On
  a Wi-Fi board with picotts built into firmware, `mip` fetches both files
  into that directory:

  ```python
  import mip
  mip.install("github:PyDevices/picotts/voices/en-US.json")
  ```

  For a native install, use the separate voice directory below.
- **An audio output at 16,000 Hz.** Speech comes out at 16 kHz mono, and
  `AudioOut` doesn't resample, so open it at that rate or the voice plays at
  the wrong pitch. `TTS` also accepts `audiobusio.I2SOut`, or a voice of your
  own `audiomixer.Mixer` running at 16 kHz.

## Native `.mpy`

On a board running stock MicroPython, use mcuctl v0.3.1rc18 or later:

```sh
mcuctl omip -d DEVICE picotts
```

On stock MicroPython Unix, use `omip` from OmniPython v0.10.0rc21 or later:

```python
import omip

omip.install("picotts", prompt=False)
```

The index installs `_picotts.mpy` and its `picotts.mpy` wrapper together.
The builds target MicroPython v1.29.0, for x64 (181.7 KB), Xtensa
Windowed (144.8 KB) for the ESP32-S3, RISC-V (177.1 KB) for the ESP32-P4,
and ARM Cortex-M33 (135.3 KB) for the RP2350. The example also uses `audiocore`, `audiomixer`,
`audiodev`, `multimer`, and a configured `board_peripherals.audio_out` role.

See [picotts in the native module catalogue](https://pydevices.github.io/native-modules/#picotts)
for the boards and platforms it has been tested on.

On a stock board, copy both voice files to `/voices/picotts/`. On a
Wi-Fi board you can install them there with `mip`:

```python
import mip

mip.install(
    "github:PyDevices/picotts/voices/en-US.json",
    target="/voices",
)
```

On Unix, put both files in `voices/picotts/` under the directory where
you run the example.

Before running the example, add the parent of the `picotts/` voice
directory to the end of `sys.path`. Use `sys.path.append("/voices")`
on the board or `sys.path.append("voices")` on Unix. In your own program,
you can pass the directory containing the files directly to `TTS` as
`voice_dir`.

Keep the voice directory separate from the wrapper. A `picotts/` folder
beside `picotts.mpy` takes import precedence over the wrapper.

The stock MicroPython v1.29.0 Unix example rendered all three sentences
with a file-backed audio output. On a stock T-Embed S3 with 8 MB octal
PSRAM, the engine rendered the same three sentences offline. On stock
v1.29.0 firmware, an ESP32-P4 with 32 MB of PSRAM and a Pimoroni Pico Plus 2 W
with 8 MB rendered speech sample for sample the same as the Unix build, at
about 3.3 and 1.5 times real time. Playback through the mixer hasn't been
tested on either: on the P4 board used, stock `machine.I2S` doesn't take the
master clock its ES8311 codec needs, and the Pico Plus 2 W has no audio
output, nor is there an ARM Cortex-M `audiomixer` yet. The full
example ran out of memory while loading the native mixer and engine
together, so PSRAM capacity alone is insufficient for this setup.

Build with a MicroPython v1.29.0 checkout and `pyelftools` and `ar` installed:

```sh
make -C natmod MPY_DIR=/path/to/micropython ARCH=x64
```

The x64 build uses the host compiler; `ARCH=xtensawin` needs Espressif's
Xtensa toolchain, `ARCH=rv32imc` a RISC-V GCC, and `ARCH=armv7emsp`
`arm-none-eabi-gcc`. A `picotts` package folder or `picotts.py` earlier on the
module path takes precedence over the compiled wrapper. Each
[release](https://github.com/PyDevices/picotts/releases) carries the native
files.

## On a desktop

CPython on Windows, Linux and macOS speaks with the same engine and voice.
Install the desktop stack and the audio modules, and the code above runs as
it is:

```bash
pip install omnipython-desktop omnipython-audiodsp
```

The `omnipython-audiodsp` wheel carries `picotts` and the en-US voice files, so
there is nothing to copy and no download when it speaks.

## Why the voice is a file

The voice lives on the filesystem, not in its own flash partition and not in
the firmware image. A partition would change the board's partition table,
which moves or shrinks the filesystem, and every board's table differs. In the
image it would add 1.43 MB to an app slot that is often nearly full. As files
it installs like any package, the firmware stays the same for every language,
and nothing about the board changes. The cost is that `TTS()` reads the files
into PSRAM, which takes a moment once, and the engine reads them there.

## API

The same as `adafruit_picotts`: `TTS(audio, *, voice_dir=None)`, then
`say(text, *, wait=True, interrupt=False)`, `update()` after
`say(..., wait=False)`, `stop()`, `deinit()`, the `rate` (words per minute,
default 150), `pitch` (0.5 to 2.0), `volume` (0.0 to 1.0) and `voice`
properties, `voices`, `speaking` and `sample_rate`. `voice_dir` is the one
addition.

Underneath is the C module `_picotts`: `Engine(ta, sg, memory)` renders text
to samples with `start(text)`, `render(buffer)`, `speaking`, `stop()` and
`deinit()`, for when you want the samples themselves (to save a WAV, or feed
your own player). [`tests/test_picotts.py`](tests/test_picotts.py) uses it
that way.

## Build it into firmware

picotts is a MicroPython user C module, and this repository is its folder.
Clone it, then name it in `USER_C_MODULES`:

```bash
make -C micropython/ports/esp32 submodules BOARD=ESP32_GENERIC_S3
make -C micropython/ports/esp32 BOARD=ESP32_GENERIC_S3 BOARD_VARIANT=SPIRAM_OCT \
    USER_C_MODULES="$PWD/picotts"
```

The unix port builds it the same way, for trying it on a PC:

```bash
make -C micropython/ports/unix submodules
make -C micropython/ports/unix USER_C_MODULES="$PWD/picotts"
```

## Tests

[`tests/test_picotts.py`](tests/test_picotts.py) renders speech with the real
voice files and checks the API around it, on a MicroPython with picotts or on
CPython with the `_picotts` extension.
[`tests/fetch_voice.py`](tests/fetch_voice.py) downloads the voice files
first. From this folder:

```bash
python3 tests/fetch_voice.py /tmp/voice
MICROPYPATH=py micropython -X heapsize=12M tests/test_picotts.py /tmp/voice
```

[`tests/test_markup_bounds.c`](tests/test_markup_bounds.c) checks the engine's
tokenizer stays inside its buffers; CI builds it with the address and
undefined-behaviour sanitizers.

## Licence

The engine is SVOX AG's, under the Apache License 2.0, and so are the voice
files. [NOTICE](NOTICE) lists where every file came from;
[third_party/svox/ORIGIN.txt](third_party/svox/ORIGIN.txt) lists every change
made to the engine on its way here.

OmniPython is made by [PyDevices](https://pydevices.com).
