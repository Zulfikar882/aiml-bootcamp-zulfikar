nums = [1, 2, 3, 4, 5, 6, 7]

# loop version 

ans=[]

for n in  nums:
    if n%2!=0:
       ans.append(n*n)

print(ans)


# functional version

ans2=[n*n for n in nums if n%2!=0]

print(ans2)