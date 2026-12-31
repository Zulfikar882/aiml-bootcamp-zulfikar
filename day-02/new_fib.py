def fib_gen(n):
    
        num1 =0
        num2 = 1

        for i in range(n):
            print("about to yield", num1)
            yield num1
         
            num3 = num1+ num2
            num1=num2
            num2=num3
for x in fib_gen(10):
    print(x)
    
print(type(fib_gen(10)))


g= fib_gen(5)

for x in g :
    print(x)
    
print("Second Loop")

for x in g :
    print(x)