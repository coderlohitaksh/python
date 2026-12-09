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

def is_power4(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 4 == 0:
        return is_power4(n // 4)
    return False 

title("Power of 4 Check")

input(
    Fore.LIGHTYELLOW_EX
    + "Press Enter to learn how checks whether a number is a power of 4 using recursion, repeatedly divides by 4, and stops when it reaches either the True base case or a False stopping condition and if a number divided by 4 gives no remainder it says True else if it gives a remain or if the number is less than 0 it says   False....."
)

print(Fore.LIGHTGREEN_EX + f"\nThe power of 4 check of 512 is {is_power4(512)}.")
print(Fore.LIGHTGREEN_EX + f"The power of 4 check of 1025 is {is_power4(1025)}.")

n = int(input(Fore.LIGHTCYAN_EX + "\nEnter a number you like (you can try 4096 or 8195) : "))
guess = input(Fore.LIGHTCYAN_EX + f"What do you think will be the power of 4 check of {n} ?: ")
print(Fore.LIGHTGREEN_EX + f"\nThe power of 4 check of {n} is {is_power4(n)} . Your guess is {guess}.")