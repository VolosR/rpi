import os
import time

# 0–9 kao 5x3 "bitmap"
numbers = [

    # 0
    [
        [1,1,1],
        [1,0,1],
        [1,0,1],
        [1,0,1],
        [1,1,1]
    ],

    # 1
    [
        [0,1,0],
        [1,1,0],
        [0,1,0],
        [0,1,0],
        [1,1,1]
    ],

    # 2
    [
        [1,1,1],
        [0,0,1],
        [1,1,1],
        [1,0,0],
        [1,1,1]
    ],

    # 3
    [
        [1,1,1],
        [0,0,1],
        [1,1,1],
        [0,0,1],
        [1,1,1]
    ],

    # 4
    [
        [1,0,1],
        [1,0,1],
        [1,1,1],
        [0,0,1],
        [0,0,1]
    ],

    # 5
    [
        [1,1,1],
        [1,0,0],
        [1,1,1],
        [0,0,1],
        [1,1,1]
    ],

    # 6
    [
        [1,1,1],
        [1,0,0],
        [1,1,1],
        [1,0,1],
        [1,1,1]
    ],

    # 7
    [
        [1,1,1],
        [0,0,1],
        [0,1,0],
        [1,0,0],
        [1,0,0]
    ],

    # 8
    [
        [1,1,1],
        [1,0,1],
        [1,1,1],
        [1,0,1],
        [1,1,1]
    ],

    # 9
    [
        [1,1,1],
        [1,0,1],
        [1,1,1],
        [0,0,1],
        [1,1,1]
    ],
]

def clear():
    os.system("clear")  # Raspberry Pi / Linux

def print_number(num_str):

    for row in range(5):

        for digit in num_str:

            d = int(digit)

            for pixel in numbers[d][row]:
                if pixel:
                    print("0", end="")
                else:
                    print(" ", end="")

            print("  ", end="")

        print()


counter = 0

while counter <= 9999:

    clear()

    num_str = str(counter).zfill(4)

    print_number(num_str)

    time.sleep(1)

    counter += 1
