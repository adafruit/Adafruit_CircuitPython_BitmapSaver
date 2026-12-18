# SPDX-FileCopyrightText: 2023 DJDevon3
# SPDX-License-Identifier: MIT
"""Screenshot on a 3.5" TFT Featherwing (integrated SD Card)"""
# pylint:disable=invalid-name

import sys

import adafruit_sdcard
import board
import digitalio
import displayio
import fourwire
import storage
import supervisor
from adafruit_hx8357 import HX8357

from adafruit_bitmapsaver import save_pixels

# Release any display and its resources kept from an earlier run.
if sys.implementation.version[0] < 11:
    displayio.release_displays()
elif supervisor.runtime.display:
    supervisor.runtime.display.deinit()

# 3.5" TFT Featherwing is 480x320 pixels
DISPLAY_WIDTH = 480
DISPLAY_HEIGHT = 320

TAKE_SCREENSHOT = False  # Set to True to take a screenshot

# Initialize SPI Bus
spi = board.SPI()

# Initialize TFT Featherwing Display
tft_cs = board.D9
tft_dc = board.D10
display_bus = fourwire.FourWire(spi, command=tft_dc, chip_select=tft_cs)
display = HX8357(display_bus, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT)
# Show the REPL and errors on this display.
if sys.implementation.version[0] >= 11:
    supervisor.runtime.display = display

if TAKE_SCREENSHOT:
    # Initialize SD Card & Mount Virtual File System
    cs = digitalio.DigitalInOut(board.D5)
    sdcard = adafruit_sdcard.SDCard(spi, cs)
    vfs = storage.VfsFat(sdcard)
    virtual_root = "/sd"  # /sd is root dir of SD Card
    storage.mount(vfs, virtual_root)

    print("Taking Screenshot... ")
    save_pixels("/sd/screenshot.bmp", display)
    print("Screenshot Saved")
    storage.umount(vfs)
    print("SD Card Unmounted")  # Do not remove SD card until unmounted
