def Star(A):
    No=" * "
    Sum=No*A
    return Sum

def main():
    try:
        Value=int(input("Enter The Number :"))
    except ValueError:
        print("Please Enter the Vaild Integer")
        return
    
    Ans=Star(Value)
    print(Ans)
if __name__=="__main__":
    main()



#def Star():
#   Value=int(input("Enter the Number :"))
#   Ans=(Value*" * ")
#   print(Ans)
#Star()
#