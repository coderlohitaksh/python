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

def hanoi(n):
    if n == 0:
        return 0
    return 2 * hanoi(n - 1) + 1

def count_combos(digits):
    if len(digits) == 0:
        return 1
    return len(keys[digits[0]]) * count_combos(digits[1:])

def paths(m, n):
    if m == 1 or n == 1:
        return 1
    return paths(m - 1, n) + paths(m, n - 1)

title("Keypad Word Generator")

num1, num2 = map(int, input(f"{Fore.LIGHTMAGENTA_EX}\nEnter a set of two numbers to be in hanoi (separated by space): ").split())
time.sleep(0.5)

num3 = input(Fore.LIGHTMAGENTA_EX + "Enter a number for count combos (digits 2-9): ").strip()
time.sleep(0.5)

num4 = input(Fore.LIGHTMAGENTA_EX + "Enter another number for count combos (digits 2-9): ").strip()
time.sleep(0.5)

num5, num6 = map(int, input(f"{Fore.LIGHTMAGENTA_EX}Enter two numbers for the grid dimensions (separated by space): ").split())
time.sleep(0.5)

num7, num8 = map(int, input(f"{Fore.LIGHTMAGENTA_EX}Enter another two numbers for the grid dimensions (separated by space): ").split())
time.sleep(0.5)

title("Part 1 - Understanding Recursion")

input(Fore.LIGHTYELLOW_EX + "\nPress Enter to learn how a function is recursive when a body contains a call to itself. Each call works on a smaller and simpler version of the original     input. The function keeps calling itself until it reaches a condition where it can return a value directly without another call. At that point the chains of calls stop and the results travel back up to the original caller.")

title("Part 2 - Tower of Hanoi")

input(Fore.LIGHTYELLOW_EX + "\nPress Enter to learn how Python uses recursion to calculate the minimum number of moves needed to shift all disks from one peg to another using the rule     hanoi(n) = 2 * hanoi(n-1) + 1......")
time.sleep(2)

print(Fore.LIGHTGREEN_EX + f"\nThe hanoi number of {num1} is {hanoi(num1)}.")
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX + f"The hanoi number of {num2} is {hanoi(num2)}.")
time.sleep(0.5)

title("Part 3 - Phone Keypad")

keys = {'2':'abc' , '3':'def' , '4':'ghi' , '5':'jkl' , '6':'mno' , '7':'pqrs' , '8':'tuv' , '9':'wxyz'}

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursion to count all possible letter combinations for a sequence of phone keypad digits by multiplying the number of  choices at each step...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX  + f"\nThe count combos number of {num3} is {count_combos(num3)}.")
time.sleep(1)
print(Fore.LIGHTGREEN_EX  + f"The count combos number of {num4} is {count_combos(num4)}.")
time.sleep(1)

title("Part 4 - Recursion Trees")

input(Fore.LIGHTYELLOW_EX + "\nPress Enter to learn how Python uses recursive branching to count all possible paths through a grid when movement is allowed only to the right or down,      showing how the recursion tree grows quickly......")
time.sleep(2)

print(Fore.LIGHTGREEN_EX + f"\nThe paths in grid of {(num5, num6)} is {paths(num5, num6)}.")
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX + f"The paths in grid of {(num7, num8)} is {paths(num7, num8)}.\n")
time.sleep(0.5)

title("(● ◡ ●) == 0+-= The End =-+0 == (● ◡ ●)")
