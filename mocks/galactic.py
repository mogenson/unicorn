from picographics import PicoGraphics


class GalacticUnicorn:
    """Mock Pimoroni Galactic Unicorn board driver."""

    WIDTH: int = 53
    HEIGHT: int = 11

    SWITCH_A: int = 0
    SWITCH_B: int = 1
    SWITCH_C: int = 2
    SWITCH_D: int = 3
    SWITCH_BRIGHTNESS_UP: int = 4
    SWITCH_BRIGHTNESS_DOWN: int = 5
    SWITCH_VOLUME_UP: int = 6
    SWITCH_VOLUME_DOWN: int = 7
    SWITCH_SLEEP: int = 8

    def __init__(self) -> None:
        self._brightness: float = 0.5

    def light(self) -> float:
        return 250.0

    def set_brightness(self, level: float) -> None:
        self._brightness = level

    def is_pressed(self, button: int) -> bool:
        return False

    def update(self, graphics: PicoGraphics) -> None:
        pass
