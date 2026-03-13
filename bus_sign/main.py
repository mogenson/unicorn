import asyncio
import machine
import time

import time_utils

from ezwifi import EzWiFi
from galactic import GalacticUnicorn
from mbta import MBTA
from micropython import const
from picographics import DISPLAY_GALACTIC_UNICORN
from picographics import PicoGraphics

TEELE_SQ = const(2576)


async def lux_task(gfx, board):
    while True:
        await asyncio.sleep(10)
        lux = board.light()
        brightness = lux / 500
        brightness = max(min(brightness, 1.0), 0.1)
        board.set_brightness(brightness)
        board.update(gfx)


def usb_connected() -> bool:
    return bool(machine.mem32[0x50110000 + 0x50] & (1 << 16))


async def main():
    board = GalacticUnicorn()
    if usb_connected():
        print("press A button to continue")
        while not board.is_pressed(GalacticUnicorn.SWITCH_A):
            await asyncio.sleep(0.1)

    # connect wifi
    wifi = EzWiFi(verbose=True)
    if await wifi.connect():
        print(f"Connected: {wifi.ipv4()}")
    else:
        print("WiFi connection failed")
        return

    # set time
    time_utils.set_local_time()
    t = time.localtime()
    print("Time is: {:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(*t[:6]))

    # erase screen
    gfx = PicoGraphics(DISPLAY_GALACTIC_UNICORN)
    gfx.set_font("bitmap6")
    gfx.set_pen(gfx.create_pen(0, 0, 0))
    gfx.clear()
    board.update(gfx)

    bus_87 = MBTA("87", TEELE_SQ, -1, gfx, board)
    bus_88 = MBTA("88", TEELE_SQ, 5, gfx, board)

    await asyncio.gather(bus_87.run(), bus_88.run(), lux_task(gfx, board))


asyncio.run(main())
