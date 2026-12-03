''' 3. A warehouse manager is reviewing stock counts across several aisles. 
Given a list of integer stock quantities, use a list comprehension with an if-else condition 
to create a new list that labels each count as "Reorder" if it is less than 15, or "In Stock" otherwise.
'''

stock = [300, 20, 44, 3, 40, 10, 9, 0, 32, 15]

labelled_stock = ["Reorder" if product <15 else "In Stock" for product in stock ]
print(labelled_stock)

