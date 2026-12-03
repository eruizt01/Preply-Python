''' 4. A pharmacy system tracks medicine names and their unit prices in two separate lists of equal length. 
Combine them into a dictionary where each medicine name maps to its price, 
then use a dictionary comprehension to build a new dictionary containing only medicines priced below a maximum budget entered by the user.

'''

medicines = ["paracetamol", "aspirin", "ibuprofen", "vitamin C", "antibiotics"]
prices = [10, 3, 7, 1, 30]

# dict to match medicine to price
priced_items = dict(zip(medicines, prices))
print (priced_items)

# enter user budget
budget = int(input("Enter your budget: "))

# dict containing medicine:price within budget
in_budget = {medicine:price for medicine, price in priced_items.items() if price <= budget}  
print(in_budget)