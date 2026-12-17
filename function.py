def intro(name): #name as the variable => parameter
    print("my name is", name)
    
intro("andre") #these values are the arguments
intro("agem")
intro("thio")
intro("jeni")

def add_numbers(a,b):
    result = a + b
    print(result)

add_numbers(1,0.5)

def password(p_1, p_2):
    join_password = p_1 + p_2
    print(join_password)
    
password("today","tommorow")
password("tommorow","today")

def user(name="Guest"):
    print("welcome", name)

user()
user("Andre")

def calculate_price(price, tax=16):
    total = price + (price * tax / 100)
    print("Total price :", total)
    
calculate_price(1000)
calculate_price(1000, 8)

def add_number(d,e):
    return d + e

result = add_number(24354676,98765.5)
print(result)

def calculate_age(birth_year, current_year):
    
    age = current_year - birth_year
    
    return age

my_age = calculate_age(2000, 2026)
print("You are", my_age, "years old")

# lamda functions