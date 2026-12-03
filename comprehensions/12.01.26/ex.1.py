''' 1. A green grocer wants a quick price tag list in uppercase 
for items in their daily produce basket. 
Given a list of lowercase fruit and vegetable names, use a list comprehension to build a new list 
where every item name is converted to uppercase and print the result.

'''

produce = ["apples", "durians", "bananas","tomatoes", "lettuce"]

# convert to uppercase
produce_upper = [product.upper() for product in produce]

print(produce_upper)