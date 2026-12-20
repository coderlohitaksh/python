import time
from colorama import Fore, Style, init

init(autoreset=True)

def bits(n, width=8):
    return format(n & ((1 << width) - 1), f"0{width}b")

def title(text):
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 40 + "╗")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + f"║{text.center(40)}║")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 40 + "╝")
    time.sleep(1)

def section(text):
    print("\n" + Fore.YELLOW + Style.BRIGHT + f"▶ {text}")
    time.sleep(0.5)
    print(Fore.YELLOW + "─" * 52)
    time.sleep(0.5)

def hanoi(n):
    if n == 0 :
        return 0
    return 2 * hanoi(n - 1) + 1

title("Tower of Hanoi")

num1 = int(input(Fore.LIGHTMAGENTA_EX + "\nEnter a number to be in hanoi : "))
time.sleep(1)
num2 = int(input(Fore.LIGHTMAGENTA_EX + "Enter another number to be in hanoi : "))
time.sleep(1)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursion to calculate the minimum number of moves needed to shift all disks from one peg to another using the rule hanoi(n) = 2 * hanoi(n-1) + 1...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX  + f"\nThe hanoi number of {num1} is {hanoi(num1)}.")
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX  + f"The hanoi number of {num2} is {hanoi(num2)}.")
time.sleep(0.5)

n = int(input(Fore.LIGHTMAGENTA_EX + "\nEnter a number of disks you like : "))
time.sleep(1)
guess = int(input(Fore.LIGHTMAGENTA_EX + f"\nWhat do you think will be the hanoi number of {n}? : "))
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX + f"\nThe hanoi number of {n} is {hanoi(n)}. Your guess is {guess}.")
time.sleep(1)

title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")