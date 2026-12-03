''' 6. An online electronics store has a main inventory dictionary: {"Laptop": 12, "Mouse": 50, "Keyboard": 30, "Monitor": 8}.
A supplier sends a delivery dictionary: {"Mouse": 20, "Monitor": 5, "Webcam": 15, "Headset": 10}.
First make a backup of the inventory using copy(). 
Then use update() carefully so that quantities of items that already exist are ADDED to the existing stock 
instead of overwriting it, and new items are added as new entries. 
You will need a for loop together with the in keyword and get() to achieve this, 
because update() alone would overwrite values. 
After merging, loop through the inventory and print a warning for every item with fewer than 15 units 
using the format "LOW STOCK: item (quantity)". 
Finally print both the backup and the updated inventory to prove that the backup was not changed.

'''

# your answer goes here.

inventory = {
    "Laptop": 12,
    "Mouse": 50, 
    "Keyboard": 30, 
    "Monitor": 8
    }

delivery = {
    "Mouse": 20, 
    "Monitor": 5, 
    "Webcam": 15, 
    "Headset": 10
    }

inventory_copy = inventory.copy()

# Loop through the copy
# Note: Didn't use .get()
for item, stock in delivery.items():
    if item in inventory_copy.keys():
        # If present, add units delivered 
        updated_stock = {item : stock + inventory_copy[item]}
        inventory_copy.update(updated_stock)
    else:
        # Otherwise update the copy of the dictionary with new units
        new_item = {item : stock}
        inventory_copy.update(new_item)
    
    if stock < 15:
        print(f"LOW STOCK: Item {item} has only {stock} units remaining.")

print("Backup dictionary: ")    
print(inventory)

print("Updated dictionary: ")   
print(inventory_copy)

