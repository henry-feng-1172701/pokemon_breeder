from centralSystem import CentralSystem
from pokemon import Pokemon
from trainer import Trainer
from reservation import Reservation

sys = CentralSystem()
print("Centre Activated")
print()
print()
print("Pokemon being initialised.....")
pok1 = Pokemon("Squirtle", 20, "water", 5.50)
pok2 = Pokemon("Pikachu", 50, "electric", 10.40)
pok3 = Pokemon("Charmander", 34, "fire", 13.50)
print("Trainers being initialised.....")
trai1 = Trainer("Bob Jone", email="bob@bob.com")
trai2 = Trainer("Claude", email=None, phone="23222304")
trai3 = Trainer("Hone Heke", email="flagpole@waitangi.nz", phone="34574322")
print("-"*40)
print("Adding Pokemon to the system collection.....")
sys.addPokemon(pok1)
sys.addPokemon(pok2)
sys.addPokemon(pok3)
print(f"There are {sys.countPokemonSystem()} pokemons in the central system")
print("Adding Trainers to the system.....")
sys.addTrainer(trai1)
sys.addTrainer(trai2)
sys.addTrainer(trai3)
print(f"There are {sys.countTrainerSytem()} trainers in the system")
print("-"*40)
print("Edge Case No email or Phone")
try: 
    trai4 = Trainer("test", email=None, phone=None)
except ValueError as e: 
    print(e)
print("-"*40)
print("Placing a reservation.........")
res1 = sys.newReservation(trai3, pok2, 5)
print("Reservation Completed")
print(res1)
print()
print()
search = sys.searchReservationDetail(10000)
for se in search: 
    print(se)
    
