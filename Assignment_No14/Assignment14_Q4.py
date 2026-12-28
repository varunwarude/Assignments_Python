def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    minimum = lambda a, b: a if a < b else b

    print("Minimum number is:", minimum(num1, num2))


if __name__ == "__main__":
    main()