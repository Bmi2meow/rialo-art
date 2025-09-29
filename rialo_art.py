import time
import os

# Logo Rialo dưới dạng bóng
BALL = "[ RIALO ⚪ ]"

# ASCII art chú chó và mèo
DOG = r"""
   __
o-''|\_____/)
 \_/|_)     )
    \  __  /
    (_/ (_/ 
"""

CAT = r"""
 /\_/\  
( o.o ) 
 > ^ <  
"""

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def play_animation():
    frames = [
        f"{DOG}\n     {BALL}\n{CAT}",
        f"{DOG}\n{BALL}\n     {CAT}",
        f"{DOG}\n     {BALL}\n{CAT}",
        f"{DOG}\n{BALL}\n     {CAT}",
    ]
    for i in range(3):  # lặp 3 lần
        for frame in frames:
            clear()
            print(frame)
            time.sleep(0.5)

if __name__ == "__main__":
    play_animation()
