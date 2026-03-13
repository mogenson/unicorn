DISPLAY_GALACTIC_UNICORN: int = 0


class PicoGraphics:
    """Mock Pimoroni PicoGraphics display driver."""

    def __init__(self, display: int = 0) -> None:
        self._pen: int = 0
        self._font: str = "bitmap6"

    def create_pen(self, r: int, g: int, b: int) -> int:
        return (r << 16) | (g << 8) | b

    def create_pen_hsv(self, h: float, s: float, v: float) -> int:
        return hash((h, s, v)) & 0xFFFFFF

    def set_pen(self, pen: int) -> None:
        self._pen = pen

    def set_font(self, font: str) -> None:
        self._font = font

    def clear(self) -> None:
        pass

    def text(self, text: str, x: int, y: int, wrap: int = -1, scale: int = 1) -> None:
        pass

    def measure_text(self, text: str, scale: int = 1) -> int:
        return len(text) * 6 * scale

    def update(self) -> None:
        pass
