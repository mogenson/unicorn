STA_IF: int = 0

STAT_IDLE: int = 0
STAT_CONNECTING: int = 1
STAT_GOT_IP: int = 3
STAT_CONNECT_FAIL: int = -1
STAT_NO_AP_FOUND: int = -2
STAT_WRONG_PASSWORD: int = -3


class WLAN:
    """Mock MicroPython WLAN interface."""

    def __init__(self, interface: int) -> None:
        self._active = False
        self._connected = False

    def active(self, state: bool | None = None) -> bool:
        if state is not None:
            self._active = state
        return self._active

    def connect(self, ssid: str, password: str) -> None:
        self._connected = True

    def disconnect(self) -> None:
        self._connected = False

    def isconnected(self) -> bool:
        return self._connected

    def status(self) -> int:
        return STAT_GOT_IP if self._connected else STAT_IDLE

    def ipconfig(self, key: str) -> tuple:
        if key == "addr4":
            return ("192.168.1.100", "255.255.255.0")
        if key == "addr6":
            return (("::1", 0, 0),)
        return ()
