from labo4pc.utils import *
import tomllib
from time import sleep
import pyvjoystick.vjoy as vjoy


def main() -> None:
    with open("config.toml", "rb") as f:
        config = tomllib.load(f)

    delay = config["general"]["tick_delay"] / 1000
    cap = Capturer("SysDVR-Client")
    con = vjoy.VJoyDevice(1)

    print("tracker connected")
    while True:
        frame = capture_frame(cap)

        con.set_axis(
            vjoy.HID_USAGE.X,
            32768 - map_value(get_progress(frame, config["coords"]["steer"])),
        )
        con.set_axis(
            vjoy.HID_USAGE.Z, map_value(get_progress(frame, config["coords"]["brakes"]))
        )
        con.set_axis(
            vjoy.HID_USAGE.Y, map_value(get_progress(frame, config["coords"]["thurst"]))
        )

        sleep(delay)
