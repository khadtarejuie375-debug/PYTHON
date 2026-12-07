# Functional programming map()
# Double the number
nums = [1, 2, 3, 4]
result = list(map(lambda x: x * 2, nums))
print(result)
#change to upper case
names = ["amit", "raj", "neha"]
result = list(map(str.upper, names))
print(result)