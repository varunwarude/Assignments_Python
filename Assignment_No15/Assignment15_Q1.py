def main():
    Data = [1,2,3,4,5]

    print("Input data : ", Data)

    MData = list(map(lambda No: No * No, Data))
    print("Data after map : ", MData)


if __name__ == "__main__":
    main()