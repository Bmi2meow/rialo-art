import time
import os
from colorama import Fore, Style, init

# Khởi tạo màu cho Windows
init(autoreset=True)

# Logo Rialo (dùng làm bóng)
BALL = Fore.YELLOW + "[ RIALO ⚪ ]" + Style.RESET_ALL

# ASCII art chú chó
DOG = r"""
   __
o-''|\_____/)
 \_/|_)     )
    \  __  /
    (_/ (_/ 
"""

# ASCII art chú mèo
CAT = r"""
 /\_/\  
( o.o ) 
 > ^ <  
"""

# Hiệu ứng clear màn hình
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Animation: Chó & mèo ném bóng
def play_dog_cat():
    frames = [
        f"{DOG}\n     {BALL}\n{CAT}",
        f"{DOG}\n{BALL}\n     {CAT}",
    ]
    try:
        while True:
            for frame in frames:
                clear()
                print(Fore.CYAN + "🐶 Dog & 🐱 Cat play with Rialo Ball!\n" + Style.RESET_ALL)
                print(frame)
                time.sleep(0.6)
    except KeyboardInterrupt:
        clear()
        print("Thoát animation Dog & Cat 🎬")

# Animation: Logo nhấp nháy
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
        print("Thoát animation Blink Logo 🎬")

# Animation: Trái tim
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
        print("Thoát animation Heart 🎬")

# Menu chính
def main_menu():
    while True:
        clear()
        print(Fore.CYAN + "=== Rialo ASCII Art Animations ===" + Style.RESET_ALL)
        print("1. 🐶🐱 Dog & Cat play with Rialo Ball")
        print("2. ✨ Blink Rialo Logo")
        print("3. ❤️ Heart Animation")
        print("0. ❌ Exit")

        choice = input("\nChọn hiệu ứng (0-3): ")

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
            print("⚠️ Lựa chọn không hợp lệ!")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
