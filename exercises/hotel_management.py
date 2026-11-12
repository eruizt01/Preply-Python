""" 
Create a program for a hotel receptionist to manage room reservations.
The hotel has the following room types and their nightly rates:
Single: 5000
Double: 8000
Suite: 15000
Use a dictionary to store the room types and their rates.
Ask how many customers need reservations.
For each customer, ask for their name, room type, and number of nights they want to stay.
Validate the room type using a while loop. If the customer enters an invalid room type, ask again.
Store each reservation as a tuple containing the customer's name, room type, and number of nights.
Store all reservations in a list.
Calculate the total bill for each customer.
If a customer stays for more than 5 nights, apply a 15 percent discount.
Display all customer reservations and their final bills.
Finally, calculate and display the total revenue expected by the hotel.
 """
 
 
 # Use a dictionary to store the room types and their rates
 
room_types = {
            "Single": 5000,
            "Double": 8000, 
            "Suite": 15000
            } 

#reservations list

reservations_list = []

#Ask user number of reservations
num_of_reservations = int(input("Enter the number of reservations that you need: "))

# Loop to get each reservation's details
for i in range(num_of_reservations):
    if num_of_reservations == 1:
        name = input(f"Enter customer name: ")
    else:
        name = input(f"Enter customer {i + 1} name: ")
    room_type = input("Enter the room type: ")
    # While loop to make sure user enters correct number of nights.
    while room_type not in room_types:
        room_type = input("Incorrect room type. Enter Single, Double or Suite: ")
    number_of_nights = int(input("Enter number of nights: "))
    # Store in tuple inside the reservation list
    reservation = (name, room_type, number_of_nights)
    
    reservations_list.append(reservation)
    
# Calculate bills
# Retrieve value according to room_type

bill = 0
total_income = 0


for reservation in reservations_list:
    client_name = reservation[0]
    room_type = reservation[1]
    num_rooms = reservation[2]
    # Find the rate in room_types  dictionary and multiply per number of nights
    bill = room_types.get(room_type) * num_nights
    # Consider 15% discount in case client stays for more than 5 nights
    if num_nights> 5:
        bill = bill * 0.85
    
   # Add bill to reservation 
    reservation += (bill,)
    reservation = reservation + (bill,)

    (name,room_type,num_rooms,bill)
    
    # reservation[(reservation)(bill), ...]

    
    total_income = total_income + bill
    # Print details + bill
    print("     **************      ")
    print(f"Reservation details: client name = {client_name}, room type = {room_type}, number of nights = {num_nights}")
    print (f"The bill for client {client_name} is {bill:.0f}")
    print("     **************      ")
    print()
    
# Print total income
print(f"Total income for the hotel is: {total_income:.0f}")
print()
