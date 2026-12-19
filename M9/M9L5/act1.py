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

def ways(stairs):
    if stairs < 0:
        return 0
    if stairs == 0:
        return 1
    return ways(stairs - 1) + ways(stairs - 2)

title("Stair Cimb")

num1 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any number you like : "))
num2 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any another number you like : "))

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how Python uses recursion to count all possible ways to climb a staircase using 1-step or 2-step moves, combining both recursive branches until the base cases are reached or simply in formula ways of stairs = ways of the stairs - 1 + ways of the stairs - 2 so both of the branches always  combine...... "
)
 
print(Fore.LIGHTGREEN_EX + f"\nThe possibilities to reach the number {num1} is {ways(num1)}.")
print(Fore.LIGHTGREEN_EX + f"The possibilities to reach the number {num2} is {ways(num2)}.")

n = int(input(Fore.LIGHTCYAN_EX + "\nEnter any number you like : "))
guess = int(input(Fore.LIGHTCYAN_EX + f"What do you think will be the number of possibilities to reach {n}: "))
print(Fore.LIGHTGREEN_EX + f"\nThe number of possibilities to reach {n} is {ways(n)}. Your guess is {guess}.")