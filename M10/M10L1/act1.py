import time
from colorama import Fore, Style, init

init(autoreset=True)


def title(text):
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 50 + "╗")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + f"║{text.center(50)}║")
    time.sleep(0.5)
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 50 + "╝")
    time.sleep(1)


def section(text):
    print("\n" + Fore.YELLOW + Style.BRIGHT + f"▶ {text}")
    time.sleep(0.5)
    print(Fore.YELLOW + "─" * 52)
    time.sleep(0.5)


def arrayMean(arr, arr_size):
    total_sum = 0
    for i in range(0, arr_size):
        total_sum += arr[i]
    return float(total_sum / arr_size)


def arrayMedian(arr, arr_size):
    arr = sorted(arr)
    if arr_size % 2 != 0:
        return float(arr[int(arr_size / 2)])
    return float(arr[int((arr_size - 1) / 2)] + arr[int(arr_size / 2)]) / 2.0


title("Mean Array Median")

array_1 = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
array_2 = [1, 8, 27, 64, 125, 216, 343, 729, 1000]

arr_size = len(array_1)
arr_size_1 = len(array_2)

time.sleep(0.5)
input(Fore.LIGHTYELLOW_EX + "\nPress Enter to learn how Python finds the mean and median of a given array...... ")
time.sleep(2)

print(Fore.LIGHTGREEN_EX + f"\nThe first array is {array_1}. The mean of the array is {arrayMean(array_1, arr_size):.2f} and the median of the array is {arrayMedian(array_1, arr_size)}.")
time.sleep(1.5)
print(Fore.LIGHTGREEN_EX + f"The second array is {array_2}. The mean of the array is {arrayMean(array_2, arr_size_1):.2f} and the median of the array is {arrayMedian(array_2, arr_size_1)}.")
time.sleep(1.5)

time.sleep(2)
title("(●'◡'●) == 0+-= The End =-+0 == (●'◡'●)")
