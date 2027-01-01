def ChkNum(No:int):
    if No%2==0:
        print("The Number Is Even:",No)
    else:
        print("The Number Is Odd:",No)


def main():
    try:
      Value=int(input("Enter the Number:"))
    except ValueError:
      
      print("Please Enter the Valid Integer")
      return

    ChkNum(Value)
      

if __name__=="__main__":
    main()