''' 1. A sports club has recorded the scores of several players and their names in two separate lists. 
Create a dictionary by combining the two lists using zip() and dict().
Print the dictionary. 
Then use a for loop to iterate through the dictionary and print each player's name and score.

'''
# your answer goes here.
""" 
players = ["Alexis", "Vidal", "Tudor", "Bonvallet", "Foullioux"]

scores = [230, 330, 45, 120, 222]

# Combine using zip
players_and_scores = dict(zip(players, scores))

# print

print(players_and_scores)

# Iterate to print each player/scores

for players, scores in players_and_scores.items():
    print(players, scores)
 """


''' 2. A small grocery store maintains two lists. 
One contains product names and the other contains the quantities available in stock. 
Create a dictionary by combining the two lists using zip(). 
Use the items() method and a for loop to display each product and its quantity. 
Ask the user to enter a product name and use an if condition to check whether the product exists in the dictionary. 
Display its quantity if it exists.

'''
# your answer goes here.

""" products = ["lettuces", "lemons", "tomatoes", "avocados", "watermelons"]

stock = [140, 223, 400, 110, 40]

# combine using zip

products_and_stock = dict(zip(products, stock))

for products, stock in products_and_stock.items():
    print(products, stock)

# Ask user to check if product exists

query = input("Enter a product name: ")

if query in products_and_stock.keys():
    print(f"Quantity is: {products_and_stock[query]}")
else:
    print("Product does not exist in stock")

 """

''' 3. A tuition class maintains two lists containing student names and their exam marks. 
Create a dictionary using zip() to combine the lists.
Ask the user to enter a student's name. 
If the student exists in the dictionary, display the mark 
and determine whether the student has passed or failed. 
If the student does not exist, display an appropriate message.

'''
# your answer goes here.
""" 
names = ["Bruce", "Adam", "Nicko", "Paul", "Janick", "Blaze"]
marks = [88, 90, 75, 44, 60, 20]

# Combine
gradebook = dict(zip(names, marks))

# User query
user_query = input("Enter a student name: ")

if user_query not in gradebook.keys():
    print("Student name not in this class")
else:
    mark = gradebook[user_query]
    print(f"Mark is: {mark}")
    if mark < 50:
        print(f"Student {user_query} has failed")
    else:
        print(f"Student {user_query} has passed")
 """

''' 4. A clothing store maintains two lists containing clothing item names and their prices. 
Create a dictionary using zip().
Use a for loop and the items() method to calculate the total value of all items in the store. 
Then ask the user to enter a clothing item and a new price. 
If the item exists, update its price. Otherwise, inform the user that the item does not exist.
Display the updated dictionary.

'''
# your answer goes here.

""" items = ["dress", "jumper", "tshirt", "gloves", "belts"]
prices = [100, 68, 20, 30, 45]

items_and_prices = dict(zip(items, prices))

total_value = 0

for item, price in items_and_prices.items():
    total_value += price

print(f"Total value of all items in store: {total_value}")

user_item = input("Enter a clothing item: ") 
user_price = int(input("Enter a new price for this item: "))

if user_item in items_and_prices.keys():
    items_and_prices[user_item] = user_price
else:
    print("Item does not exist")

print(items_and_prices)
    
 """


''' 5. A company maintains employee records using a nested dictionary. 
Each employee's ID is a key, and the value is another dictionary
containing the employee's first name, last name, department, and salary. 
Create records for at least three employees. 

Ask the user to enter an employee ID. 
If the employee exists, display their full name, department, and salary.
Otherwise, display an appropriate message.

'''
# your answer goes here.

# Nested list of employees, where ID is the key

employees={
     2112: {
         "First name": "Ned",
         "Last Name" : "Flanders",
         "Department": "Research & Devs",
         "Salary": 120000,
     },

     1212:{
         "First name": "Moe",
         "Last Name" : "Szyslak",
         "Department": "Product Manager",
         "Salary": 95000,
         },
     2211:{
         "First name": "Barney",
         "Last Name" : "Gumble",
         "Department": "Operations",
         "Salary": 180000
    }   
 }

# User enter employee ID, show or display error

while True: 

    user_query = int(input("Enter a valid employee ID: "))
    if user_query not in employees.keys():
        print("employee ID does not exist. Try again")
        continue
    else:
        print(employees[user_query]) 
    

 

''' 6. A hotel maintains a nested dictionary containing room information. 
Each room number is a key, and its value is another dictionary containing
the room type, price per night, and availability status. 
Create records for at least four rooms. 
Ask the user to enter a room number. If the room exists and is available, 
ask how many nights the guest wants to stay and calculate the total cost.
If the room is unavailable, display an appropriate message.
If the room number does not exist, inform the user. 
Use a while loop to allow the user to check multiple rooms until they type 'exit'.

'''

# your answer goes here.

# nested dictionary with room number as key 
# value is another dictionary containining room type, price per night, and availability status (boolean)

#  rooms = {
#     101: 
#         {
#         "room_type": "single",
#         "price_per_night": 80, 
#         "available": True
#         },
#     102: 
#         {
#         "room_type": "single",
#         "price_per_night": 80, 
#         "available": False,\
#         },
#     201: {
#         "room_type": "double", 
#         "price_per_night": 120, 
#         "available": True
#         },
#     202: {
#         "room_type": "suite",
#         "price_per_night": 150, 
#         "available": False
#         },
#     301: {
#         "room_type": "suite deluxe",
#         "price_per_night": 200, 
#         "available": True
#         },
# }

    
# while True:
#     user_query = input("Enter a room number, or type 'exit': ")
#     # break if user exits
#     if user_query == 'exit':
#         break
#     # transform to 'int' to evaluate room number
#     room_number = int(user_query)
    
#     # check if room exists, if not ask again
#     if room_number not in rooms.keys():
#         print(f"Room number {room_number} does not exist. Try again.")
#         continue
#     # Check if room is available
#     if rooms[room_number]["available"]== False:
#         print(f"Unfortunately room {room_number} is not available. \nTry another room.")
#         continue
#     # Ask number of nights
#     stay_duration = int(input("Enter the number of nights you want to stay: "))
    
#     # Compute cost (days ):
#     cost = stay_duration * rooms[room_number]["price_per_night"]
#     print(f"The total cost of your stay is: {cost}")
                 
"""
''' 7. A small delivery company maintains two lists. 
One contains delivery driver names and the other contains their daily delivery counts.
Use zip() to create a dictionary mapping each driver to their delivery count. 
Then create a nested dictionary to store additional information for each driver,
including their name, delivery count, and vehicle type.
Use a tuple to store the available vehicle types. 

Allow the user to search for a driver, add a new driver, or update an existing driver's delivery count 
using a while loop. Use if conditions to handle each operation.
When displaying the driver records, use a for loop and the items()
method to display all details. Ensure that the program handles cases where a driver does not exist.

CRU

'''

# your answer goes here.

"""
from pprint import pprint 

driver_names = ["Frodo", "Sam", "Aragorn", "Legolas", "Gimli"]
daily_delivery_counts = [18, 4, 0, 20, 16]

deliveries = dict(zip(driver_names,daily_delivery_counts))

# store vehicle types
vehicle_types = ("pony", "wagon", "boat", "ship", "minecart")

# Each driver's count and vehicle are at the same index as their name.
drivers_log = {}
for i in range (len(driver_names)):
   drivers_log[driver_names[i]] = {
                                "daily delivery count": daily_delivery_counts[i], 
                                'vehicle type': vehicle_types[i]
                                }

# test    
pprint(drivers_log)


menu = '''
1. View Driver
2. Update Driver
3. Create New Driver
4. Delete Driver
5. Exit Program
'''

def is_driver_available(name,drivers_log):
    """Return True if the name is a key in drivers_log."""
    if name in drivers_log:
        return True
    else: 
        return False


while True: 
    user_selection = int(input(menu))
    
    # View driver
    if user_selection==1:
        name = input("Enter the name of the driver you want to view:")
        if is_driver_available(name,drivers_log):
            print(drivers_log[name])
        else:
            # Code in case driver does not exist
            print("Driver does not exist. Try again.")
            continue
    # Update driver
    elif user_selection==2:
        name = input("Enter the name of the driver you want to update: ")
        if is_driver_available(name,drivers_log):
            daily_delivery_count = int(input("Enter the new delivery count for this driver: "))
            vehicle = input("Enter the new vehicle for this driver: ")
            drivers_log[name]= {
                                "daily delivery count": daily_delivery_count, 
                                'vehicle type': vehicle
                                }
            print("Succesfully updated driver")
        else:
            print("Driver does not exist. Try again or choose another option on the menu.")
            continue
    # Create driver
    elif user_selection==3:
        name = input("Enter the name of the driver you want to create: ")
        if is_driver_available(name,drivers_log):
            print("This driver already exists in our database. Try again or choose another option on the menu.")
            continue
        else:
            daily_delivery_count = int(input("Enter the new delivery count for the new driver: "))
            vehicle = input("Enter a vehicle for this driver: ")
            drivers_log[name]= {
                                "daily delivery count": daily_delivery_count, 
                                'vehicle type': vehicle
                                }
   # Delete driver
    elif user_selection==4:
        name = input("Enter the name of the driver you want to delete: ")
        if is_driver_available(name,drivers_log):
            del drivers_log[name]   
            print("Successfuly deleted driver")     
        else:
            print("This driver is not in our database. Try again or choose another option on the menu.")
            continue
            
    # Exit program
    elif user_selection==5:
      break
  
    # Handle invalid input
    else:
      print("Invalid input. Kindly provide a number between 1 and 5") 
    
