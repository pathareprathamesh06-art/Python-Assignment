def Square(A):
    Result=0
    Result=A*A
    return Result
    
def main():
    Value1=int(input("Enter the Number to Find Square:"))
    Ans=Square(Value1)
    print("Your Number Square is:",Ans)
    


if __name__=="__main__":
    main()