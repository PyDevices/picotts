# Roadmap

Work here follows bug reports and requests, so if something is broken or
missing for you, open an
[issue](https://github.com/PyDevices/picotts/issues).

## Planned

- Native builds for RISC-V and ARM chips, each published once it passes on a
  board with stock MicroPython. The ARM builds first need a fix in the engine,
  which stores a negative status in an enum that ARM compilers keep unsigned.
