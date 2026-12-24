def Natural(Data):
    Result=0
    for i in range(1,Data+1):
        Result=Result+i
    return Result

    
def main():
    Value1=int(input("Enter the Natural Number:"))
    Ans=Natural(Value1)
    print(Ans)
if __name__=="__main__":
    main()
