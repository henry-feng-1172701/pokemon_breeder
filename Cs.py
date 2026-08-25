# CREATE SCHEMA -> individual tables as Empty dicts
# SELECT functions (WHERE)
# make rows w/ id INT AUTOINCREMENT
# add rows to table w/ dict[id]=row object
# remove rows  from table w/dict.pop(id)

'''This module is basically the schema, db engine, and db helper functions.
def *functions for SELECT * FROM table WHERE
def *functions for populate.sql (driver.py) -> adding rows, removing rows
Has **MULTI-ROW** view. The others have single row view only.'''  

from datetime import datetime
from Trainer import Trainer
from Ps import Ps
from Res import Res

#CREATE SCHEMA Cs;
#CREATE TABLE pokemon_species ps (id INT PRIMARY KEY, name VARCHAR(20), etc..)
#CREATE TABLE trainers(id INT PRIMARY KEY, name VARCHAR(20)...)
#CREATE TABLE reservations(id INT NOT NULL, trainer_id INT...)

class Cs:

    def __init__(self):
        self.__ps={} #pokemon species dict
        self.__trainers={}
        self.__res={}
        self.__res_next_id=1

    #---getters--- 
    @property
    def ps(self)->dict:
        return self.__ps
    @property
    def trainers(self)->dict:
        return self.__trainers
    @property
    def res(self)->dict:
        return self.__res
    @property
    def res_next_id(self)->dict:
        return self.__res_next_id

    #---SELECT commands with optional WHERE filtering---
    def SELECT_FROM_res(self, aTrainer:Trainer=None):
        selection={}
        if not aTrainer:
            return self.res
        else:
            for key, value in self.res.items():
                if value.trainer.id==aTrainer.id:
                    selection[key]=value
            return selection 

    def SELECT_FROM_ps(self, type:str):
        selection={}
        if not type:
            return self.ps
        else:
            for k,v in self.ps.items():
                if v.type==type:
                    selection[k]=v
            return selection

    def SELECT_FROM_trainers(self):
        return self.trainers
        

    # ---Def functions for populate.sql--- 
    # INSERT INTO table_name (column1, column2, column3)
    # VALUES (value1, value2, value3);

    def add_aPs(self, aPs:Ps)->None:
        #add UNIQUE CONSTRAINT
        if aPs.id in self.ps:
            raise ValueError(f"An entry with the same id of {aPs.id} already exists in the system.")
        self.ps[aPs.id]= aPs
        print(f"New Pokemon Species '{aPs.name}' added to the system.")

    def add_aTrainer(self, aTrainer:Trainer)->None:
        # add UNIQUE CONSTRAINT
        if aTrainer.id in self.trainers:
            raise ValueError(f"An entry with the same id of {aTrainer.id} already exists in the system.")
        self.trainers[aTrainer.id]=aTrainer
        print(f"New Trainer '{aTrainer.name}' added to the system.")

    def add_aRes(self, aRes:Res)->None:
        # add UNIQUE CONSTRAINT
        if aRes.id in self.res:
            raise ValueError(f"An entry with the same id of {aRes.id} already exists in the system.")
        self.res[aRes.id]=aRes
        print(f"Reservation added to the system")
        
    def remove_aPs(self, aPs:Ps)->Ps:
        self.ps.pop(aPs.id)
        print(f"Pokemon Species '{aPs.name}' removed from the system")

    def remove_aTrainer(self, aTrainer:Trainer)->Trainer:
        self.trainers.pop(aTrainer.id)
        print(f"Trainer '{aTrainer.name}' removed from the system")
        
    def remove_aRes(self, aRes:Res):
        self.res.pop(aRes.id)
        print(f"Reservation removed from the system")

    def make_reservation(self, trainer_id: int, trainer_name: str, ps_name: str, demand: int, date: str) -> Res:
        if trainer_id not in self.trainers:
            raise ValueError(f"No trainer found with ID {trainer_id}.")
        aTrainer = self.trainers[trainer_id] #SELECT * FROM trainers WHERE id = "trainer_id" 
        if aTrainer.name != trainer_name:
            raise ValueError(
                f"Trainer ID {trainer_id} belongs to '{aTrainer.name}', not '{trainer_name}'. "
                f"Double check the ID."
            )

        #converting given ps_name into ps_id 
        ps_id = None
        for id, aPs in self.ps.items(): 
            if aPs.name == ps_name:
                ps_id = id
                break
        if ps_id is None:
            raise ValueError(f"No species named '{ps_name}' found.")

        aPs = self.ps[ps_id] #SELECT * FROM ps WHERE id = "ps_id"

        aRes = Res(self.__res_next_id, aTrainer, aPs, demand, date) #creates res row
        self.add_aRes(aRes) #INSERT res row into the table
        self.__res_next_id += 1  #res_id INT AUTO_INCREMENT PRIMARY KEY
        return aRes
        
