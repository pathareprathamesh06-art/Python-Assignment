Greater=lambda A,B :A if A>B else B
def main():
    Value1=int(input("Enter the Number:"))
    Value2=int(input("Enter the Number:"))
    Ans=Greater(Value1,Value2)
    print(Ans,"is Greater")
if __name__=="__main__":
    main()