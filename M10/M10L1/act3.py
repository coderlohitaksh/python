import time
from colorama import Fore, Style, init
import winsound
import sys

init(autoreset=True)

def bits(n, width=8):
    return format(n & ((1 << width) - 1), f"0{width}b")

def play_melody(notes):
    if winsound:
        for freq, dur in notes:
            if freq == 0:
                time.sleep(dur / 1000)
            else:
                winsound.Beep(freq, dur)
    else:
        sys.stdout.write('\a')
        sys.stdout.flush() 

def title(text, is_end=False):
    if not is_end:
        play_melody([(523, 100), (659, 100), (784, 100), (1047, 220)])
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 50 + "╗")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + f"║{text.center(50)}║")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 50 + "╝")
    if is_end:
        play_melody([(784, 120), (659, 120), (523, 120), (659, 120), (1047, 350)])
    time.sleep(1)

def section(text):
    print("\n" + Fore.YELLOW + Style.BRIGHT + f"▶ {text}")
    time.sleep(0.5)
    print(Fore.YELLOW + "─" * 52)
    time.sleep(0.5)

def get_array(prompt):
    while True:
        try:
            raw = input(prompt).strip()
            if not raw:
                raise ValueError("Empty input")
            nums = list(map(float, raw.split()))
            play_melody([(988, 90), (1319, 180)])
            return nums
        except ValueError:
            play_melody([(311, 180), (294, 180), (277, 180), (262, 350)])
            print(Fore.RED + Style.BRIGHT + "Invalid input! Please enter numbers (integers or decimals) separated by spaces.")

def second_largest_number (a, a_size):
    largest = second_Largest = -2147483648
    for i in range(a_size):
        if (a[i] > largest):
            second_Largest = largest
            largest = a[i] 
        elif (a[i] > second_Largest and a[i] != largest):
            second_Largest = a[i]

    print(second_Largest)

title("Second Largest Element")

time.sleep(1.5)
nums_1 = get_array(f"{Fore.LIGHTGREEN_EX}\nEnter numbers separated by spaces (an array): ")
time.sleep(1.5)
nums_2 = get_array(f"{Fore.LIGHTGREEN_EX}Enter numbers separated by spaces (an array): ")
time.sleep(1.5)
size_1 = len(nums_1)
size_2 = len(nums_2)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python finds the second largest element in an array...... ")
play_melody([(587, 90), (740, 90), (880, 160)])
time.sleep(2)

print(Fore.LIGHTGREEN_EX + f"The second largest element in the array {nums_1} is {second_largest_number(nums_1, size_1):.2f} .")
play_melody([(523, 100), (659, 100), (784, 100), (1047, 250)])
time.sleep(1.75)

print(Fore.LIGHTGREEN_EX + f"The second largest element in the array {nums_2} is {second_largest_number(nums_2, size_2):.2f} .")
play_melody([(587, 100), (740, 100), (880, 100), (1175, 250)])
time.sleep(1.5)

time.sleep(1)
title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)", is_end = True) 