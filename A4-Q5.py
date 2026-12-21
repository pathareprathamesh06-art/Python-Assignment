s="Python"
print(id(s))
s=s+"3" #for python Every object have its different memory address
print(id(s))

#Therefore python will recognize both s as different variable thats why both id have different id()
#if the s value will be same for both like s=100;s=100 then there will be no change in id()