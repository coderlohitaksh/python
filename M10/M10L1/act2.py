import time
from colorama import Fore, Style, init
import array as arr

init(autoreset=True)

def bits(n, width=8):
    return format(n & ((1 << width) - 1), f"0{width}b")

def title(text):
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 50 + "╗")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + f"║{text.center(50)}║")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 50 + "╝")
    time.sleep(1)

def section(text):
    print("\n" + Fore.YELLOW + Style.BRIGHT + f"▶ {text}")
    time.sleep(0.5)
    print(Fore.YELLOW + "─" * 52)
    time.sleep(0.5)

title("Maximum Array Minimum")

num1 = (int, input(Fore.LIGHTMAGENTA_EX + f"\n "))
time.sleep(0.5)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python finds the maximum and minimum elements in an array...... ")
time.sleep(2)

time.sleep(1)
title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")