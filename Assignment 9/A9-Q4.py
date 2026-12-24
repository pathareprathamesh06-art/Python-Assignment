def Cube(A):
    Result=0
    Result=A*A*A
    return Result
    
def main():
    Value1=int(input("Enter the Number to Find Cube:"))
    Ans=Cube(Value1)
    print("Your Given Number Cube is:",Ans)
    


if __name__=="__main__":
    main()