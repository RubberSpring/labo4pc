import numpy as np
from typing import Any
from wgcapture import Capturer


def map_value(value: int) -> int:
    return int(value * 32768 / 255)


def capture_frame(capturer: Capturer) -> np.typing.NDArray[Any]:
    return capturer.grab()


def is_on(frame: np.typing.NDArray[Any], config_key: list[int]) -> bool:
    return (frame[config_key[1], config_key[0]] == 255).all()


def get_progress(frame: np.typing.NDArray[Any], config_key: list[int]) -> int:
    x_start = config_key[0]
    x_end = config_key[1]
    y = config_key[2]

    width = x_end - x_start

    if width <= 0:
        return 0

    row = frame[y, x_start:x_end]

    non_white = np.any(row != 255, axis=1)
    indices = np.flatnonzero(non_white)

    filled = indices[0] if indices.size else width

    return (filled * 255 + width // 2) // width
