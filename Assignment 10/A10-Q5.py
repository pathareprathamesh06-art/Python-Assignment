def Odd(Data):
    for i in range(1, Data + 1):
        if i % 3 == 0:
            print(i)

def main():
    Value1 = int(input("Enter the number: "))
    Odd(Value1)

if __name__ == "__main__":
    main()
