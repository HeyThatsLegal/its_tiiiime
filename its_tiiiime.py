import os
import time
import random
from playsound3 import playsound

folder = "./source"
sounds = [f for f in os.listdir(folder) if f.endswith((".mp3"))]

time_lowerbound = float(input("Choose a lower bound for how often a sound could play (in seconds): "))
time_upperbound = float(input("Upper bound?: "))

print("Script running...")
while True:
    time.sleep(random.uniform(time_lowerbound, time_upperbound))
    chosen_sound = os.path.join(folder, random.choice(sounds))
    print(f"Playing {chosen_sound}")
    playsound(chosen_sound)