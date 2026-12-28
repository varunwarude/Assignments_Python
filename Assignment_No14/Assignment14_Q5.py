def main():
    num = int(input("Enter a number: "))

    even = lambda num: num % 2 == 0

    print(even(num))


if __name__ == "__main__":
    main()