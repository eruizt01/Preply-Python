''' Delivery Service Management System
Create a program for a delivery company to manage its daily deliveries.
The company wants to record information about all deliveries assigned to its delivery drivers.
Ask how many deliveries need to be registered.
For each delivery, ask for:
Customer name
Delivery distance in kilometres
Package weight in kilograms
Delivery priority (Normal, Express, or Urgent)
Store each delivery as a tuple containing the customer's name, distance, weight, and priority.
Store all deliveries in a list.
Use a dictionary to define the delivery charges:
Normal: 200
Express: 500
Urgent: 1000
Calculate the delivery charge using the following rules:
Every delivery has a base charge based on its priority.
Add 50 for every kilometre travelled.
If the package weighs more than 10 kg, add an additional 500.'''

#List to store all deliveries
deliveries = []

#Dictionary with deliveries rates

rates = {
    "Normal": 200,
    "Express": 500,
    "Urgent": 1000
}

#Input number of deliveries
num_of_deliveries = int(input("Enter the number of deliveries you need to register: "))

for i in range(num_of_deliveries):
    name = input(f"Enter customer {i + 1} name: ")
    distance = int(input("Enter distance (kms): "))
    weight = int(input("Enter weight (kg): "))
    priority = (input("Enter priority: "))
    # Store in tuple inside the deliveries list
    delivery = (name, distance, weight, priority)
    deliveries.append(delivery)

# set variable to store charge
charge = 0

for delivery in deliveries:
    base = rates[delivery[3]]
    kms_travelled = 50  * delivery[1]
    charge = base * kms_travelled
    if delivery[2] > 10:
        charge = charge + 500
    print("     **************      ")
    print (f"Delivery details: Client name = {delivery[0]}, distance = {delivery[1]}kms., weight = {delivery [2]}kgs., priority = {delivery[3]}")
    print(f"Total charge for client {charge:.0f}")
    print("     **************      ")
    print()    
    
