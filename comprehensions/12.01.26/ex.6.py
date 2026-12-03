''' 6. A cinema chains regional office keeps daily ticket sales inside a nested list,
where each inner list represents a branch and contains integer ticket counts for each screening room. 
First use a nested list comprehension to flatten all screening room counts into a single 1D list,
then use a list comprehension to calculate the total revenue per room if each ticket costs a price collected from user input.

'''

# Regional office keeps branches in inside lists (all of which have different room)
daily_sales = [
    [42, 35, 18],  #
    [27, 51],      
    [33, 20, 46],
    [120, 98, 76, 79],  
]

# flatten to 1D list with screening rooms
room_count = [
    room
    for branch in daily_sales  
        for room in branch     
]

print(room_count)

# Get ticket price from user
ticket_cost = int(input("Enter price per ticket: "))

# compute total rvenue
revenue_per_room = [room * ticket_cost for room in room_count]
print(revenue_per_room)