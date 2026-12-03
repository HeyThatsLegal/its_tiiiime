import os
import sys
import time
import random
from playsound3 import playsound

args = sys.argv[1:]

if '-h' in args or '--help' in args:
    print("Usage: python3 its_tiiiime.py [-h] [-v]")
    print("Options:")
    print('  -h, --help   Show this help message and exit')
    print('  -q  --quiet  quiet mode (does not show "Playing [file]" output in terminal)')
    print('flags must be space-separated')
    sys.exit(0)

folder = "./source"
sounds = [f for f in os.listdir(folder) if f.endswith((".mp3"))]

time_lowerbound = float(input("Choose a lower bound for how often a sound could play (in seconds): "))
time_upperbound = float(input("Upper bound?: "))

print("Script running...")
while True:
    time.sleep(random.uniform(time_lowerbound, time_upperbound))
    chosen_sound = os.path.join(folder, random.choice(sounds))
    if not ('-q' in args or '--quiet' in args):
        print(f"Playing {chosen_sound}")
    playsound(chosen_sound)