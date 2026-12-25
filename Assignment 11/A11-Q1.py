import math

def Prime(n):
    if n<=1:
      return"The Given number is not a Prime Number"
      
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return"The Given number is not a Prime Number"        
        return"The given Number is Prime Number"
def main():
    Value1=int(input("Enter the number:"))
    Ans=Prime(Value1)
    print(Ans)
if __name__=="__main__":
    main()