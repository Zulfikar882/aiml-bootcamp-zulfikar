it=iter([1,2,3])
while True:
 try:
   print(next(it))
 
 except StopIteration:
    break
print("Ghee Khatam")

for x in [1,2,3]:
  print(x)
  