
# Comprehension

# [expression for item in iterable if condition]

# 1. Expression. The operation or transformation applied to each item (e.g., x * 2, x.upper()).
# 2. Item. The variable representing each element in the sequence.
# 3. Iterable. The collection you are looping through.
# Condition (optional). A filter that only includes items evaluating to True (conditional logic if-else)


'''
create a list of numbers from 1 to 10 using list comprehension
and then print it

'''

num_list = []
for i in range(1,11):
    num_list.append(i)
print(num_list)


print([i for i in range(1,11)])

'''
you have been given below numbers 
use list comprehension to create a list of their squares
'''
nums = [1,2,3,4,5]

square = [i * i for i in nums]

print(square)

'''
you  have been given a list  of names. 
create a dictionary with the numbers of characters of the names 
'''

names = ['Praveen','Eugenio','Kelly','Ryan','Michael']

num_of_chars = [len(name) for name in names]

# list comprehensiosn with if conditions 

'''
create a new list containing 'fail' and 'pass'. 
pass if score is above 45 and fail otherwise
'''
scores = [35, 48, 72, 41, 90]

even_numbers = [number for number in scores if number % 2 == 0]

pass_or_fail =['pass' if score>=45 else 'fail' for score in scores]
print(pass_or_fail)

# Dictionary Comprehension Basics
# ----------------------------------------
# Dictionary comprehensions build key: value pairs in one line.

# Basic pattern:
# {key_expression: value_expression for item in collection}

# Manual dictionary:
squares = {
    1: 1, 
    2: 4, 
    3: 9, 
    4: 16, 
    5: 25}

#creating using a for loop
squares = {}
for i in range(1,6):
    squares[i]=i**2
print(squares)

squares = {i:i**2 for i in range(1,6) if i>3}
print(squares)

#you have been given a list of numbers 
# create a dictionary where the given numbers are the keys and their squares are the values
# numbers = [1, 2, 3, 4, 5]

# squares = {num:num**2 for num in numbers}

#recreate below dictionary with 'pass' or 'fail' instead of the score
# threshold is 50
student_scores = {'Roy': 45, 'Sharon': 32, 'Therese': 67, 'Niran': 89, 'Ravi': 32}

pass_or_fail = {name: "Pass" if score>50 else "Fail" for name,score in student_scores.items()}


# you have been given a list of prodcut names and prices
# create a dictionary with item name and 'expensive' or 'inexpensive' depending on a threshold 
# threshold should be 75

products = ['phone','shoes','tooth brush','iron']
prices = [500,100,15,200]

prices_dict = dict(zip(products,prices))

expensive_or_inexpensive = {products[i]:prices[i] for i in range(len(products))}
print(expensive_or_inexpensive)

# In-Class Exercise: Dictionary Comprehensions
# ----------------------------------------
'''Write a dictionary comprehension for each task:

1. Create a dictionary where numbers from 1 to 10 are the keys and their squares are the values.
2. Given `student_scores = {'Roy': 45, 'Sharon': 32, 'Therese': 67, 'Niran': 89}`, create a new dictionary containing only students who passed (score >= 45).
3. Given `products = {'Pen': 100, 'Book': 500, 'Bag': 2500}`, create a new dictionary where every price has a 10% discount.
4. Given `student_scores`, create a new dictionary mapping each student's name to either "Pass" (score >= 45) or "Fail" (score < 45).'''

# Cheat Sheet: Comprehension Patterns
# ----------------------------------------
# LIST COMPREHENSIONS (ordered sequence of values)
[expr for x in items]                        # transform
[expr for x in items if cond]                # filter
[a if cond else b for x in items]            # conditional transform
[x for row in matrix for x in row]           # flatten nested list

# DICTIONARY COMPREHENSIONS (key-value pairs)
{k: v for x in items}                        # build dict
{k: v for k, v in d.items() if cond}         # filter dict
{k: (a if cond else b) for k, v in d.items()}# conditional value



# Nested List Comprehensions
# ----------------------------------------
# A comprehension can contain more than one for loop.
numbers = [
    [1, 2, 3],
    [4, 5, 6]
]

# numbers = [1,2,3,4,5,6] #sum()
# merged_numbers = numbers[0] + numbers[1] #numpy 


# Flatten a 2D list into a single 1D list:
flattened = [
    number
    for row in numbers   # [1, 2, 3]
    for number in row
]
print('flattened list', flattened)    # [1, 2, 3, 4, 5, 6]

# Equivalent normal loops (outer loop first, inner loop second):
# flattened = []
# for row in numbers:
#     for number in row:
#         flattened.append(number)

# When to Use Comprehensions (and Summary)
# ----------------------------------------
'''Use a comprehension when:
- The operation is simple and fits cleanly on one line.
- You are creating, transforming, or filtering a collection.
- The resulting code is immediately easy to read.

Use a normal for loop when:
- There are multiple steps or complex branching conditions.
- Nested loops make the comprehension hard to follow.

Four questions to ask before writing any comprehension:
1. What collection type do I want to create? ([], {}, or tuple())
2. What data am I iterating through?
3. What expression should happen to each item?
4. Do I need to filter items with an if condition?'''