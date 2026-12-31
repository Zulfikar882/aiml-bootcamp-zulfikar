from itertools import combinations,permutations,chain,product

students=["asha", "ravi", "meera", "dev", "priya"]
comb_pair=list(combinations(students,2))
print(comb_pair)


comb_per=list(permutations(students,2))

print(comb_per)

shirts=["Red","Blue","Green"]

size=[40,50]

comb_shirt=list(product(shirts,size))

print(comb_shirt)

com_ml=["age", "salary", "city", "experience"]

all_subsets=list(chain.from_iterable(combinations(com_ml,r) for r in range(len(com_ml)+1)))


print(all_subsets)