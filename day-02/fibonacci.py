def fib(n):
    
        num1 =0
        num2 = 1
        ans=[]

        for i in range(n):
            ans.append(num1)
            num3 = num1+ num2
            num1=num2
            num2=num3
        return ans
print(fib(9))
print(type(fib(10)))