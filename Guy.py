#CREATE table w/ columns and CONSTRAINTS
#Includes read/write commands limited to single row scope
#Incorporates validation, logic and conditionals into those read/write commands
#def __str__(self) for print(row)

class Guy:
    def __init__(self, id:int, name:str)->None:
        self.__id=id
        self.__name=name

    # ---getters---
    @property
    def id(self):
        return self.__id
    @property
    def name(self):
        return self.__name

    #---setters---
    @name.setter
    def name(self, name):
        self.__name=name

    def __str__(self):
        return(f"ID: {self.id} Name: {self.name}")

henry=Guy(99,"Henry")
print(henry)
