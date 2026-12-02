import os
import time
import random
from playsound3 import playsound

folder = "./source"
sounds = [f for f in os.listdir(folder) if f.endswith((".mp3", ".wav"))]

while True:
    time.sleep(random.randint(5, 15)) # change this to a bigger value, this is just for testing
    chosen_sound = os.path.join(folder, random.choice(sounds))
    print(f"Playing {chosen_sound}")
    playsound(chosen_sound)
