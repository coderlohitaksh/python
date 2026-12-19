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

def ways(stairs):
    if stairs < 0:
        return 0
    if stairs == 0:
        return 1
    return ways(stairs - 1) + ways(stairs - 2)

def count_paren(n, l=0, r=0):
  if l == n and r == n:
    return 1
  total = 0
  if l > r:
    total += count_paren(n, l, r + 1)
  if l < n: 
    total += count_paren(n, l + 1, r)
  return total

def generate_braces(current, open_count, close_count, total_pairs):
    if len(current) == total_pairs * 2:
        print(current)
        return
    if open_count < total_pairs:
        generate_braces(current + "{", open_count + 1, close_count, total_pairs)
    if close_count < open_count:
        generate_braces(current + "}", open_count, close_count + 1, total_pairs)

title("User Friendly Version of Stair Climb And Brace Builder")

num1 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any number you like : "))
num2 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any another number you like : "))
num3 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any another number you like : "))
num4 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any another number you like : "))
pairs = int(input(Fore.LIGHTMAGENTA_EX + "Enter any number of pairs you like : "))

title("The First Part - The Stair Climb Problem and Result ")

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how Python uses recursion to count all possible ways to climb a staircase using 1-step or 2-step moves, combining both recursive      branches until the base cases are reached or simply in formula ways of stairs = ways of the stairs - 1 + ways of the stairs - 2 so both of the    branches always combine...... "
)

time.sleep(2)
print(Fore.LIGHTGREEN_EX + f"\nThe possibilities to reach the number {num1} is {ways(num1)}.")
time.sleep(2)
print(Fore.LIGHTGREEN_EX + f"The possibilities to reach the number {num2} is {ways(num2)}.")
time.sleep(2)

title("The Second Part - The Balanced Parentheses Problem and Result ")

print(Fore.LIGHTGREEN_EX + f"The number of ways to make pairs from {pairs * 2} curly brackets is as follows")
time.sleep(2)

generate_braces("", 0 , 0 , pairs)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursive branching to count all valid pairs of brackets, allowing a closing bracket only when an opening bracket is available and counting each valid completed sequence and l < n opens a bracket and l > r closes it ...... ")

time.sleep(2)
print(Fore.LIGHTGREEN_EX + f"\nThe number of possibilities to close {num1} brackets is {count_paren(num1)}.")
time.sleep(2)
print(Fore.LIGHTGREEN_EX + f"The number of possibilities to close {num2} brackets is {count_paren(num2)}.")
time.sleep(2)

title("(●'◡'●) == 0-+= The End =-+0 == (●'◡'●)")