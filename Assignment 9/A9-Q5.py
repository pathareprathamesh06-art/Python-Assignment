def Divisible(A):

    if A%3==0 and A%5==0: 

        return("The Number is Divisible by 3 and 5")
    else:
        return("The Number is not Divisible of 3 and 5")

def main():

    Value1=int(input("Enter Number to find Divisor of 3 and 5:"))
   
    Ans=Divisible(Value1)
    print(Ans)

if __name__=="__main__":
    main()