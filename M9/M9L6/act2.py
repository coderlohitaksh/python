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

def count_combos(digits):
    if len(digits) == 0:
        return 1
    return len(keys[digits[0]]) * count_combos(digits[1:])

title("Phone Keypad")

keys = {'2':'abc' , '3':'def' , '4':'ghi' , '5':'jkl' , '6':'mno' , '7':'pqrs' , '8':'tuv' , '9':'wxyz'}

num1 = int(input(Fore.LIGHTMAGENTA_EX + "\nEnter a number to be in count combos number : "))
time.sleep(0.5)
num2 = int(input(Fore.LIGHTMAGENTA_EX + "Enter another number to be in count combos number : "))
time.sleep(0.5)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursion to count all possible letter combinations for a sequence of phone keypad digits by multiplying the number of choices at each step...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX  + f"The count combos number of {num1} is {count_combos(num1)}.")
time.sleep(1)
print(Fore.LIGHTGREEN_EX  + f"The count combos number of {num2} is {count_combos(num2)}.")
time.sleep(1)

n = int(input(Fore.LIGHTMAGENTA_EX + "Enter a number so that it gives the count combos of it : "))
time.sleep(0.5)
guess = int(input(Fore.LIGHTMAGENTA_EX + f"What do you think will be the count combos of {n}? : "))
time.sleep(0.5)
print(Fore.LIGHTGREEN_EX + f"The count combos number of {n} is {count_combos(n)}. Your guess is {guess}.")
time.sleep(0.5)

title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")