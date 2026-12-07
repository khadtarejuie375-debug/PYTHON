from functools import reduce
# sum of numbers
nums = [1, 2, 3, 4,-7]
result = reduce(lambda x, y: x + y, nums)
print(result)