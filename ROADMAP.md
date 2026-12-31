# Roadmap

Work here follows bug reports and requests, so if something is broken or
missing for you, open an
[issue](https://github.com/PyDevices/picotts/issues).

## Planned

- A native build for Cortex-M0+ chips such as the RP2040 (`armv6m`),
  published once it passes on a board with stock MicroPython.
- Speech out of the speaker on stock MicroPython. The engine runs there, but
  stock `machine.I2S` can't drive the master clock some codecs need.
- `TTS()` names PSRAM as the problem when memory runs short in the native
  build too; there `_picotts.psram()` can't tell and returns -1.
- A native ESP32-S3 build that loads on boards whose largest free block of
  executable memory is under 145 KB, such as the FeatherS3 on stock firmware.
