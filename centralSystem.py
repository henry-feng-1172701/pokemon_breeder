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
        if not res or res.status != Reservation.CHANGE_RESERVATION_STATUS:
            raise ValueError
        res.status = Reservation.RESERVATION_COLLECTED

    def orderCancelled(self, aReservation: Reservation):
        res = self.__reservations.get(aReservation.id) 
        if not res or res.status != Reservation.CHANGE_RESERVATION_STATUS:
            raise ValueError
        res.status = Reservation.RESERVATION_CANCELLED
        pokemon = self.__pokemons.get(res.pokemonId)
        pokemon.addQty(res.qty)

    def searchPokemon (self, aPokemon: Pokemon): 
        pokemon = self.__pokemons.get(aPokemon.id)
        if not pokemon: 
            raise ValueError
        return pokemon

    def searchTrainer (self, aTrainer: Trainer): 
        trainer = self.__trainers.get(aTrainer.id)
        if not trainer: 
            raise ValueError
        return trainer 

    def searchReservation (self, aReseveration: Reservation): 
        res = self.__reservations.get(aReseveration.id)
        if not res: 
            raise ValueError
        return res 

    def searchPokemonDetail (self, detail: str | int): 
        pokemon = [dets for dets in self.__pokemons.values() if detail in (dets.id 
                   ,dets.name, dets.species)]
        if not pokemon: 
            raise ValueError
        return pokemon 

    def searchTrainerDetail (self, detail: str | int): 
        trainer = [trai for trai in self.__trainers.values() if detail in (trai.id, 
                   trai.name, trai.email, trai.phone)]
        if not trainer: 
            raise ValueError
        return trainer 

    def searchReservationDetail (self, detail: str | int): 
        res = [res for res in self.__reservations.values() if detail in (res.id, 
               res.pokemon.id, res.trainer.id, res.status)]
        if not res: 
            raise ValueError
        return res 

    def trainerReport (self): 
        report = [trainer for trainer in self.__trainers.values()]
        if not report: 
            raise ValueError
        return report 

    def pokemonReport(self): 
        report = [pokemon for pokemon in self.__pokemons.values()]
        if not report: 
            raise ValueError
        return report 

    def reservationReport(self): 
        report = [res for res in self.__reservations.values()]
        if not report: 
            raise ValueError
        return report 
            
        
        


pok1 = Pokemon("test", 5, "pikachu", 3.50)
trainer = Trainer("test two", "tro@test.com", "032339992")
sys = CentralSystem()
sys.addPokemon(pok1)
sys.addTrainer(trainer)
chur = sys.newReservation(trainer, pok1, 3)
print('1----------------------------')
print(chur)
sys.collectedStatus(chur)
print('2----------------------------')
print(chur)
print('3----------------------------')
print(sys.searchReservation(chur))
searchs = sys.searchPokemonDetail('pikachu')
print('4----------------------------')
for search in searchs: 
    print(search)
test = sys.reservationReport()
print('5----------------------------')
for te in test: 
    print(te) 
        



    
        