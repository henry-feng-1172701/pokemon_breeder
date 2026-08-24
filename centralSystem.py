from pokemon import Pokemon 
from reservation import Reservation 
from trainer import Trainer 

class CentralSystem: 
    def __init__(self): 
        self.__pokemons: dict[int, Pokemon] = {}
        self.__trainers: dict[int, Trainer] = {}
        self.__reservations: dict[int, Reservation] = {}

    def addPokemon (self, aPokemon: Pokemon):
        if aPokemon.id in self.__pokemons: 
            raise ValueError 
        self.__pokemons[aPokemon.id] = aPokemon

    def addTrainer (self, aTrainer: Trainer): 
        if aTrainer.id in self.__trainers:
            raise ValueError
        self.__trainers[aTrainer.id] = aTrainer

    def newReservation(self, aTrainer: Trainer, aPokemon: Pokemon, qty: int): 
        if aTrainer.id not in self.__trainers: 
            raise ValueError
        if aPokemon.id not in self.__pokemons: 
            raise ValueError
        if not aPokemon.isAvailable(qty): 
            raise ValueError
        new = Reservation(aTrainer, aPokemon, qty)
        if new: 
            aPokemon.reduceQty(qty)
            self.__reservations[new.id] = new
            return new 
        else: 
            raise ValueError 

    def collectedStatus(self, aReservation: Reservation):
        res = self.__reservations.get(aReservation.id)
        if not res: 
            raise ValueError
        res.status = "collected"

    def orderCancelled(self, aReservation: Reservation): 
        res = self.__reservations.get(aReservation.id)
        if not res: 
            raise ValueError
        res.status = "cancelled"
        pokemon = self.__pokemons.get(aReservation.pokemonId)
        pokemon.addQty(res.qty) 


pok1 = Pokemon("test", 5, "pikachu", 3.50)
trainer = Trainer("test2", "tro@test.com", "032339992")
sys = CentralSystem()
sys.addPokemon(pok1)
sys.addTrainer(trainer)
chur = sys.newReservation(trainer, pok1, 3)
print(chur)

        



    
        