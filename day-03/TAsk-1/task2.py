names = ["  asha ", "ravi  ", "  meera"]

ans=[]

for n in names:
    ans.append(n.strip().upper())

print(ans)

ans2=[]
 
ans2=[n.strip().upper() for n in names]
print(ans2)