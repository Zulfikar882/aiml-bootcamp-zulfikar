from itertools import chain

l1=[[1, 2], [3, 4], [5]]

ans = list( chain.from_iterable(l1))

print(ans)