num= int(input("Enter number to check= "))
flag=False
if num>1:
    for i in range(2,num):   
      if (num % i)==0:
       flag=True
       break
      
if flag:
   print(num,"this is not a prime number")
else:
   print(num,"this is  a prime number") 
      
        

