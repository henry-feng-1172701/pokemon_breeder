#CREATE table w/ columns and CONSTRAINTS
#Includes read/write commands limited to single row scope
#Incorporates validation, logic and conditionals into those read/write commands
#def __str__(self) for print(row)

from datetime import datetime
from Trainer import Trainer 
from Ps import Ps

#CREATE TABLE reservations(id INT NOT NULL, trainer_id INT...)
class Res:
    RES_STATUSES=["pending", "collected", "cancelled"]
    RES_DISCOUNT=0.1

    def __init__(self, id:int, aTrainer:Trainer, aPs:Ps, demand:int, date:str, status:str="pending")->None:
        if not demand or demand <=0:
            raise ValueError("The demand quantity must be greater than 0!")

        self.__id=id
        self.trainer=aTrainer
        self.species=aPs
        self.demand=demand
        self.date=date
        self.__reserve()

    # ---getters--- 
    # SELECT %s FROM column 
    @property
    def id(self)->int:
        return self.__id
    @property
    def trainer(self)->Trainer:
        return self.__trainer
    @property
    def species(self)->Ps:
        return self.__species
    @property
    def demand(self)->int:
        return self.__demand
    @property
    def date(self)->str:
        return self.__date
    @property
    def tcost(self)->float:
        return self.__tcost
    @property
    def status(self)->str:
        return self.__status

    #---setters---UPDATE reservations SET col1=value1, col2=value2, etc...
    @trainer.setter
    def trainer(self, value:Trainer)->None:
        #NOT NULL CONSTRAINT
        if not value:
            raise ValueError("Must provide a trainer!")
        self.__trainer=value
    @species.setter
    def species(self, value:Ps)->None:
        #NOT NULL CONSTRAINT
        if not value:
            raise ValueError("Must provide a species!")
        self.__species=value
    @demand.setter
    def demand(self, value:int)->None:
        #NOT NULL CONSTRAINT
        if not value or value<=0:
            raise ValueError("Must provide a valid demand quantity!")
        self.__demand=value
    @date.setter
    def date(self, value:str)->None:
        #NOT NULL CONSTRAINT
        if not value:
            raise ValueError("You didnt enter anything for the date!")
        try:
            datetime.strptime(value, "%d-%m-%Y")
        except ValueError:
            raise ValueError("Please enter date in  DD-MM-YYYY format")
        self.__date=value
    @tcost.setter
    def tcost(self, value:float)->None:
        #NOT NULL CONSTRAINT
        if value is None:
            raise ValueError("You didnt enter anything for the total cost!")
        elif value <0:
            raise ValueError("Total cost cannot be negative!")
        self.__tcost=value
    @status.setter
    def status(self, value:str)->None:
        #NOT NULL CONSTRAINT
        if not value:
            raise ValueError("You didnt enter anything for the status!")
        elif value not in self.RES_STATUSES:
            raise ValueError(f"Please enter a valid status! Select from {self.RES_STATUSES}.")
        self.__status=value


    #---Methods--- The python logic PLUS the cursor.execute() query    

    def __reserve(self)->None:
        
        if self.species.enough(self.demand):
            self.species.reduce_qty(self.demand)
            raw_cost=self.species.price*self.demand
            #Discount logic
            if self.demand>=10:
                self.tcost=raw_cost*(1-self.RES_DISCOUNT)
            else:
                self.tcost=raw_cost
            self.status="pending"
        else:
            raise ValueError("There isn't enough in inventory to meet demand!")

    def resolve(self, status:str)->None:
        if status not in self.RES_STATUSES or self.status==status:
            raise ValueError("You must provide a new status.")
        if self.status=="pending" and status=="cancelled":
            if self.status!="collected":
                self.species.increase_qty(self.demand)
            self.status=status
            print("The reservation has now been cancelled.")
        elif self.status=="cancelled" and status=="pending":
            self.__reserve()
            print("The reservation has been put back to pending")
        elif self.status=="collected" and status=="cancelled":
            raise ValueError("This has already been collected, and therefore cannot be cancelled")
        else:
            self.status=status
            print(f"The reservation status has been updated to '{status}'.")

    def __str__(self) -> str:
        return (f"Res[{self.id}] {self.trainer.name} reserved {self.demand} x "
                f"{self.species.name} on {self.date} - ${self.tcost:.2f} ({self.status})")










        



























