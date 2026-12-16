### --------------------- Loops with collections ------------------- ###

## 1. Loop with list

fruits = ["apple", "banana", "grapes", "mango"]

for fruit in fruits:
    print(fruit)

# apple
# banana
# grapes
# mango




## 2. Loop with tuple

numbers = (10, 20, 30, 40)

for num in numbers:
    print(num)

# 10
# 20
# 30
# 40




## 3. Loop with set

colors = {"blue", "orange", "black", "yellow"}

for color in colors:
    print(color)

# black
# blue
# orange
# yellow





## 4. Loop with dictionary

idiots = {
    "No_1_idiot" : "bounii",
    "No_2_idiot" : "lambuu",
    "No_3_idiot" : "pal"
}

for idiot in idiots:
    print(idiot)

# No_1_idiot
# No_2_idiot
# No_3_idiot



## To access both keys and values, use .items()

for key, value in idiots.items():
    print(key, ":", value)

# No_1_idiot : bounii
# No_2_idiot : lambuu
# No_3_idiot : pal




## 5. Using for loop with range() and len()

numbers = [10, 20, 30, 40, 50]

for i in range(len(numbers)):
    print(numbers[i])

# 10
# 20
# 30
# 40
# 50



## 6. Using enumerate() with collections

colors = ["Yogitha", 18, 95.5]

for index, value in enumerate(colors):
    print(index, value)

# 0 Yogitha
# 1 18
# 2 95.5



### ----- Practice Programs ------ ###

## 1. Print all numbers in a list.
# numbers = [10, 20, 30, 40]


numbers = [10, 20, 30, 40]

for i in numbers:
    print(i)

# 10
# 20
# 30
# 40




## 2. Print all elements in a tuple.
## animals = ('dog', 'cat', 'lion')

animals = ("dog", "cat", "lion")

for animal in animals:
    print(animal)

# dog
# cat
# lion




# 3. Print only even numbers from a list.
# numbers = [1, 2, 3, 4, 5, 6]


numbers = [1, 2, 3, 4, 5, 6]

for i in numbers:
    if i % 2 == 0:
        print(i)

# 2
# 4
# 6




# 4. Print all keys and values in a dictionary.
# student = {'name': 'Poojitha', 'branch': 'CSE'}


student = {"name": "Poojitha", "branch" : "CSE"}

for key, value in student.items():
    print(key, ":", value)

# name : Poojitha
# branch : CSE




# 4. Print all keys and values in a dictionary.
# student = {'name': 'Poojitha', 'branch': 'CSE'}


numbers = [10, 20, 30, 40]

print(sum(numbers))

# 100