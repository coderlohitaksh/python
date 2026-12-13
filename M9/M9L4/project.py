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

def flip_name(s):
    if len(s) == 1 :
        return s
    return flip_name(s[1:]) + s[0]

def is_power4(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 4 == 0:
        return is_power4(n // 4)
    return False 

title("User Friendly Version of Flip It With Recursion")

temp = int(input(Fore.LIGHTMAGENTA_EX + "Enter a palindromic number for fun : "))
number = int(input(Fore.LIGHTMAGENTA_EX + "Enter example palindromic number for more fun : "))
number1 = int(input(Fore.LIGHTMAGENTA_EX + "Enter palindromic number for more fun : "))
number2 = int(input(Fore.LIGHTMAGENTA_EX + "Enter another number for more fun : "))
word = input(Fore.LIGHTMAGENTA_EX + "Enter any word in small letters you like : ")
word1 = input(Fore.LIGHTMAGENTA_EX + "Enter any another word in small letters you like : ")
num = int(input(Fore.LIGHTMAGENTA_EX + "Enter any number or a power of 4 : "))
num1 = int(input(Fore.LIGHTMAGENTA_EX + "Enter any another number or a power of 4 : "))

print(Fore.LIGHTCYAN_EX + "\nThe First Part - Extracting Digits With Modulo (%) and Floor Division (//)")

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how Python reads a number one digit at a time"
    + f"\n• % 10 gets the last digit (e.g., {number} % 10 = {number % 10})"
    + f"\n• // 10 removes the last digit (e.g., {number} // 10 = {number // 10})") 

while temp > 0:
    last_digit = temp % 10
    remaining_digit = temp // 10
    print(Fore.LIGHTGREEN_EX + f"\nThe last digit {last_digit} is taken out so the remaining number is {remaining_digit}.")
    temp = remaining_digit

print(Fore.LIGHTCYAN_EX + "\nThe Second Part - Flipping Numbers With Recursion")

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how Python reverses a number using recursion by taking the last digit with % 10, recursing on the remaining digits with // 10, and rebuilding the number in reverse order and it peels the last digit first and places it at the front in each step....."
)

print(Fore.LIGHTGREEN_EX + f"\nThe flipped number of {number1} is {flip_number(number1)}.")
print(Fore.LIGHTGREEN_EX + f"The flipped number of {number2} is {flip_number(number2)}.")

print(Fore.LIGHTCYAN_EX + "\nThe Third Part - Flipping Words With Recursion")

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to learn how Python reverses a string using recursion by calling the function on s[1:] and placing the first character (s[0:]) at the end as the calls return....."
)

print(Fore.LIGHTGREEN_EX + f"\nThe flipped name of {word} is {flip_name(word)}.")
print(Fore.LIGHTGREEN_EX + f"The flipped name of {word1} is {flip_name(word1)}.")

print(Fore.LIGHTCYAN_EX + "\nThe Fourth Part - Checking The Power Of 4")

input(
    Fore.LIGHTYELLOW_EX
    + "Press Enter to learn how Python checks whether a number is a power of 4 using recursion, repeatedly divides by 4, and stops when it reaches either the True base case or a False stopping condition and if a number divided by 4 gives no remainder it says True else if it gives a remain or if the number is less than 0 it says False....."
)

print(Fore.LIGHTGREEN_EX + f"\nThe power of 4 check of {num} is {is_power4(num)}.")
print(Fore.LIGHTGREEN_EX + f"The power of 4 check of {num1} is {is_power4(num1)}.")

print(Fore.LIGHTCYAN_EX + "\nThe Fifth Part - Two Stopping Conditions")      

input(
    Fore.LIGHTYELLOW_EX
    + "\nPress Enter to see why is_power4 needs two base cases:"
    + "\n• YES stop: if n == 1: return True (divides cleanly down to 1)"
    + "\n• NO stop: if n <= 0 or n % 4 != 0: return False (invalid input or hits a remainder)"
    + "\n(Without both, a number like 12 recurses to 3 and gets stuck!)"
)

title("0==-- The End --==0") 