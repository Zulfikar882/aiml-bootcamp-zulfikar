from functools import reduce


nums = [2, 3, 4, 5]

ans= reduce(lambda a, b: a * b, nums)

print(ans)