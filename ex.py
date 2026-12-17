fruits = ["apple", "banana", "orange"]
#  this is a list of fruits
things = [1 , 2, 3, "hello", True]
#  this is a list of things
nothing = []
#  this is an empty list

fruits[0]  #  this will return "apple"
things[-1]  #  this will return True

nums = [1, 2, 3, 4, 5]
#  this is a list of numbers
nums[1:4]  #  this will return [2, 3, 4]
nums[3:4]  #  this will return [4]
nums[::2]  #  this will return [1, 3, 5]
nums[::-1]  #  this will return [5, 4, 3, 2, 1]

len(things)  #  this will return 5
len(nums)  #  this will return 5
len(nothing)  #  this will return 0

"pen" in things  #  this will return False
things.append("pen")  #  this will add "pen" to the end of the list
things.insert(3, "wheel")  #  this will add "wheel" to the list at index 3
things.extend(["pencil", "eraser"])  #  this will add "pencil" and "eraser" to the end of the list  
things.remove("hello")  #  this will remove "hello" from the list
things.pop()  #  this will remove the last item from the list
things.pop(2)  #  this will remove the item at index 2 from the list
del things[1]  #  this will remove the item at index 1 from the list
things.clear()  #  this will remove all items from the list

nums[3] = 678  #  this will change the value at index 3 to 678
nums[1:4] = [9, 8, 7]  #  this will change the values at index 1, 2, and 3 to 9, 8, and 7

nums.sort()  #  this will sort the list in ascending order
nums.sort(reverse=True)  #  this will sort the list in descending order
sorted(nums)  #  this will return a new sorted list in ascending order
nums.reverse()  #  this will reverse the order of the list

nums.index(678)  #  this will return the index of the first occurrence of 678 in the list
nums.count(678)  #  this will return the number of occurrences of 678 in the list

for fruit in fruits:
    print(fruit)  #  this will print each fruit in the list
    
for i , fruit in enumerate(fruits):
    print(i, fruit)  #  this will print the index and the fruit in the list