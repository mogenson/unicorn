import asyncio
import time

import aiohttp
import time_utils

from micropython import const
from picographics import PicoGraphics


URL = const(
    "https://api-v3.mbta.com/predictions?page[limit]=1&filter[stop]={}&filter[route]={}"
)
WRAP = const(-1)
SCALE = const(1)
X = const(13)
W = const(54)
TEN = const(600)


class MBTA:
    def __init__(self, route: str, stop: int, y: int, gfx: PicoGraphics):
        self.route = route
        self.stop = stop
        self.y = y
        self.gfx = gfx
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
                return content.json()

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

    async def run(self):
        while True:
            json = await self.fetch()
            if not json:
                await asyncio.sleep(TEN)
                continue
            timestamp = json.get("data")[0].get("attributes").get("arrival_time")
            (hour, minute, then) = time_utils.parse_iso8601(timestamp)
            now = time_utils.get_time()
            delta = then - now // 60
            self.draw(hour, minute, delta)
            asyncio.sleep(max(delta * 30, 60))
