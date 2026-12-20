# TODO: Import datetime, Path, and random
from datetime import datetime
from pathlib import Path
import random

# TODO: Build the path to data/attendees.txt next to this file with Path(__file__).parent
attendees = Path (__file__).parent
names_file = attendees / "data" / "attendees.txt"


# TODO: Read the names, one per line
names = ["Maine","Joan","Regina","Romel"]


# TODO: Pick one random winner
print(random.choice(names))


# TODO: Print "2026-12-16 10:42 Winner: Carla Diaz" with the current date and time
now = datetime.now()
print(now)
print(now,"Winner:",random.choice(names),"with the current date and time.")
