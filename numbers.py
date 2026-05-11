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
    ]
]

text = "2230"

for red in range(5):

    for znak in text:

        broj = int(znak)

        for pixel in numbers[broj][red]:

            if pixel == 1:
                print("■", end="")
            else:
                print(" ", end="")

        print("  ", end="")

    print()
