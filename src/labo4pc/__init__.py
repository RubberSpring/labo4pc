from labo4pc.utils import *
import tomllib
import socket
from time import sleep


def main() -> None:
	with open("config.toml", "rb") as f:
		config = tomllib.load(f)

	sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
	addr = (config["general"]["server_addr"], config["general"]["server_port"])
	delay = config["general"]["tick_delay"] / 1000
	cap = Capturer("SysDVR-Client")

	print("connected to server")
	while True:
		frame = capture_frame(cap)
		analogs = [
			32768 - map_value(get_progress(frame, config["coords"]["steer"])),
			map_value(get_progress(frame, config["coords"]["brakes"])),
			map_value(get_progress(frame, config["coords"]["thurst"])),
			map_value(get_progress(frame, config["coords"]["levers"]["left"]["angle"])),
			map_value(
				get_progress(frame, config["coords"]["levers"]["right"]["angle"])
			),
			map_value(get_progress(frame, config["coords"]["plane"]["left"])),
			map_value(get_progress(frame, config["coords"]["plane"]["right"])),
			map_value(get_progress(frame, config["coords"]["plane"]["up"])),
			map_value(get_progress(frame, config["coords"]["plane"]["down"])),
		]
		digitals = [
			is_on(frame, config["coords"]["levers"]["left"]["knob"]["fwd"]),
			is_on(frame, config["coords"]["levers"]["left"]["knob"]["bck"]),
			is_on(frame, config["coords"]["levers"]["right"]["knob"]["fwd"]),
			is_on(frame, config["coords"]["levers"]["right"]["knob"]["bck"]),
			is_on(frame, config["coords"]["plane"]["trigger"]),
			is_on(frame, config["coords"]["key"]["primary"]),
			is_on(frame, config["coords"]["key"]["secondary"]),
		]

		packet = pack(analogs, digitals)

		sock.sendto(packet, addr)

		sleep(delay)
