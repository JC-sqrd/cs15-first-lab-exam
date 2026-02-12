from item import Item

class Inventory():
    
    
    def __init__(self):
        self.item_dict = {}
        self.quantity_dict = {}
        pass
    
    def add_item(self, item : Item) -> bool:
        item_id : str = item.get_item_id()
        
        #If item is fresh in the Inventory
        if item_id not in self.item_dict.keys():
            #Initialize
            self.item_dict[item_id] = item
            self.quantity_dict[item_id] = 1
            return True
        #If item is already in inventory, notify.
        return False
    
    
    def update_quantity(self, item_id : str, new_quantity : int) -> bool:
        #Check if item is in the inventory
        if item_id in self.item_dict.keys():
            self.quantity_dict[item_id] = new_quantity
            return True
        #If item is not in inventory, notify.
        return False
    
    def get_item_quantity(self, item : Item) -> int:
        item_id : str = item.get_item_id()
        if item_id in self.quantity_dict.keys():
            return self.quantity_dict[item_id]
        return -1
    
    
    
    def calculate_total_value(self):
        pass
    