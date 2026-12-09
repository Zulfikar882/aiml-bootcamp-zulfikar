for i in range(1,100+1):
 word=""
 if (i%3==0):
     word+="Fizz"   
 if (i%5==0):
     word+="Buzz"   
 if (i%7==0):
     word+="Bazz"
 print(word or i)