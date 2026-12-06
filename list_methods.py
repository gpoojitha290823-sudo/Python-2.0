### ------------------------ Lists Methods ------------------------- ###

## list methods
 
# append()	Adds an element at the end
# insert()	Adds an element at a specific position
# extend()	Adds multiple elements
# remove()	Removes a particular element
# pop()	    Removes an element using its index
# clear()	Removes all elements
# sort()	Sorts elements
# reverse()	Reverses the list
# index()	Returns the index of an element
# count()	Counts occurrences of an element
# copy()	Creates a copy of the list




## Examples:

# append()

nums = [10, 20, 30, 40]

nums.append(50)
print(nums)

# [10, 20, 30, 40, 50]

# insert()

fruits = ["Apple", "Banana", "Mango"]

fruits.insert(1, "Grapes")
print(fruits)

# ['Apple', 'Grapes', 'Banana', 'Mango']

# extend()

a = [10, 20, 30]
b = [40, 50]

a.extend(b)
print(a)

# [10, 20, 30, 40, 50]

# remove()

info = ["Yogitha", "CSE", 18, "RGM", 5.2]

info.remove(5.2)
print(info)

# ['Yogitha', 'CSE', 18, 'RGM']

# pop()

numbers = [100, 200, 300, 400]

numbers.pop()
print(numbers)

# [100, 200, 300]

# sort()

asc_ = [50, 10, 30, 20]

asc_.sort()
print(asc_)

# [10, 20, 30, 50]

# reverse()

colors = ["Blue", "Black", "White"]

colors.reverse()
print(colors)

# ['White', 'Black', 'Blue']

## Checking elements using 'in'

fruits = ["Orange", "Papaya", "Mango"]

print("Orange" in fruits)
print("Apple" in fruits)

# True
# False

## Looping through a list

fruits = ["apple", "grapes", "papaya"]

for fruit in fruits:
    print(fruit)

# apple
# grapes
# papaya
