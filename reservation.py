from datetime import datetime 
from pokemon import Pokemon  
from trainer import Trainer 

class Reservation: 
    autoId = 10000
    CHANGE_RESERVATION_STATUS = "pending"
    INTIAL_RESERVATION_STATUS = "pending" 
    RESERVATION_CANCELLED = 'cancelled'
    RESERVATION_COLLECTED = "collected"

    def __init__(self, trainer: Trainer, pokemon: Pokemon, qty): 
        self.__id = Reservation.autoId
        Reservation.autoId += 1 
        self.__status = Reservation.INTIAL_RESERVATION_STATUS
        self.__date = datetime.now().strftime("%d-%m-%Y")
        self.__trainer = trainer 
        self.__pokemon = pokemon 
        self.qty = qty 
        self.__totalCost: float = self.discountPrice(qty)

    @property
    def id (self) -> int: 
        return self.__id 

    @property
    def trainerId(self) -> int:
        return self.__trainer.id 

    @property 
    def pokemonId (self) -> int: 
        return self.__pokemon.id

    @property
    def qty(self) -> int: 
        return self.__qty

    @property 
    def date(self) -> str: 
        return self.__date  

    @property
    def totalCost(self) -> float: 
        return self.__totalCost

    @property
    def status(self) -> str: 
        return self.__status 

    @status.setter
    def status(self, status: str) -> None: 
        self.__status = status 

    @qty.setter
    def qty(self, value: int) -> None: 
        if not value: 
            raise ValueError
        if value <=0: 
            raise ValueError
        self.__qty = value


    def discountPrice(self, qty: int) -> float: 
        price = self.__pokemon.price * qty 
        return round(price * .90, 2) if qty > 10 else price  

    def __str__(self): 
        return(
            f"\nReservation Id: {self.id}"
            f"\nReservation Date: {self.date}"
            f"\nStatus: {self.status}"
            f"\nPokemon Id: {self.pokemonId}"
            f"\nTrainer Id: {self.trainerId}"
            f"\nQuanty: {self.qty}"
            f"\nTotal Price: ${self.totalCost}"
        )



