#CREATE table w/ columns and CONSTRAINTS
#Includes read/write commands limited to single row scope
#Incorporates validation, logic and conditionals into those read/write commands
#def __str__(self) for print(row)
import Guy
import Girl_build

class Pref:
    def __init__(self, aGuy:Guy, aGirl_build:Girl_build)->None:
        self.__aGuy=aGuy
        self.__aGirl_build=aGirl_build

    # ---getters---
    @property
    def aGuy(self):
        return self.__aGuy
    @property
    def aGirl_build(self):
        return self.__aGirl_build

    # ---setters---
    @aGuy.setter
    def aGuy(self, aGuy:Guy.Guy)->None:
        if not isinstance(aGuy, Guy.Guy):
            raise TypeError("You must enter a Guy!")
        self.__aGuy=aGuy
    @aGirl_build.setter
    def aGirl_build(self, aGirl_build:Girl_build.Girl_build)->None:
        if not isinstance(aGirl_build, Girl_build.Girl_build):
            raise TypeError("You must enter a Girl Build!")
        self.__aGirl_build=aGirl_build

    def __str__(self):
        return f"{self.aGuy.name} prefers {self.aGirl_build}"

a_pref=Pref(Guy.henry,Girl_build.sarah)
print(a_pref) 
a_pref.aGirl_build=Girl_build.violet
print(a_pref)
