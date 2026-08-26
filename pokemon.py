import re 

class Pokemon:
    """ Repersents an individual Pokemon for reservation at the centre""" 

    autoId = 1000

    def __init__(self, name: str, qty: int, species: str, price: float ):
        """ Initialises a new Pokemon. 

            Args: 
                name (str): The name of the pokemon 
                qty (int): The quantity of the pokemon 
                species (str): The species of pokemon 
                prince (float): The price of the pokemon 
        """ 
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
        if not self.belowZero(value):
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
        """Check to see if the value is below zero

            Args: 
                value (int or float): The amount being checked 
        """ 
        if not value:
            return False
        if value < 0:
            return False 
        return True 

    def isAvailable(self, qty) -> bool:
        """Checks to see if the quantity of Pokemon wanted is available.

            Args: 
                qty (int): The amount of pokemon wanted 

            Returns 
                True or False depending if there are available pokemon 
        """ 
        return self.__qty >= qty 

    def reduceQty(self, qty) -> None:
        """ Reduces the quantity of a Pokoemon 

            Args: 
                qty (int): The amount that the Pokemon are being reduced by
        """ 
        self.qty -= qty 

    def addQty(self, qty) -> None:
        """ Adds to the quantity of a Pokemon 

            Args: 
                qty (int): The qunatity of Pokemon your are adding 
        """ 
        self.qty += qty 

    def __str__(self) -> str: 
        return(
            f"\nPokemon ID: {self.id}"
            f"\nName: {self.name}"
            f"\nSpecies: {self.species}"
            f"\nQuantity: {self.qty}"
            f"\nPrice: ${self.price}"
        )

    