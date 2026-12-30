# Copyright (c): FishFeel Studios/SuperSuperCCYT
# Original Owner: FishFeel Studios/SuperSuperCCYT
# Game: Fishing Frenzy

import os
import sys
import time
import shutil
import random
import urllib.request
from pathlib import Path

os.system("cls" if os.name == "nt" else "clear")
print("Loading...")


def update_game():
    os.system("cls" if os.name == "nt" else "clear")
    print("Checking for updates...")

    url = "https://raw.githubusercontent.com/SuperSuperCCYT/Fishing-Frenzy/main/Fishing%20Frenzy.py"

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Fishing-Frenzy-Updater/1.0"}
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

        os.system("cls" if os.name == "nt" else "clear")
        print("Update installed! Restarting...")
        time.sleep(3)
        os.execv(sys.executable, [sys.executable] + sys.argv)

    except (OSError, SyntaxError, ValueError) as error:
        os.system("cls" if os.name == "nt" else "clear")
        print("Update failed:", error)
        time.sleep(3)


def wait_for_start():
    os.system("cls" if os.name == "nt" else "clear")
    print("Fishing Frenzy V1.0.2")
    print("Press any button to start")

    if sys.platform.startswith("win"):
        import msvcrt
        msvcrt.getch()
    else:
        input()


def Game():
    total_fish = 0  # Keeps track of all fish caught

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"Total fish caught: {total_fish}")
        print("Waiting for fish...")
        time.sleep(2)

        os.system("cls" if os.name == "nt" else "clear")
        print("Fish found, press ENTER to attempt to get it!")
        input()

        chance = random.randint(1, 2)

        if chance == 1:
            total_fish += 1
            os.system("cls" if os.name == "nt" else "clear")
            print("You caught a fish!")
            time.sleep(2)
        else:
            os.system("cls" if os.name == "nt" else "clear")
            print("The fish got away, you're kinda clumsy I guess")
            time.sleep(2)

        print(f"Total fish caught: {total_fish}")
        play_again = input("\nPress ENTER to play again, press Q to end: ")
        if play_again.lower() == "q":
            break


if __name__ == "__main__":
    update_game()
    wait_for_start()
    Game()
