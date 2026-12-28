def main():
    num = int(input("Enter a number: "))

    odd = lambda num: num % 2 != 0

    print(odd(num))


if __name__ == "__main__":
    main()