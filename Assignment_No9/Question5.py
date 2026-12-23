def main():
    num = 15
    checkdivisible(num)


def checkdivisible(no):
    if no % 3 == 0 and no % 5 == 0:
        print("divisible by 3 and 5")
    else:
        print("not divisible by 3 and 5")


if __name__ == "__main__":
    main()
