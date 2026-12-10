### -------------------------- Tuple -------------------------- ###

## 1. Creating a tuple

colors = ("blue", "orange", "black")
print(colors)

# ('blue', 'orange', 'black')




## 2. Different data types in tuples

stu_info = ("Poojitha", 18, 95.8, True)
print(stu_info)

# ('Poojitha' = string, 18 = int , 95.8 = float, True = bool)


## 3.  Accessing tuple elements ( Indexing )

fruits = ("Orange", "Banana", "Mango")

print(fruits[0])
print(fruits[1])
print(fruits[2])

# Orange
# Banana
# Mango

## 4. Negative Indexing

fruits = ("grapes", "banana", "papaya")

print(fruits[-1])
print(fruits[-2])
print(fruits[-3])

# papaya
# banana
# grapes


## 5. Tuple slicing

# syntax:
# tuple_name[start:end]

numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])
print(numbers[ : : -1])

# (20, 30, 40)
#(50, 40, 30, 20, 10)



## 6. Tuple methods


# count() - Counts how many times an element occurs
# index() - Returns the index of an element

nums = (20, 30, 20, 40, 50, 20, 30)

print(nums.count(20))
print(nums.count(30))

# 3
# 2


colors = ("white", "blue", "orange")
print(colors.index("blue"))
print(colors.index("orange"))

# 1
# 3


## 7. Tuple is immutable

numbers = (10, 20, 40)

#numbers[2] = 30
#print(numbers)

# TypeError

## 8. Tuple operations

nums = (10, 20, 30, 40, 50)

print(len(nums))   # Length
print(max(nums))   # Maximum value
print(min(nums))   # Minimum value
print(sum(nums))   # Sum of values

# 5
# 50
# 10
# 150


## 9. Single-element tuple

a = (10, )
print(type(a))

# <class 'tuple'>

b = (100)
print(type(b))

# <class 'int'>

# List vs Tuple

# Feature	        List	        Tuple
# Brackets	         []	             ()
# Mutable	         Yes	         No
# Add elements	     Yes	         No
# Remove elements	 Yes	         No
# Modify elements	 Yes	         No
# Methods	         Many	         Two main methods



## IMPORTANT:

# Tuple uses ().

# Indexing starts from 0.

# Tuples are immutable (cannot be modified).
