def Fraction(Data):
     Result= 1     

     for i in range(1,Data+ 1):   
      Result = Result * i
      
     return Result

def main():

    Value1=int(input("Enter the number:"))
    Ans=Fraction(Value1)

    print(Ans)

if __name__=="__main__":
    main()