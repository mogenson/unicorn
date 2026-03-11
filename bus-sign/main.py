import asyncio
import machine
import ntptime
import time

import time_utils

from ezwifi import EzWiFi
from galactic import GalacticUnicorn
from mbta import MBTA
from micropython import const
from picographics import DISPLAY_GALACTIC_UNICORN as DISPLAY
from picographics import PicoGraphics


async def lux_task(board):
    while True:
        asyncio.sleep(10)
        lux = board.light()
        brightness = lux / 500
        brightness = max(min(brightness, 1.0), 0.1)
        board.set_brightness(brightness)


async def main():
    board = GalacticUnicorn()
    if machine.USB_VCP().isconnected():
        print("press A button to continue")
        while not board.is_pressed(GalacticUnicorn.SWITCH_A):
            asyncio.sleep(0.1)

    # connect wifi
    wifi = EzWiFi(verbose=True)
    if await wifi.connect():
        print(f"Connected: {wifi.ipv4()}")
    else:
        print("WiFi connection failed")
        return

    # set time
    ntptime.settime()
    t = time.mktime(time_utils.get_time())
    print("Time is: {:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(*t[:6]))

    # erase screen
    gfx = PicoGraphics(DISPLAY)
    gfx.set_font("bitmap6")
    gfx.set_pen(gfx.create_pen(0, 0, 0))
    gfx.clear()

    teele_sq = const(2576)
    bus_87 = MBTA("87", teele_sq, -1, gfx)
    bus_88 = MBTA("88", teele_sq, 5, gfx)

    await asyncio.gather(bus_87.run(), bus_88.run(), lux_task(board))


asyncio.run(main())
