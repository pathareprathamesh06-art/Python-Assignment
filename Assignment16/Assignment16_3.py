def Add(A,B):
   Sum=A+B
   return Sum

def main():
   try:
      Value1=int(input("Enter The Number:"))
      Value2=int(input("Enter the number:"))
   except:
      print("Please Enter The Valid Integer")
      return


   Ans=Add(Value1,Value2)
   print(f"Your Addition:{Ans}")

if __name__=="__main__":
   main()