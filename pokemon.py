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
        # if not self.isStr(name):
        #     raise ValueError
        self.__name = name  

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
        if not Pokemon.isStr(value):
            raise ValueError
        self.__species = value 

    def isStr (value: str) -> bool:
        if not value:
            return False
        if value == "":
            return False 
        return True 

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

    