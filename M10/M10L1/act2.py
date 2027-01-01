import time
import sys
from colorama import Fore, Style, init
import winsound

init(autoreset=True)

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

def bits(n, width=8):
    return format(n & ((1 << width) - 1), f"0{width}b")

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

def minElement(a, size):
    temp = a[0]
    for i in range(1, size):
        temp = min(temp, a[i])
    return temp
 
def maxElement(a, size):
    temp = a[0]
    for i in range(1, size):
        temp = max(temp, a[i])
    return temp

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

title("Maximum Array Minimum")

time.sleep(1.5)
nums_1 = get_array(f"{Fore.LIGHTGREEN_EX}\nEnter numbers separated by spaces (an array): ")
time.sleep(1.5)
nums_2 = get_array(f"{Fore.LIGHTGREEN_EX}Enter numbers separated by spaces (an array): ")
time.sleep(1.5)
size_1 = len(nums_1)
size_2 = len(nums_2)

input(
    Fore.LIGHTYELLOW_EX + 
    "\nPress Enter to learn how Python finds the maximum and minimum elements in an array...... ")
play_melody([(587, 90), (740, 90), (880, 160)])
time.sleep(2)

print(Fore.LIGHTGREEN_EX + f"\nThe minimum element in the array {nums_1} is {minElement(nums_1, size_1):.2f} and the maximum element in the array {nums_1} is {maxElement(nums_1, size_1):.2f} .")
play_melody([(523, 100), (659, 100), (784, 100), (1047, 250)])
time.sleep(1.75)

print(Fore.LIGHTGREEN_EX + f"The minimum element in the array {nums_2} is {minElement(nums_2, size_2):.2f} and the maximum element in the array {nums_2} is {maxElement(nums_2, size_2):.2f} .")
play_melody([(587, 100), (740, 100), (880, 100), (1175, 250)])
time.sleep(1.5)

time.sleep(1)
title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)", is_end=True)

