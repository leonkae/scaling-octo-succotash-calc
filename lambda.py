# lamda arguments: expression

def square(number):
    return number * number

print(square(5))

square_two = lambda num: num * num

print(square_two(5))

add = lambda a,b : a + b

print(add(10,20))

check_number =  lambda number : "Even" if number % 2 == 0 else "Odd"
print(check_number(10))
print(check_number(7))

def check_number_two(number):
    if number % 2 == 0:
        return "Even"
    
    else :
        return "odd"
    
print(check_number_two(10))
print(check_number_two(7))