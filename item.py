
##Class for Item

class Item():
    
    
    def __init__(self, item_name : str, price : float):
        self.item_name = item_name
        self.price = price
        pass
    
    
    #Unique id 
    def get_item_id(self) -> str:
        id : str = self.item_name.lower().replace(" ", "")
        return id