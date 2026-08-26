import re 

class Pokemon: 

    autoId = 1000

    def __init__(self, name: str, qty: int, species: str, price: float ): 
        self.__id = Pokemon.autoId 
        Pokemon.autoId += 1 
        self.name = name 
        self.qty = qty
        self.species = species
        self.price = price 


    @property 
    def name(self) -> str: 
        return self.__name

    @property
    def qty(self) -> int: 
        return self.__qty

    @property 
    def species(self) -> str: 
        return self.__species 

    @property
    def price(self) -> float: 
        return self.__price 

    @property
    def id (self) -> int: 
        return self.__id 

    @name.setter
    def name(self, name:str) -> None: 
        if not name: 
            raise ValueError
        if not re.match(r"^[a-zA-Z]+$", name):
            raise ValueError
        self.__name = name.strip().lower()  

    @qty.setter
    def qty(self, value: int) -> None:
        if not Pokemon.belowZero(value):
            raise ValueError  
        self.__qty = value 

    @price.setter
    def price (self, value: float) -> None: 
        if not self.belowZero:
            raise ValueError
        self.__price = round(value, 2)

    @species.setter
    def species(self, value: str) -> None: 
        if not value: 
            raise ValueError
        if not re.match(r"^[a-zA-Z\s]+$", value):
            raise ValueError
        value = re.sub(r"\s+", "-", value)
        self.__species = value.strip().lower() 


    def belowZero (value: int|float) -> bool: 
        if not value:
            return False
        if value < 0:
            return False 
        return True 

    def isAvailable(self, qty): 
        return self.__qty >= qty 

    def reduceQty(self, qty): 
        self.qty -= qty 

    def addQty(self, qty): 
        self.qty += qty 

    def __str__(self): 
        return(
            f"\nPokemon ID: {self.id}"
            f"\nName: {self.name}"
            f"\nSpecies: {self.species}"
            f"\nQuantity: {self.qty}"
            f"\nPrice: ${self.price}"
        )

    