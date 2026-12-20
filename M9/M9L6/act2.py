import time
from colorama import Fore, Style, init

init(autoreset=True)

def bits(n, width=8):
    return format(n & ((1 << width) - 1), f"0{width}b")

def title(text):
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 70 + "╗")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + f"║{text.center(70)}║")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 70 + "╝")
    time.sleep(1)

def section(text):
    print("\n" + Fore.YELLOW + Style.BRIGHT + f"▶ {text}")
    time.sleep(0.5)
    print(Fore.YELLOW + "─" * 52)
    time.sleep(0.5)

title("Phone Keypad")

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursion to count all possible letter combinations for a sequence of phone keypad digits by multiplying the number of choices at each step...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX  + f"")

title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")