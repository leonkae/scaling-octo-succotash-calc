# map(function, iterable)

numbers = [1,2,3,4,5]

result = []

for number in numbers:
    result.append(number * 2)
    
print(result)

numbers_two = [1,2,3,4,5]

result_two = map(lambda l_num : l_num * 2, numbers_two)

print(list(result_two))

