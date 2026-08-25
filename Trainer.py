#CREATE table w/ columns and CONSTRAINTS
#Includes read/write commands limited to single row scope
#Incorporates validation, logic and conditionals into those read/write commands
#def __str__(self) for print(row)

class Trainer:
    #CREATE TABLE trainers(id INT PRIMARY KEY, name VARCHAR(20)...)
    def __init__(self, id:int, name:str, email:str=None, phone:str=None) -> None:

        #NOT NULL constraint
        if not email and not phone:
            raise ValueError("You must provide at least a phone numer OR an enmail")

        self.__id=id
        self.name=name
        self.__email=email
        self.__phone=phone

    # ---getters--- 
    # SELECT %s FROM column  
    @property
    def id(self)->int:
        return self.__id
    @property
    def name(self)->str:
        return self.__name
    @property
    def email(self)->str:
        return self.__email
    @property
    def phone(self)->str:
        return self.__phone

    #---setters---
    #UPDATE trainers SET col1=value1, col2,value2, etc..
    #we skip id as a setter because it's usually a PK
    @name.setter 
    def name(self, value:str)->None:
        #NOT NULL constraint 
        if not value:
            raise ValueError("You must enter a name! It cannot be empty.")
        self.__name=value

    @email.setter
    def email(self, value:str)->None:
        #NOT NULL constraint
        if not value and not self.__phone:
            raise ValueError("You didnt enter a value.")
        self.__email=value

    @phone.setter
    def phone(self, value:str)->None:
        #NOT NULL constraint
        if not value and not self.__email:
            raise ValueError("You didnt enter a value.")
        self.__phone=value

    #Defining what print(aTrainer) does
    def __str__(self):
        return f"{self.id} {self.name} phone:{self.phone} email:{self.email}"

    

