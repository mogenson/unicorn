class _Mem32:
    """Mock MicroPython mem32 memory-mapped register access."""

    def __init__(self):
        self._data = {}

    def __getitem__(self, addr):
        return self._data.get(addr, 0)

    def __setitem__(self, addr, value):
        self._data[addr] = value


mem32 = _Mem32()


class RTC:
    """Mock MicroPython Real-Time Clock."""

    def datetime(self, dt=None):
        if dt is None:
            return (2026, 1, 1, 3, 0, 0, 0, 0)
        self._datetime = dt


class USB_VCP:
    """Mock MicroPython USB Virtual Comm Port."""

    def isconnected(self) -> bool:
        return False
