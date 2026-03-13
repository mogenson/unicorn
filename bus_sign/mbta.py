import asyncio
import time
import json

import aiohttp
import time_utils

from micropython import const
from picographics import PicoGraphics
from galactic import GalacticUnicorn


URL = const(
    "https://api-v3.mbta.com/predictions?page[limit]=1&filter[stop]={}&filter[route]={}"
)
WRAP = const(-1)
SCALE = const(1)
X = const(15)
W = const(53)
TEN = const(600)


class MBTA:
    def __init__(
        self, route: str, stop: int, y: int, gfx: PicoGraphics, board: GalacticUnicorn
    ):
        self.route = route
        self.stop = stop
        self.y = y
        self.gfx = gfx
        self.board = board
        self.white = gfx.create_pen_hsv(0.0, 0.0, 1.0)
        self.black = gfx.create_pen_hsv(0.0, 0.0, 0.0)
        self.yellow = gfx.create_pen_hsv(60 / 360, 1.0, 1.0)
        self.cyan = gfx.create_pen_hsv(180 / 360, 1.0, 1.0)

    async def fetch(self):
        async with aiohttp.ClientSession() as session:
            async with session.get(URL.format(self.stop, self.route)) as response:
                if response.status != 200:
                    print(f"Failed to fetch, status: {response.status}")
                    return None
                content = await response.text()
                return json.loads(content)

    def draw(self, hour: int, minute: int, delta: int):
        print(f"{self.route} bus {hour}:{minute:02} in {delta} min")
        self.gfx.set_pen(self.yellow)
        self.gfx.text(self.route, 0, self.y, WRAP, SCALE)
        self.gfx.set_pen(self.white)
        self.gfx.text(f"{hour}:{minute:02}", X, self.y, WRAP, SCALE)
        self.gfx.set_pen(self.cyan)
        delta_text = f"{delta}m"
        width = self.gfx.measure_text(delta_text, SCALE)
        self.gfx.text(delta_text, W - width, self.y, WRAP, SCALE)
        self.board.update(self.gfx)

    async def run(self):
        while True:
            json = await self.fetch()
            if not json:
                await asyncio.sleep(TEN)
                continue
            timestamp = json.get("data")[0].get("attributes").get("arrival_time")
            print(f"timestamp: {timestamp}")
            (hour, minute, then) = time_utils.parse_iso8601(timestamp)
            now = time.time()
            print(f"then: {then} now: {now}")
            delta = max(int(then - now) // 60, 0)  # duration in minutes
            self.draw(hour, minute, delta)
            wait = max(delta * 30, 60)
            print(f"sleeping for {wait} s")
            await asyncio.sleep(wait)
