import re 

class Trainer: 

    autoId = 5000 

    def __init__(self, name: str, email: str, phone: str): 

        self.__id = Trainer.autoId 
        Trainer.autoId += 1 
        self.name = name 
        self.__email = "Unknown"
        self.__phone = "Unknown"
        if email or phone: 
            self.email = email 
            self.phone = phone 

    @property 
    def name (self) -> str: 
        return self.__name 

    @property
    def email(self) -> str: 
        return self.__email 

    @property 
    def phone (self) -> str: 
        return self.__phone 

    @property 
    def id(self) ->int: 
        return self.__id 


    @name.setter
    def name (self, name: str) -> None: 
        if not name: 
            raise ValueError
        if not re.match(r"^[a-zA-Z\s]+$", name):
            raise ValueError
        name = re.sub(r"\s+", "-", name) 
        self.__name = name.strip().lower() 

    @email.setter
    def email (self, email:str) -> None:
        if not self.email and not self.phone:
            raise ValueError 
        if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
            raise ValueError
        self.__email = email.strip().lower() 

    @phone.setter
    def phone(self, phone: str) -> None: 
        if not self.phone and not self.email:
            raise ValueError
        if not phone.isdigit(): 
            raise ValueError
        self.__phone = phone.strip()  

    def __str__(self): 
        return(
            f"\nTrainer ID: {self.id}"
            f"\nName: {self.name}"
            f"\nEmail: {self.email}"
            f"\nPhone: {self.phone}"
        )
                    

    