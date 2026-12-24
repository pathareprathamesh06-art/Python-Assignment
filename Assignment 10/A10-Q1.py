def Multiplication(A):
    Result=[]
    for i in range(1,11):
         Result.append(A * i)
    return Result
def main():
    Value1=int(input("Enter the Number:"))
    Ans=Multiplication(Value1)
    print(Ans)
if __name__=="__main__":
    main()
