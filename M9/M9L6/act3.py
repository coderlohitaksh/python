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

title("Recursion Trees")

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursive branching to count all possible paths through a grid when movement is allowed only to the right or down, showing how the recursion tree grows quickly...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX  + f"")

title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")