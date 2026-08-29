#CREATE table w/ columns and CONSTRAINTS
#Includes read/write commands limited to single row scope
#Incorporates validation, logic and conditionals into those read/write commands
#def __str__(self) for print(row)

'''13 points. Allocatable across 4 stats (scored n out of 5):face, ass, boobs, personality'''
class Girl_build:
    POINT_ALLOWANCE=13

    # @staticmethod
    def _validate_stats(self, stats):
        for stat in stats:
            if type(stat)!=int:
                raise TypeError("You must enter whole numbers!")
            if stat<0 or stat>5:
                raise ValueError("Each stat must be between 0 and 5")
        if sum(stats)>Girl_build.POINT_ALLOWANCE:
            raise ValueError(f"You've exceeded the Max point allowance of {Girl_build.POINT_ALLOWANCE}")
        elif sum(stats)!=Girl_build.POINT_ALLOWANCE:
            raise ValueError(f"You must allocate all {Girl_build.POINT_ALLOWANCE} points across the stats!")

    def __init__(self, id:int, face:int, ass:int, boobs:int, personality:int)->None:
        self.__id=id
        stats=[face,ass,boobs,personality]
        self._validate_stats(stats)
        self.__face=face
        self.__ass=ass
        self.__boobs=boobs
        self.__personality=personality

    # ---getters---
    @property
    def id(self):
        return self.__id
    @property
    def face(self):
        return self.__face
    @property
    def ass(self):
        return self.__ass
    @property
    def boobs(self):
        return self.__boobs
    @property
    def personality(self):
        return self.__personality

    # ---setters---
    @face.setter
    def face(self, face:int):
        stats=[face,self.__ass,self.__boobs,self.__personality]
        self._validate_stats(stats)
        self.__face=face

    @ass.setter
    def ass(self, ass:int):
        stats=[self.__face,ass,self.__boobs,self.__personality]
        self._validate_stats(stats)
        self.__ass=ass

    @boobs.setter
    def boobs(self, boobs:int):
        stats=[self.__face,self.__ass,boobs,self.__personality]
        self._validate_stats(stats)
        self.__boobs=boobs

    @personality.setter
    def personality(self, personality:int):
        stats=[self.__face,self.__ass,self.__boobs,personality]
        self._validate_stats(stats)
        self.__personality=personality

    def __str__(self):
        return f"Girl No.{self.id} face:{self.face} ass:{self.ass} boobs:{self.boobs} personality:{self.personality}"

    def adjust_stats(self, face, ass, boobs, personality):
        stats=[face,ass,boobs,personality]
        self._validate_stats(stats)
        self.__face=face
        self.__ass=ass
        self.__boobs=boobs
        self.__personality=personality
        print(f"Stats updated to:{self}")


aGirl=Girl_build(1,4,4,4,1)
print(aGirl)
# aGirl.face=5
print(aGirl)
# bGirl=Girl_build(1,5,4,1,4)
# print(bGirl)
sarah=Girl_build(2,4,4,2,3)
violet=Girl_build(3,3,3,3,4)