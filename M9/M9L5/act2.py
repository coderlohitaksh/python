from colorama import Fore, Style, init

init(autoreset=True)

def bits(n, width=8):
  return format(n & ((1 << width) - 1), f"0{width}b")

def title(text):
  print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 50 + "╗")
  print(Fore.CYAN + Style.BRIGHT + f"║{text.center(50)}║")
  print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 50 + "╝")

def section(text):
  print("\n" + Fore.YELLOW + Style.BRIGHT + f"▶ {text}")
  print(Fore.YELLOW + "─" * 52)

def count_paren(n, l=0, r=0):
  if l == n and r == n:
    return 1
  total = 0
  if l > r:
    total += count_paren(n, l, r + 1)
  if l < n: 
    total += count_paren(n, l + 1, r)
  return total

title("Balanced Parentheses")
num1 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any number you like : "))
num2 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any another number you like : "))

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python uses recursive branching to count all valid pairs of brackets, allowing a closing bracket only when an opening bracket is available and counting each valid completed sequence and l < n opens a bracket and l > r closes it ...... ")

print(Fore.LIGHTGREEN_EX + f"\nThe number of possibilities to close {num1} brackets is {count_paren(num1)}.")
print(Fore.LIGHTGREEN_EX + f"The number of possibilities to close {num2} brackets is {count_paren(num2)}.")

n = int(input(Fore.LIGHTCYAN_EX + "\nEnter any number of pairs you like : "))
guess = int(input(Fore.LIGHTCYAN_EX + f"What do you think will be the number of possibilities to close {n} brackets : "))
print(Fore.LIGHTGREEN_EX + f"\nThe number of possibilities to close {n} brackets is {count_paren(n)}. Your guess is {guess}.")