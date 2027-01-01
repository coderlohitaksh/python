import time
from colorama import Fore, Style, init
import winsound
import sys

init(autoreset=True)

def play_melody(notes):
    if winsound:
        for freq, dur in notes:
            if freq == 0:
                time.sleep(dur / 1000)
            else:
                winsound.Beep(freq, dur)
    else:
        sys.stdout.write("\a")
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

def format_list(arr):
    return [int(x) if x.is_integer() else x for x in arr]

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

def reverse_array(arr):
    reversed_arr = arr.copy()
    arr_size = len(reversed_arr)
    for i in range(arr_size // 2):
        j = arr_size - 1 - i
        temp = reversed_arr[i]
        reversed_arr[i] = reversed_arr[j]
        reversed_arr[j] = temp
    return reversed_arr

def is_it_palindrome(arr, arr_size):
    for i in range(arr_size // 2):
        if arr[i] != arr[arr_size - 1 - i]:
            return False
    return True

def check_and_announce_palindrome(arr, arr_size):
    result = is_it_palindrome(arr, arr_size)
    display_arr = format_list(arr)
    if result:
        play_melody([(523, 90), (659, 90), (784, 90), (1047, 250)])
        print(Fore.LIGHTGREEN_EX + Style.BRIGHT + f"✔ YES! {display_arr} is a palindrome!")
    else:
        play_melody([(440, 150), (349, 250)])
        print(Fore.LIGHTRED_EX + Style.BRIGHT + f"✘ NO! {display_arr} is NOT a palindrome.")

title("Array Reverse")
time.sleep(1.5)
print(Fore.LIGHTGREEN_EX + "\nYou can input palindrome numbers and negative numbers :-")

nums_1 = get_array(f"{Fore.LIGHTGREEN_EX}1. Enter numbers separated by spaces (an array): ")
play_melody([(123, 20), (133, 20), (143, 20), (253, 40)])
time.sleep(0.5)

nums_2 = get_array(f"{Fore.LIGHTGREEN_EX}2. Enter another set of numbers separated by spaces (an array): ")
play_melody([(133, 20), (143, 20), (153, 20), (253, 40)])
time.sleep(0.5)

nums_3 = get_array(f"{Fore.LIGHTGREEN_EX}3. Enter another set of numbers separated by spaces (an array): ")
play_melody([(143, 20), (153, 20), (163, 20), (253, 40)])
time.sleep(0.5)

nums_4 = get_array(f"{Fore.LIGHTGREEN_EX}4. Enter another set of numbers separated by spaces (an array): ")
play_melody([(153, 20), (163, 20), (173, 20), (253, 40)])
time.sleep(0.5)

nums_5 = get_array(f"{Fore.LIGHTGREEN_EX}5. Enter another set of numbers separated by spaces (an array): ")
play_melody([(163, 20), (173, 20), (183, 20), (253, 40)])
time.sleep(0.5)

nums_6 = get_array(f"{Fore.LIGHTGREEN_EX}6. Enter another set of numbers separated by spaces (an array): ")
play_melody([(173, 20), (183, 20), (193, 20), (253, 40)])
time.sleep(0.5)

nums_7 = get_array(f"{Fore.LIGHTGREEN_EX}7. Enter another set of numbers separated by spaces (an array): ")
play_melody([(193, 20), (203, 20), (213, 20), (253, 40)])
time.sleep(0.5)

nums_8 = get_array(f"{Fore.LIGHTGREEN_EX}8. Enter another set of numbers separated by spaces (an array): ")
play_melody([(203, 20), (213, 20), (223, 20), (253, 40)])
time.sleep(0.5)

num_7 = len(nums_7)
num_8 = len(nums_8)

section("🎯 The First Part - Reversing Arrays")
play_melody([(523, 100), (659, 100), (784, 150)])

print(Fore.LIGHTGREEN_EX + f"The reversed array of {format_list(nums_1)} is {format_list(reverse_array(nums_1))}.")
play_melody([(353, 60), (262, 60), (220, 90)])
time.sleep(0.80)

print(Fore.LIGHTGREEN_EX + f"The reversed array of {format_list(nums_2)} is {format_list(reverse_array(nums_2))}.")
play_melody([(353, 60), (277, 60), (233, 90)])
time.sleep(0.80)

print(Fore.LIGHTGREEN_EX + f"The reversed array of {format_list(nums_3)} is {format_list(reverse_array(nums_3))}.")
play_melody([(353, 60), (294, 60), (247, 90)])
time.sleep(0.80)

print(Fore.LIGHTGREEN_EX + f"The reversed array of {format_list(nums_4)} is {format_list(reverse_array(nums_4))}.")
play_melody([(353, 60), (311, 60), (262, 90)])
time.sleep(0.80)

print(Fore.LIGHTGREEN_EX + f"The reversed array of {format_list(nums_5)} is {format_list(reverse_array(nums_5))}.")
play_melody([(353, 60), (330, 60), (277, 90)])
time.sleep(0.80)

print(Fore.LIGHTGREEN_EX + f"The reversed array of {format_list(nums_6)} is {format_list(reverse_array(nums_6))}.")
play_melody([(353, 60), (349, 60), (294, 90)])
time.sleep(0.80)

section("♟️ The Second Part - Palindrome Number Check")
play_melody([(523, 100), (659, 100), (784, 150)])

check_and_announce_palindrome(nums_7, num_7)
time.sleep(0.80)
check_and_announce_palindrome(nums_8, num_8)
time.sleep(1)

title("(● ◡ ●) == 0+-= The End =-+0 == (● ◡ ●)", is_end=True)
