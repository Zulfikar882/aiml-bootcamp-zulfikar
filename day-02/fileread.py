with open("day-02/big.txt","r") as f:
    
    count=0
    for line in f:
        count +=1
    print(count)
    
    
with open("day-02/big.txt","r") as f:
    word="hello"
    count=0
    for line in f:
     if word in line :
        count +=1
    print(count)