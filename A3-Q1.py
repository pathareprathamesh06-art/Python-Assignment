def multiplication(No1,No2):
    Result=0
    Result=No1*No2
    return Result

def main():
    Value1=int(input("Enter the Number :"))
    Value2=int(input("Enter the Number :"))

    Sum=multiplication(Value1,Value2)
    print("Your multiplication is:",Sum)

if __name__=="__main__":    #---->Starter
    main()  