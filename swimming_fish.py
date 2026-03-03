import os
import time

fish = r"""
          _.-=-._     .-, 
       .-"       "-.  \_/)
     .'  __..---..__'.  /
    /  .'  _     _  '.  |
   /  /   (o)   (o)   \ |
  |  |      .-_.      | |
  |  |    .'   '.     | |
   \  \  /  .-.  \   / /
    '._'-.  \_/  .-'_.'
        '-._   _.-'
            """
# On "ferme" le poisson avec la queue :)
tail = r"><((('>"

frames = [
    fish + "\n" + " " * 0 + tail,
    fish + "\n" + " " * 2 + tail,
    fish + "\n" + " " * 4 + tail,
    fish + "\n" + " " * 2 + tail,
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

try:
    for _ in range(20):  # nombre de frames
        for f in frames:
            clear()
            print(f)
            time.sleep(0.08)
except KeyboardInterrupt:
    clear()
    print("Poisson parti nager 🐟")