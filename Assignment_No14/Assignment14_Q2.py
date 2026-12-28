def main():
    num = int(input("Enter a number: "))

    cube = lambda num: num * num * num

    print("Cube is:", cube(num))


if __name__ == "__main__":
    main()