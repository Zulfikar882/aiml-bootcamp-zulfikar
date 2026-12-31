a = [2, 3, 4]
b = [5, 6, 7]
ans=[]
for x,y in zip(a,b):
    
    ans.append(x*y)
print(ans)

ans2=[]

ans2=[x*y for x,y in zip(a,b)]
print(ans2)
    