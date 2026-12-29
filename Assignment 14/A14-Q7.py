CheckEven=lambda No:(No % 5==0)

def main():
    Value1=int(input("Enter The Number:"))
    Ans=CheckEven(Value1)
    print(Ans)
if __name__=="__main__":
    main()