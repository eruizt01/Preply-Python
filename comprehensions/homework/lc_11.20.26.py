

''' 1. A bookstore keeps track of the prices of 10 books. 
Write a Python program using list comprehension to create a list of numbers from 1 to 10 representing book IDs. 
Print the list. 
Then use another list comprehension to create a list containing the squares of those IDs and print it.

'''

# your answer goes here.

""" book_ids = [i for i in range(1,11)]
print(book_ids)

square_ids = [i * i for i in book_ids]
print(square_ids)
 """

''' 2. A delivery company has a list of delivery distances in kilometers. 
Create a list containing the distances in miles by using list comprehension. 
Then create another list containing only the distances that are greater than 10 kilometers 
using list comprehension. 
Print both lists.

'''
#your answer goes here.

""" distances_in_kms = [8, 22, 43, 9, 5, 21]

# compute miles to kms (1km = 0.62 miles)
distances_in_miles = [i * 0.62 for i in distances_in_kms]

#list only with distances over 10km
over_10_kms = [i for i in distances_in_kms if i > 10]

# print

print(f"Distances in miles: {distances_in_miles}")
print(f"Distances over 10km {over_10_kms}") """


''' 3. A school maintains a list of student names. 
Create a dictionary using dictionary comprehension 
where each name is a key and the number of characters in that name is the value. 
Then ask the user to enter a name and use an if condition to check 
whether that name exists in the dictionary. 
Display an appropriate message.

'''

#your answer goes here.

""" 
# students list
students = ["John", "Charly", "Fito", "Jazmin", "Kyle", "Carol"]

#create dictionary
#name is a key and the number of characters in that name is the value

students_id = {student:len(student) for student in students}

# query to look for a student
query = input("Enter a student name: ")

# check if user exists:
if query in students_id.keys():
    print(f"{query} is a student in this class")
else:
    print(f"{query} is not a student in this class") """

''' 4. A cafe maintains a list of menu items and their prices. 
Create a list of prices using list comprehension. 
Ask the user to enter a budget. 
Use list comprehension to create a new list containing only the prices that are within the user's budget. 
Use a for loop to display the affordable items and their prices.

'''
#your answer goes here.
""" 
menu = ["pizza", 15, "burger", 13, "fries", 7, "coke", 3, "hot-dog", 10]

# list of prices
# We know prices are all ints
prices = [i for i in menu if type(i)== int]

# Ask for a budget
user_budget = int(input("Enter a budget: "))

# List of affordable items only those prices in budget
affordable_prices = [i for i in prices if i <= user_budget]
print(affordable_prices)

for i in range (len(menu)):
    if menu[i] in affordable_prices:
        item = menu[i-1]
        price = menu[i]
        print(item, price) """

''' 5. A fitness center records the daily step counts of a member for one week in a list.
Use list comprehension to create a new list containing only the days where the member walked 
at least 8000 steps. 
Create another list containing the step counts converted into thousands of steps.
Use a tuple to store the days of the week. 
Display the filtered step counts and the corresponding days using a for loop.

'''

#your answer goes here. 

""" daily_steps = [8500, 5800, 12000, 7980, 10300, 6043, 11211]

over_8000_steps = [steps for steps in daily_steps if steps >= 8000]
daily_steps_in_1000s = [steps/1000 for steps in daily_steps]

days_of_the_week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

for i in range (len(days_of_the_week)):
    if daily_steps[i] in over_8000_steps:
        print(days_of_the_week[i],daily_steps[i]) 
        """

#your answer goes here.
''' 6. A small electronics store maintains a dictionary containing product names and their stock quantities.
Use dictionary comprehension to create a new dictionary containing only 
products with fewer than 10 units in stock.
Ask the user to enter a product name and quantity to restock.
Use a while loop to allow the user to continue restocking until they type 'exit'. 
Use if conditions to check whether the product exists and whether the entered quantity is valid.
Update the original dictionary and print the inventory after each update.

'''
#your answer goes here.
""" 
stock = {
    "USB-C cables": 24,
    "phone chargers": 12,
    "wireless mice": 8,
    "HDMI cables": 15,
    "Bluetooth speakers": 5,
    "wireless earbuds": 0,
}
# new dictionary containing only products with fewer than 10 units in stock.

low_stock = {item : units for item, units in stock.items() if units < 10}

print(low_stock)

#Ask the user to enter a product name and quantity to restock.

while True:
    item_to_restock = input("Enter a product name to restock, or exit to quit: ")
    if item_to_restock == 'exit':
        break
    if item_to_restock not in stock:
        print("Item not in stock. Try again")
        continue
    units_to_restock = int(input("Enter number of units to restock: "))
    if units_to_restock < 1:
        print("Enter at least one unit. Try again.")
        continue
    units_after_restock = stock[item_to_restock] + units_to_restock
    stock[item_to_restock]= units_after_restock   
    print(stock)

 """


''' 7. A travel agency maintains a list of customer bookings. 
Each booking is represented by a dictionary containing the customer's name, 
destination, number of travel days, and daily hotel cost. 
Create a list of customer names using list comprehension.
Create another list containing the total hotel cost for each booking using list comprehension.
Create a dictionary using dictionary comprehension where each customer's name is a key 
and the total hotel cost is the value.

Ask the user to enter a customer's name. 
Use if conditions to check whether the customer exists. 
If the customer exists, display their booking details and total hotel cost.
Otherwise, display an appropriate message. Use a while loop to allow the user to search for multiple customers until they type 'exit'.

'''

#your answer goes here.

# Bookings is a list of dictionaries

bookings = [
    {
        "name": "Kirk", 
        "destination": "Cancun", 
        "days": 3, 
        "daily_hotel_cost": 100
        },
    {  
        "name": "Spock", 
        "destination": "Fiji",
        "days": 2, 
        "daily_hotel_cost": 80
        },
    
        {"name": "Uhura", 
         "destination": "Maui", 
         "days": 4,
         "daily_hotel_cost": 120
         },
        
]

# list of customer names using list comprehension.
customer_names = [booking["name"] for booking in bookings]
print(customer_names)

#list containing the total hotel cost for each booking using list comprehension.

cost_per_booking = [booking["daily_hotel_cost"] for booking in bookings]
print(cost_per_booking)
# dictionary comprehension where each customer's name is a key hotel cost is the value.

customer_and_cost = {booking["name"]:booking["daily_hotel_cost"] for booking in bookings}
print(customer_and_cost)

# Ask the user to enter a customer's name. 
# check whether the customer exists. 
# If the customer exists, display their booking details and total hotel cost or show an appropriate message.
# Use a while loop to allow the user to search for multiple customers until they type 'exit'.

while True:
    name = input("Enter a customer name or type 'exit': ")
    if name == 'exit':
        break
    for i in range(len(bookings)):
        if name in bookings[i]["name"]:  #Kirk > ['K','i','r','k'] 
            print(f"Username details: {bookings[i]}")
            break
    else:
        print(f"{name} does not exist in our database. Try again")

