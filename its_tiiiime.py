import os
import time
import random
import argparse

from playsound3 import playsound

parser = argparse.ArgumentParser(
    description = "Randomly play .mp3 soundbites at random intervals in seconds (default soundbites from: Mariah Carey 'All I Want For Christmas Is You')"
)

parser.add_argument("-q", "--quiet", action="store_true", help="Supress sound playback output in terminal")
parser.add_argument("--min", type=float, help="Minimum delay between soundbites in seconds")
parser.add_argument("--max", type=float, help="Maximum delay between soundbites in in seconds")
parser.add_argument("-d", "--dir", type=str, default="./source", help="Use a custom .mp3 soundbite directory (default: %(default)s)")

args = parser.parse_args()

folder = args.dir
sounds = [f for f in os.listdir(folder) if f.endswith((".mp3"))]

time_lowerbound = args.min
time_upperbound = args.max

if time_lowerbound is None:
    time_lowerbound = float(input("Lower bound (seconds): "))

if time_upperbound is None:
    time_upperbound = float(input("Upper bound (seconds): "))

print(f"Playing from directory `{folder}` with min delay {time_lowerbound} secs and max delay {time_upperbound} secs. Press Ctrl+C to quit.")
try:
    while True:
        time.sleep(random.uniform(time_lowerbound, time_upperbound))
        chosen_sound = os.path.join(folder, random.choice(sounds))
        if not args.quiet:
            print(f"Playing {chosen_sound}")
        playsound(chosen_sound)
except KeyboardInterrupt:
    print("\nExiting...")