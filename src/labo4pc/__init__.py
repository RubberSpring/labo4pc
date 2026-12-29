from labo4pc.utils import *
import tomllib
from time import sleep
import pyvjoystick.vjoy as vjoy


def main() -> None:
    print("labo4pc version 0.1.0")
    with open("config.toml", "rb") as f:
        config = tomllib.load(f)
    print("loaded config")

    delay = config["general"]["tick_delay"] / 1000
    cap = Capturer("SysDVR-Client")
    print("started window capture")
    con = vjoy.VJoyDevice(1)
    print("vJoy device started")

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

if __name__ == "__main__":
    main()