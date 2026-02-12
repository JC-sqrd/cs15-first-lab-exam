from item import Item
from inventory import Inventory

#@author Julio Caesar Tadena


inventory : Inventory = Inventory()

def main():
    
    soap : Item = Item("Soap Bar", 100.00)
    toothpaste : Item = Item("Toothpaste", 200)
    hair_comb : Item = Item("Hair Comb", 80)
    
    #Initial items
    inventory.add_item(soap)
    inventory.add_item(toothpaste)
    inventory.add_item(hair_comb)
    
    inventory.update_quantity(soap.get_item_id(), 10)
    inventory.update_quantity(toothpaste.get_item_id(), 30)
    inventory.update_quantity(hair_comb.get_item_id(), 50)
    
    user_input()
    pass




def user_input():
    done : bool = False
    while not done:
        print("Please select what you want to do:")
        print("[1] Add Item")
        print("[2] Update Item Quantity" )
        print("[3] Display Items")
        print("[4] Calculate Total Price")
        print("[5] Exit Program")
        done = handle_input(input("Input: "))
    pass


def handle_input(input : str) -> bool:
    match input:
        case "1":
            print("-----ADD ITEM---------")
            add_item()
            return True
        case "2":
            print("------UPDATE QUANTITY-------")
            update_item_quantity()
            return True
        case "3":
            print("------DISPLAY ITEMS----------")
            display_items()
            return True
        case "4":
            print("--------TOTAL PRICE-----------")
            calculate_total_price()
            return True
        case "5":
            print("EXITING....")
            return True
        case _:
            return True
    return False

def add_item():
    done : bool = False
    item_name : str
    item_price : float
    while not done:
        print("Enter item name:")
        item_name = input()
        print("Enter item price:")
        item_price = input()
        item : Item = Item(item_name, float(item_price))
        inventory.add_item(item)
        done = True
    print()
    input("PRESS ANY KEY TO CONTINUE...")
    user_input()
    pass

def update_item_quantity():
    done : bool = False
    item_name : str
    new_quantity : int = 0
    while not done:
        print("Please enter item name: ")
        item_name = input()
        print("Please enter new item quantity")
        new_quantity = input()
        #Normalize input
        item_name = item_name.lower().replace(" ","")
        if inventory.update_quantity(item_name, new_quantity):
            print("Successfully updated item's quantity")
            done = True
        else:
            print("Operation unsuccessful, item is not in inventory")
            done = True
    print()
    input("PRESS ANY KEY TO CONTINUE...")
    user_input()
    pass

def display_items():
    for key in inventory.item_dict.keys():
        item_name : str = inventory.item_dict[key].item_name
        quantity = float(inventory.quantity_dict[key])
        total_item_price : float = inventory.item_dict[key].price * quantity
        item_price : float = inventory.item_dict[key].price
        print("Item name: " + item_name + " | Item price: " + str(item_price) + " | Quantity: "+ str(quantity) + " | Total Price: " + str(total_item_price))
    print()
    input("PRESS ANY KEY TO CONTINUE...")
    user_input()
    pass

def calculate_total_price():
    total : float = 0
    total_item_price : float
    for key in inventory.item_dict.keys():
        price : float = inventory.item_dict[key].price
        quantity : float = float(inventory.quantity_dict[key])
        total += price * quantity
    print("TOTAL INVENTORY PRICE: " + str(total))
    print()
    input("PRESS ANY KEY TO CONTINUE...")
    user_input()
    pass

main()