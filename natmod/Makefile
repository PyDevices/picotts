# Build picotts's engine as a native .mpy: make MPY_DIR=<micropython checkout> ARCH=x64
# SPDX-License-Identifier: MIT

# `make clean` needs MPY_DIR too: the build rules come from MicroPython.
ifeq ($(strip $(MPY_DIR)),)
$(error Set MPY_DIR to a MicroPython v1.29.0 checkout: make MPY_DIR=/path/to/micropython ARCH=x64)
endif

ARCH ?= x64
MOD = _picotts
SRC = picotts_libc.c picotts_natmod.c $(notdir $(wildcard ../third_party/svox/*.c))
vpath %.c ../third_party/svox

# The shared build kit, cloned here at the pinned tag on the first build.
# Set NATMOD_DIR to use a checkout of your own.
NATMOD_KIT_REF ?= v0.1.0
NATMOD_DIR ?= $(CURDIR)/.natmod-$(NATMOD_KIT_REF)/natmod
NATMOD_LIBM = 1
NATMOD_CONFIG =
NATMOD_BINDINGS = ../src/modpicotts.c
NATMOD_BINDING_OBJ = picotts_natmod.o
NATMOD_GLOBALS = picotts_module_globals_table
CFLAGS += -I../third_party/svox -DPICO_PLATFORM=PICO_CIRCUITPY -DPICOTTS_NATMOD -fno-builtin
CFLAGS += -Wno-unused-function -Wno-unused-but-set-variable -Wno-sign-compare

# The clone rule below must not become the default goal.
.DEFAULT_GOAL := all

$(NATMOD_DIR)/natmod.mk:
	git clone --quiet --depth 1 --branch $(NATMOD_KIT_REF) https://github.com/PyDevices/micropython-natmod $(dir $(NATMOD_DIR))
include $(NATMOD_DIR)/natmod.mk
