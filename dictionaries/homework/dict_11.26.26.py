''' 2. A gym is creating a simple membership management program.

Create a dictionary where each key is a membership ID 
and each value is another dictionary containing the member's name, age, and membership type.
Allow the user to enter a membership ID and display the corresponding member's information. 
If the membership ID does not exist, display an appropriate message.
Use a while loop to allow the user to search for multiple members until they choose to exit.

- entering and ID (information about the user)
- entering an incorrect ID (display message)
- entering 'exit' (exit the program)

'''
#your answer goes here.
"""" 
members = {
    "1111" : {
        "name" : "Keanu",
        "age" : 65,
        "membership_type" : "Unlimited"    
    },
    '2222': {
        "name": "Claudia", 
        "age": 36, 
        "membership_type": "Basic"
        },
    '3333':  {
        "name": "Matt", 
        "age": 28,
        "membership_type": "Premium"
        },
    '4444': {
        "name": "Julia",
        "age": 42, 
        "membership_type": "Unlimited"
        },
    '5555': {
        "name": "Maks",
        "age": 51, 
        "membership_type": "Basic"
        },
    '6666': {
        "name": "Valentina", 
        "age": 23, 
        "membership_type": "Premium"
        }
}

while True:
    user_query = input("Enter member ID or type 'exit': ")
    if user_query == 'exit':
        break
    if user_query in members.keys():
        print(members[user_query])
    else:
        print("Member ID does not exist. Try again.") 
   


''' 3. A small electronics store wants to manage its product catalog.

Create a list of dictionaries where each dictionary contains a product ID, product name, price, and stock quantity.

Create a function called display_products() that iterates through the list and displays the details of every product.

Create another function called add_product() that asks the user for the details of a new product and adds it to the list.

Create a menu using a while loop that allows the user to display all products_catalog, add a new product, or exit the program.

'''

# your answer goes here.

""" 
""" 
products_catalog = [
    {
        "ID" :1111,
        "name" : "USB charger",
        "price": 5,
        "stock" : 100,
     },
     {
        "ID": 2222, "name": 
        "HDMI cable", 
        "price": 12, 
        "stock": 45
    },
    {
        "ID": 3333, 
        "name": "Wireless mouse", 
        "price": 25, 
        "stock": 30
        },
    {
        "ID": 4444, 
        "name": "Monitor", 
        "price": 18, 
        "stock": 20
        }
]

def display_products(products_catalog):
   # Display all products_catalog 
    for product in products_catalog:
        # print(product)
        print(f"ID: {product['ID']}")
        print(f"Name: {product['name']}")
        print(f"Price: {product['price']}")
        print(f"Stock: {product['stock']}")
        print()

def add_products(products_catalog):
    # Ask for details and add a new product 
    product_id = int(input("Add a product ID: "))
    name = (input("Add a product name: "))
    price = int(input("Add a price for this product: "))
    stock = int(input("Enter the stock: "))

    products_catalog.append(
            {
        "ID": product_id, 
        "name": name, 
        "price": price, 
        "stock": stock
        }
    )
menu = '''
1. View All Items
2. Add Item
3. Exit Program
'''

while True:
    user_choice = (input(menu))
    if user_choice == '1':
        display_products(products_catalog)
    elif user_choice == '2':
        add_products(products_catalog)
    elif user_choice == '3':
        break
    else:
        print("Wrong input. Type options 1, 2 or 3.")        
 """

''' 4. A hotel wants to manage its room reservations.

Create a nested dictionary where each key represents a room number
and each value contains the guest's name, number of nights booked, and payment status.

Create the following functions:

add_booking() to add a new booking.
display_bookings() to display all room bookings.
update_booking() to allow the user to update the guest's name, number of nights, or payment status for a selected room.
delete_booking() to remove a booking from the system.
Use a menu and a while loop to allow the user to repeatedly perform these operations.

Prevent the user from adding a booking to a room that is already occupied.

'''

# your answer goes here.
""" 
bookings = {
    101: {
        "name" : "John Smith",
        "nights": 3,
        "payment" : "Pending",
    },

    102: {
        "name": "Anna Grant",
        "nights": 2,
        "payment": "Paid",
    },
    103: {
        "name": "David Lee",
        "nights": 5,
        "payment": "Pending",
    },
    104: {
        "name": "Pierre Loomis",
        "nights": 1,
        "payment": "Paid",
    }
}



def add_booking(bookings):
    room = int(input("Select the room you want to book: "))
    # check if occupied
    if room in bookings.keys():
        print("Room occupied. Try another room or choose the option 'Update Booking'.")
        return
    else:
        name = input ("Enter guest name and last name: ")
        nights = int(input("Enter number of nights for guest: "))
        payment = input ("Enter payment status: ")
    bookings[room] = {
        "name": name,
        "nights": nights,
        "payment": payment,
    }
    print("Booking sucessfully added.")

def display_bookings(bookings):
# display all room bookings
    for booking in bookings.items():
        print(f"{booking}\n")

def update_booking(bookings):
    room = int(input("Select the room you want to update: "))
    #check if room exists
    if room not in bookings.keys():
        print("Room does not exist. Try again.")
        return False
    name = input ("Enter guest name and last name: ")
    nights = int(input("Enter number of nights for guest: "))
    payment = input ("Enter payment status: ")
    
    bookings[room] = {
        "name": name,
        "nights": nights,
        "payment": payment,
    }
    print("Booking sucessfully updated.")
    

def delete_booking(bookings): # validate
# remove booking
    room = int(input("Select the room you want to delete: "))
    bookings.pop(room)
    print("Booking deleted")

menu = '''
1. View All Bookings
2. Add Booking
3. Update Booking
4. Delete Booking
5. Exit Program
'''


while True:
    user_choice = (input(menu))
    if user_choice == '1':
       display_bookings(bookings)
    elif user_choice == '2':
        add_booking(bookings)
    elif user_choice == '3':
        update_booking(bookings)
    elif user_choice == '4':
        delete_booking(bookings)
    elif user_choice == '5':
        break
    else:
        print("Wrong input. Type options 1 to 5 only")    """
 



''' 5. A delivery company wants to maintain records of its delivery drivers and their completed deliveries.

Create a dictionary where each key represents a driver ID and each value is a
nested dictionary containing the driver's name, vehicle type, and a list of completed delivery records.

Each delivery record should be a dictionary containing a delivery location and delivery fee.

Create the following functions:

add_driver() to register a new driver.
add_delivery() to add a delivery record to an existing driver.
display_driver() to display a driver's details and delivery history.
calculate_total() to calculate and display the total delivery fees earned by a selected driver.
Allow the user to select these operations through a menu.

Handle situations where the driver ID does not exist.

'''

# your answer goes here.
''' 6. A school wants to build a student grade management system.

Create a dictionary where each key represents a student ID and each value contains the student's name, grade level, and a dictionary of subjects with their corresponding marks.

Create the following functions:

add_student() to register a new student.
add_marks() to add or update marks for a subject belonging to a selected student.
display_student() to display a student's information and subject marks.
calculate_average() to calculate the average marks of a selected student.
display_top_student() to identify the student with the highest average mark among all registered students.
Use a menu-driven program with a while loop.

Handle situations where a student ID does not exist and where a student has no marks recorded.

'''

# your answer goes here.



''' 7. A small car rental company wants to build a vehicle rental management system.

Create a dictionary where each key represents a vehicle ID and each value is a nested dictionary containing the vehicle's brand,
model, daily rental rate, availability status, and a list of rental records.

Each rental record should contain the customer's name, number of rental days, and total rental cost.

Create the following functions:

add_vehicle() to register a new vehicle.
display_vehicles() to display allvehicles and their availability.
rent_vehicle() to rent an available vehicle, calculate the rental cost, create a rental record, and update its availability.
return_vehicle() to mark a rented vehicle as available again.
display_rental_history() to display all rental records for a selected vehicle.
calculate_revenue() to calculate the total rental revenue earned from all vehicles.
Use a menu-driven program with a while loop.

Prevent users from renting unavailable vehicles. Handle invalid vehicle IDs and invalid menu selections.

'''

 # your answer goes here.
from datetime import date

def rental_cost(expected_return_date, pickup_date, daily_rental_rate):
    rental_days = (expected_return_date - pickup_date).days  
    return int(rental_days * daily_rental_rate)
    

vehicles = {
    1111:{
        "brand":"Subaru",
        "model":"Impreza",
        "daily rental rate": 90,
        "availability status": False,
        "rental record": [
                        {
                "customer": "Sherlock",
                "pickup date": date(2026, 11, 11),
                "expected return date": date(2026, 11, 13),
                "return date": date(2026, 11, 13),
                "rental cost": rental_cost(date(2026, 11, 13), date(2026, 11, 11), 90)
            },
            {
                "customer": "Frodo",
                "pickup date": date(2026, 11, 28),
                "expected return date": date(2026, 12, 3),
                "return date": None,
                "rental cost": rental_cost(date(2026, 12, 3), date(2026, 11, 28), 90)  
            },
        ]
    },
    2222: {
        "brand": "Toyota",
        "model": "Corolla",
        "daily rental rate": 65,
        "availability status": True,
        "rental record": [
            {
                "customer": "Harry",
                "pickup date": date(2026, 11, 4),
                "expected return date": date(2026, 11, 7),
                "return date": date(2026, 11, 7),
                "rental cost": rental_cost(date(2026, 11, 7), date(2026, 11, 4), 65) 
            },
            {
                "customer": "Megan",
                "pickup date": date(2026, 11, 19),
                "expected return date": date(2026, 11, 22),
                "return date": date(2026, 11, 22),
                "rental cost": rental_cost(date(2026, 11, 22), date(2026, 11, 19), 65) 
            },
        ],
    },
    3333: {
        "brand": "Honda",
        "model": "Civic",
        "daily rental rate": 70,
        "availability status": False,
        "rental record": [
            {
                "customer": "Jekyll",
                "pickup date": date(2026, 11, 29),
                "expected return date": date(2026, 12, 3),
                "return date": None,
                "rental cost": rental_cost(date(2026, 12, 3), date(2026, 11, 29), 70) 
            },
        ],
    },
    4444: {
        "brand": "Mazda",
        "model": "CX-5",
        "daily rental rate": 95,
        "availability status": True,
        "rental record": [],
    },
}


def display_vehicles(vehicles):
#display all vehicles and their availability.
    for vehicle_id, car in vehicles.items():
        print(f"ID: {vehicle_id}")
        print(f"Brand: {car['brand']}")
        print(f"Model: {car['model']}")
        print(f"Daily rental rate: {car['daily rental rate']}")
        print(f"Availability: {car['availability status']}")
        print() 
        

def add_vehicle(vehicles):
#register a new vehicle.
    vehicle = input("Enter ID for the new vehicle: ")
    vehicle_id = int(vehicle)
    # check if the vehicle is there already
    if vehicle_id in vehicles:
        print("This vehicle already exists. Try again.")
        return False
    brand = input("Enter new vehicle brand: ")
    model = input("Enter new vehicle model: ")
    rate = int(input("Enter daily rental rate: "))
    # We assume a new vehicle is available and that has no rental records
    
    vehicles[vehicle_id] =  {  
        "brand": brand,
        "model": model,
        "daily rental rate": rate,
        "availability status": True,
        "rental record" : []
    }


def rent_vehicle(vehicles): 
# rent an available vehicle, calculate the rental cost, create a rental record, and update its availability.
    # first I will display all available vehicles
    print("Available vehicles: ")
    available= []
    for vehicle_id, car in vehicles.items():
        if car["availability status"]:
            available.append(vehicle_id)
    print(available)
    
    
    # If car is available to rent        
    vehicle = input("Choose a vehicle to rent: ")
    vehicle_to_rent = int(vehicle)                        
    if vehicle_to_rent not in available:
        print("Not an available vehicle ID. Try again.")
        return
    else:
        customer_name = input("Enter customer name: ")
        pickup_date = date.fromisoformat(input("Enter pickup date (YYYY-MM-DD): "))
        expected_return_date = date.fromisoformat(input("Enter the date you will return the car (YYYY-MM-DD): "))
        
        new_rental_record = { 
                "customer": customer_name,
                "pickup date":pickup_date,
                "expected return date":expected_return_date,
                "return date": None,
                "rental cost": rental_cost(expected_return_date, pickup_date, vehicles[vehicle_to_rent]["daily rental rate"])
        }
        vehicles[vehicle_to_rent]["rental record"].append(new_rental_record)
        # Set availability_status to False
        vehicles[vehicle_to_rent]["availability status"] = False

                           
def return_vehicle(vehicles): 
# list of rented vehicles (where available == False)
    not_available= []
# Get a list of not available
    for vehicle_id, car in vehicles.items():
        if not car["availability status"]:
            not_available.append(int(vehicle_id))
            
    vehicle_to_rent = input("Choose a vehicle to return: ")
    vehicle_id = int(vehicle_to_rent)

    if vehicle_id not in not_available:
        print("This vehicle does not appear to be in our list of vehicles to return. Try again.")
        return
# Proceed with the return
    car = vehicles[vehicle_id]
    return_date = date.fromisoformat(input("Enter return date (YYYY-MM-DD): "))
    car["rental record"][-1]["return date"]= return_date
    car["availability status"]= True

def display_rental_history(vehicles):
#display all rental records for a selected vehicle.
    vehicle = input("Enter the vehicle ID: ")
    vehicle_id = int(vehicle)
    if vehicle_id not in vehicles.keys():
        print("Vehicle not in database. Kindly Try again.")
        return False
# vehicle ID exist, print rental record    
    car = vehicles[vehicle_id]
    for rental in car["rental record"]:
        print(rental)


def calculate_revenue(vehicles):
# calculate the total rental revenue earned from all vehicles.
    total_revenue = 0
    for car in vehicles.values():             
        for rental in car["rental record"]:  
                total_revenue += rental["rental cost"] 
    
    print(f"Total revenue: {total_revenue}")


menu = '''
1. View all vehicles
2. Add a vehicle
3. Rent a vehicle
4. Return a vehicle
5. Display rental history
6. Display total revenue
7. Exit Program
'''

# Display menu
while True:
    user_choice = (input(menu))
    if user_choice == '1':
       display_vehicles(vehicles)
    elif user_choice == '2':
        add_vehicle(vehicles)
    elif user_choice == '3':
        rent_vehicle(vehicles)
    elif user_choice == '4':
        return_vehicle(vehicles)
    elif user_choice == '5':
        display_rental_history(vehicles)
    elif user_choice == '6':
        calculate_revenue(vehicles)
    elif user_choice == '7':
        break
    else:
        print("Wrong input. Type options 1 to 7 only")   