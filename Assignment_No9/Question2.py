def main():
    no1 = int(input("enter 1st number :"))
    no2 = int(input("enter 2nd number :"))
    checkgreater(no1,no2)


def checkgreater(no1,no2):
    if (no1 > no2):
        print("no1 is greater")
    elif (no2 > no1):
        print("no2 is greater")
    else:
        print("both are equal")


if __name__ == "__main__":
    main()
