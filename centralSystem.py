from pokemon import Pokemon 
from reservation import Reservation 
from trainer import Trainer 

class CentralSystem: 
    def __init__(self): 
        self.__pokemons: dict[int, Pokemon] = {}
        self.__trainers: dict[int, Trainer] = {}
        self.__reservations: dict[int, Reservation] = {}

    def addPokemon (self, aPokemon: Pokemon) -> None:
        """ Adds a Pokemon object to the systems collection"""
        if aPokemon.id in self.__pokemons: 
            raise ValueError("This Pokemon is already in the system")
        self.__pokemons[aPokemon.id] = aPokemon

    def addTrainer (self, aTrainer: Trainer) -> None: 
        """ Adds a Trainer object to the systems collection"""
        if aTrainer.id in self.__trainers:
            raise ValueError("This Trainer is already in the system")
        self.__trainers[aTrainer.id] = aTrainer

    def newReservation(self, aTrainer: Trainer, aPokemon: Pokemon, qty: int) -> Reservation: 
        """ Creates a new Reservation object and adds it to the systems collection.

            Args: 
                aTrainer (Trainer) : The Trainer making the reservation 
                aPokemon (Pokemon): The Pokemon being reserved 
                qty (int): The quanty of Pokemon being reserved 

            Returns: 
                The Reservation Object that was initiated
        """
        if aTrainer.id not in self.__trainers: 
            raise ValueError(f"{aTrainer.id}| {aTrainer.name} is not in the system")
        if aPokemon.id not in self.__pokemons: 
            raise ValueError(f"{aPokemon.id}| {aPokemon.name} is not in the system")
        if not aPokemon.isAvailable(qty): 
            raise ValueError(f"There are not enough {aPokemon.name}s for this reservation"
                            f"\nThere is only {aPokemon.qty} available" 
                             )
        new = Reservation(aTrainer, aPokemon, qty)
        if new: 
            aPokemon.reduceQty(qty)
            self.__reservations[new.id] = new
            return new 
        else: 
            raise ValueError("The Reservation was not added to the system. Please try again") 

    def collectedStatus(self, aReservation: Reservation) -> None:
        """ Changes the status of a Reservation to collected

            Args: 
                aReservation (Reservation): The reservation that status is to
                be changed to collected
        """
        res = self.__reservations.get(aReservation.id)
        if not res or res.status != Reservation.CHANGE_RESERVATION_STATUS:
            raise ValueError("You can only collect Reservations that are 'pending'")
        res.status = Reservation.RESERVATION_COLLECTED

    def cancelledStatus(self, aReservation: Reservation) -> None:
        """ Changes th status of a reservation to cancelled 

            Args: 
                aReservation (Reservation): The reservation that the status is to
                be changed to cancelled 
        """
        res = self.__reservations.get(aReservation.id) 
        if not res or res.status != Reservation.CHANGE_RESERVATION_STATUS:
            raise ValueError("You can only cancele Reservations that are 'pending'")
        res.status = Reservation.RESERVATION_CANCELLED
        pokemon = self.__pokemons.get(res.pokemonId)
        pokemon.addQty(res.qty)

    def searchPokemon (self, aPokemon: Pokemon) -> Pokemon:
        """ Search the system for a Pokemon. 

            Args: 
                aPokemon (Pokemon): The Pokemon you are searching the system 
                for
            
            Returns: 
                A Pokemon Object 
        """ 
        pokemon = self.__pokemons.get(aPokemon.id)
        if not pokemon: 
            raise ValueError(f"{aPokemon.name} is not in the system")
        return pokemon

    def searchTrainer (self, aTrainer: Trainer) -> Trainer: 
        """ Search the system for a Trainer. 

            Args: 
                aTrainer (Pokemon): The Trainer you are searching the system 
                for
            
            Returns: 
                A Trainer Object 
        """         
        trainer = self.__trainers.get(aTrainer.id)
        if not trainer: 
            raise ValueError(f"{aTrainer.name} is not in the system")
        return trainer 

    def searchReservation (self, aReseveration: Reservation) -> Reservation:
        """ Search the system for a Reservation. 

            Args: 
                aReservation (Reservation): The Reservation you are searching the system 
                for
            
            Returns: 
                A Reservation Object 
        """  
        res = self.__reservations.get(aReseveration.id)
        if not res: 
            raise ValueError(f"{aReseveration.id} is not in the system")
        return res 

    def searchPokemonDetail (self, detail: str | int) -> list:
        """ Search the system to find Pokemon by details.

            Args: 
                detail (str or int): A pokemon's name, species, id 

            Returns: 
                A list of Pokemon found based off details provided  
        """
        # list comprehension with a filter at the end. Simplified For ... in... 
        # .append(...) 
        detail = str(detail) 
        pokemon = [dets for dets in self.__pokemons.values() if detail in (str(dets.id), 
                   str(dets.name), str(dets.species))]
        return pokemon 

    def searchTrainerDetail (self, detail: str | int) -> list:
        """ Search the system to find a Trainer by details.
        
            Args: 
                detail (str or int): A trainer's name, id, email, phone 
        
            Returns: 
                 A list of Trainers found based off details provided  
        """  
        detail = str(detail) 
        trainer = [trai for trai in self.__trainers.values() if detail in (str(trai.id), 
                   str(trai.name), str(trai.email), str(trai.phone))]
        return trainer 

    def searchReservationDetail (self, detail: str | int) -> list:
        """ Search the system to find a Reservation by details.

            Args: 
                detail (str or int): A reservation's id, trianer id, pokemon id, or 
                status  

            Returns: 
                A list of Reservations found based off details provided  
        """ 
        detail = str(detail) 
        res = [res for res in self.__reservations.values() if detail in (str(res.id), 
               str(res.pokemonId), str(res.trainerId), str(res.status))]
        return res

    def findReservationByTrainer(self, aTrainer: Trainer) -> list: 
        if not aTrainer.id in self.__trainers:
            raise ValueError(f"{aTrainer.id}| {aTrainer.name} is not in the system")
        return self.searchReservationDetail(aTrainer.id)

    def findReservationByTrainerId(self, id: int) -> list: 
        if not id in self.__trainers:
            raise ValueError(f"{id} is not in the system")
        return [trainer for trainer in self.__reservations.values()
                if str(trainer.id) == str(id)]

    def trainerReport (self) -> list:
        """ Returns a list of all trainers in the system collection """ 
        report = [trainer for trainer in self.__trainers.values()]
        return report 

    def pokemonReport(self) -> list:
        """ Returns a list of all Pokemon in the system collection """  
        report = [pokemon for pokemon in self.__pokemons.values()]
        return report 

    def reservationReport(self) -> list:
        """ Returns a list of all Reservations in the system collection """  
        report = [res for res in self.__reservations.values()]
        return report 

    def pokemonAvailableInquiry(self, aPokemon: Pokemon, qty: int) -> bool: 
        """Check to see if there is enough of the Pokemon available
        
            Args:
                aPokemon (Pokemon): The Pokemon 
                qty (int): The quantity wanted

            Returns: 
                True or False 
        """
        if not aPokemon.id in self.__pokemons: 
            raise ValueError(f"{aPokemon.name} is not in the system")
        return aPokemon.isAvailable(qty)

    def countPokemonSystem (self): 
        return len(self.__pokemons)

    def countTrainerSytem(self): 
        return len(self.__trainers)

    def countResSystem(self): 
        return len(self.__reservations)
        



    
        