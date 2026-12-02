from turtledemo.penrose import start


def ismetlodoMintak():
    i = 1
    while i <= 3:
        i += 1
        print("x_", end="")
    print("\n ciklus vége")


ismetlodoMintak()


def pont8minta():
    i = 1
    while i <= 8:
        i += 1
        print("x_", end="")
    print("\n ciklus vége")


pont8minta()


def kevesebbTobb():
    i = 0
    while i <= 5:
        if i % 2 == 0:
            print("X", end="")
        else:
            print("_", end="")
        i += 1
    print("\n ciklus vége")


kevesebbTobb()


def asszimetrikus():
    i = 0
    while i <= 8:
        if i % 2 == 0:
            print("X", end="")
        else:
            print("_", end="")
        i += 1
    print("\n ciklus vége")


asszimetrikus()


def mintaVegenO():
    i = 0
    while i <= 8:
        if i <= 5:
            if i % 2 == 0:
                print("X", end="")
            else:
                print("_", end="")
        else:
            print("0", end="")
        i += 1
    print("\n ciklus vége")


mintaVegenO()


def nincsBenneCiklusValtozo():
    i = 0
    while i <= 8:
        if i <= 5:
            if i % 2 == 0:
                print("X", end="")
            else:
                print("_", end="")
        else:
            print("0", end="")
        i += 1
    print("\n ciklus vége")


nincsBenneCiklusValtozo()


def nincsBenneCiklusValtozo_2():
    for _ in range(3):
        print("X_", end="")
    for _ in range(3):
        print("0", end="")
    print("\n ciklus vége")


nincsBenneCiklusValtozo_2()
