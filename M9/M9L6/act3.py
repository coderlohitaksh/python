import time
from colorama import Fore, Style, init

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

def paths(m, n):
    if m == 1 or n == 1:
        return 1
    return paths(m - 1, n) + paths(m, n - 1)

title("Recursion Trees")

num1 , num2 = map(int, input(f"{Fore.LIGHTMAGENTA_EX}\nEnter two numbers to be in which grid it should be seperated by spaces : ").split())
time.sleep(0.5)
num3 , num4 = map(int, input(f"{Fore.LIGHTMAGENTA_EX}Enter another sets of two numbers to be in which grid it should be seperated by spaces : ").split())
time.sleep(0.5)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursive branching to count all possible paths through a grid when movement is allowed only to the right or down,      showing how the recursion tree grows quickly...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX + f"\nThe paths in grid of {num1 , num2} is {paths(num1 , num2)}.")
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX + f"The paths in grid of {num3 , num4} is {paths(num3 , num4)}.")
time.sleep(0.5)

n , n1 = map(int, input(f"{Fore.LIGHTMAGENTA_EX}\nEnter a number so that it gives the paths in grid of it : ").split())
time.sleep(0.5)
guess = int(input(Fore.LIGHTMAGENTA_EX + f"What do you think will be the paths in grid of {n} and {n1}? : "))
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX + f"The paths in grid of {n , n1} is {paths(n , n1)}. Your guess is {guess}.")
time.sleep(0.5)

time.sleep(1)
title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")