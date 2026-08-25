#CREATE table w/ columns and CONSTRAINTS
#Includes read/write commands limited to single row scope
#Incorporates validation, logic and conditionals into those read/write commands
#def __str__(self) for print(row)

#CREATE TABLE pokemon_species ps (id INT PRIMARY KEY, name VARCHAR(20), etc..)
class Ps:
    def __init__(self, id:int, name:str, type:str, price:float, qty:int)->None:
        if id is None:
            raise ValueError("An ID must be provided.")
        
        self.__id=id
        self.name=name
        self.type=type
        self.price=price
        self.qty=qty

    # ---getters--- 
    # SELECT %s FROM column  
    @property
    def id(self)->int:
        return self.__id
    @property
    def name(self)->str:
        return self.__name
    @property
    def type(self)->str:
        return self.__type
    @property
    def price(self)->float:
        return self.__price
    @property
    def qty(self)->int:
        return self.__qty

    #---setters---
    #UPDATE trainers SET col1=value1, col2,value2, etc..
    #we skip id as a setter because it's usually a PK
    @name.setter 
    def name(self, value:str)->None:
        #NOT NULL constraint 
        if not value:
            raise ValueError("You must enter a name! It cannot be empty.")
        self.__name=value

    @type.setter 
    def type(self, value:str)->None:
        #NOT NULL constraint 
        if not value:
            raise ValueError("You must enter a type! It cannot be empty.")
        self.__type=value

    @price.setter
    def price(self, value:float)->None:
        #NOT NULL constraint NOT negative constraint 
        if value is None or value < 0:
            raise ValueError("The price cannot be empty or negative!")
        self.__price=value

    @qty.setter
    def qty(self, value:int) ->None:
        #NOT NULL constraint NOT negative constraint         
        if value is None or value < 0:
            raise ValueError("The quantity must not be empty or negative!")
        self.__qty=value

    #---Methods--- The python logic PLUS the cursor.execute() query
    def enough(self, demand:int)->bool:
        return self.qty>=demand

    def reduce_qty(self, value:int)->None:
        if value is None or value < 0:
            raise ValueError("The quantity must not be empty or negative!")
        self.qty-=value

    def increase_qty(self, value:int)->None:
        if value is None or value < 0:
            raise ValueError("The quantity must not be empty of negative!")
        self.qty+=value

    #Defining what print(aPs) does:
    def __str__(self):
        return f"ID: {self.__id} Species: {self.name} Type: {self.type} Price: {self.price} Qty: {self.qty}"

