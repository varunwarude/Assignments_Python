def main():
    Data = [1,2,3,4,5,6,7,8]

    print("Input data : ", Data)

    FData = list(filter(lambda No: No % 2 == 0, Data))
    print("Data after filter : ", FData)


if __name__ == "__main__":
    main()