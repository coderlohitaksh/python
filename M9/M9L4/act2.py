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

def flip_name(s):
    if len(s) == 1 :
        return s
    return flip_name(s[1:]) + s[0]

title("Flip name")

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how reverses a string using recursion by calling the function on s[1:] and placing the first character  (s[0:]) at the end as the calls return....."
)

print(Fore.LIGHTGREEN_EX + f"\nThe flipped name of maya is {flip_name('maya')}.")
print(Fore.LIGHTGREEN_EX + f"The flipped name of edward is {flip_name('edward')}.")

name = input(Fore.LIGHTCYAN_EX + "\nEnter any name of a thing , place , people , animal , etc (you can try Riya , Sundev) : ")
guess = input(Fore.LIGHTCYAN_EX + f"What do you think will be the reversed string of {name}? : ")
print(Fore.LIGHTGREEN_EX + f"\nThe flipped name of {name} is {flip_name(name)}. Your guess is {guess}.")