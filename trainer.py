import re 

class Trainer: 
    """ Represents an individual Trainer"""
    autoId = 5000 
    VALID_NULL = 'unknown'

    def __init__(self, name: str, email: str= None, phone: str=None): 
        """ Intialises a new Trainer 

            Args: 
                name (str): The name of the trainer 
                email (str): The email of the trainer 
                phone (str): The phone number of the trainer 
        """
        if not email and not phone: 
            raise ValueError("You must have either an email or phone number")
        self.__id = Trainer.autoId 
        Trainer.autoId += 1 
        self.name = name 
        self.__email = Trainer.VALID_NULL
        self.__phone = Trainer.VALID_NULL
        if email: 
            self.email = email
        if phone:  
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
            raise ValueError("You must have a name")
        if not re.match(r"^[a-zA-Z\s]+$", name):
            raise ValueError("You are only allowed letter and spaces in a name")
        name = re.sub(r"\s+", "-", name) 
        self.__name = name.strip().lower() 

    @email.setter
    def email (self, email:str) -> None:
        if not self.email and self.phone == Trainer.VALID_NULL:
            raise ValueError("You cannot remove an email if you don't have a phone number") 
        if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
            raise ValueError
        self.__email = email.strip().lower() 

    @phone.setter
    def phone(self, phone: str) -> None: 
        if not self.phone and self.email == Trainer.VALID_NULL:
            raise ValueError("You cannot remove your phone number unless you have an email")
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
                    

    