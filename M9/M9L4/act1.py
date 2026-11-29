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

def flip_number(num):
    if num // 10 == 0 :
        return num
    last = num % 10
    rest = flip_number(num // 10)
    return last * pow(10 , len(str(rest))) + rest

title("Flip Number")

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how reverses a number using recursion by taking the last digit with % 10, recursing on the remaining digits with // 10, and rebuilding the number in reverse order and it peels the last digit first and places it at the front in each step....."
)

print(Fore.LIGHTGREEN_EX + f"\nThe flipped number of 123 is {flip_number(123)}.")
print(Fore.LIGHTGREEN_EX + f"The flipped number of 456 is {flip_number(456)}.")

n = int(input(Fore.LIGHTCYAN_EX + "\nEnter any numbers in order you like (you can try 789 or 12345) : "))
guess = int(input(Fore.LIGHTCYAN_EX + f"What do you think is the reverse order of {n}?: "))
print(Fore.LIGHTGREEN_EX + f"\nThe reversed order of {n} is {flip_number(n)}. Your guess is {guess}.")
