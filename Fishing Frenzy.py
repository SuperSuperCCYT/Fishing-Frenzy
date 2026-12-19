#Copyright (c): FishFeel Studios/SuperSuperCCYT
#Original Owner: FishFeel Studios/SuperSuperCCYT
#Game: (name)

import os
import sys
import time
import shutil
import urllib.request
from pathlib import Path


def update_game():
	print("Checking for updates...")

	url = "https://raw.githubusercontent.com/SuperSuperCCYT/For-a-new-game/main/Game.py"

	try:
		request = urllib.request.Request(
			url,
			headers={"User-Agent": "Game-Updater/1.0"}
		)

		with urllib.request.urlopen(request, timeout=15) as response:
			newest = response.read()

		file = Path(__file__).resolve()
		current = file.read_bytes()

		if not newest.strip():
			raise ValueError("Downloaded file is empty.")

		compile(newest, str(file), "exec")

		if current.replace(b"\r\n", b"\n") == newest.replace(b"\r\n", b"\n"):
			print("No updates available.")
			time.sleep(3)
			return

		shutil.copy2(file, str(file) + ".bak")

		temp = file.with_name(file.name + ".tmp")
		temp.write_bytes(newest)
		os.replace(temp, file)

		print("Update installed! Restarting...")
		time.sleep(3)
		os.execv(sys.executable, [sys.executable] + sys.argv)

	except (OSError, SyntaxError, ValueError) as error:
		print("Update failed:", error)
		time.sleep(3)

from subprocess import run

run(["cmd", "/c", "cls"] if os.name == "nt" else ["clear"], check=False)

print("Fishing Frenzy V1.0.0")
print("Press any button to start")

if sys.platform.startswith('win'):
	import msvcrt
	
	def Game():
			import sys
			import os
			
			os.system("cls")
			print("Waiting for fish...")
			time.sleep(2)

