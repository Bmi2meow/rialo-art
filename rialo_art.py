# -*- coding: utf-8 -*-
"""
Rialo ASCII Art Animations
--------------------------
Fun ASCII animations for the Rialo project:
- 🐶🐱 Dog & Cat playing with the Rialo ball
- ✨ Blinking Rialo logo
- ❤️ Heart animation
"""

import time
import os
from colorama import Fore, Style, init

# Initialize Colorama (for Windows too)
init(autoreset=True)

# Logo Rialo (used as the ball)
BALL = Fore.YELLOW + "[ RIALO ⚪ ]" + Style.RESET_ALL

# ASCII art: Dog
DOG = r"""
   __
o-''|\_____/)
 \_/|_)     )
    \  __  /
    (_/ (_/ 
"""

# ASCII art: Cat
CAT = r"""
 /\_/\  
( o.o ) 
 > ^ <  
"""

# Clear screen
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Animation: Dog & Cat play with Rialo ball
def play_dog_cat():
    frames = [
        f"{DOG}\n     {BALL}\n{CAT}",
        f"{DOG}\n{BALL}\n     {CAT}",
    ]
    try:
        while True:
            for frame in frames:
                clear()
                print(Fore.CYAN + "🐶 Dog & 🐱 Cat play with the Rialo Ball!\n" + Style.RESET_ALL)
                print(frame)
                time.sleep(0.6)
    except KeyboardInterrupt:
        clear()
        print("Exited Dog & Cat animation 🎬")

# Animation: Blinking Rialo logo
def play_blink_logo():
    try:
        while True:
            clear()
            print(Fore.GREEN + "[ RIALO ⚪ ]" + Style.RESET_ALL)
            time.sleep(0.5)
            clear()
            print(Fore.MAGENTA + "[ RIALO ⚪ ]" + Style.RESET_ALL)
            time.sleep(0.5)
    except KeyboardInterrupt:
        clear()
        print("Exited Blinking Logo animation 🎬")

# Animation: Heart
def play_heart():
    HEART = Fore.RED + r"""
     **     **
    ****   ****
   ****** ******
   *************
    ***********
     *********
      *******
       *****
        ***
         *
    """ + Style.RESET_ALL

    try:
        while True:
            clear()
            print("❤️  Love from Rialo ❤️\n")
            print(HEART)
            time.sleep(1)
    except KeyboardInterrupt:
        clear()
        print("Exited Heart animation 🎬")

# Main menu
def main_menu():
    while True:
        clear()
        print(Fore.CYAN + "=== Rialo ASCII Art Animations ===" + Style.RESET_ALL)
        print("1. 🐶🐱 Dog & Cat play with Rialo Ball")
        print("2. ✨ Blinking Rialo Logo")
        print("3. ❤️ Heart Animation")
        print("0. ❌ Exit")

        choice = input("\nSelect an option (0-3): ").strip()

        if choice == "1":
            play_dog_cat()
        elif choice == "2":
            play_blink_logo()
        elif choice == "3":
            play_heart()
        elif choice == "0":
            print("Bye bye 👋")
            break
        else:
            print("⚠️ Invalid choice! Please try again.")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
