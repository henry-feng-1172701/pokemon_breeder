# driver programme is essentially populate.sql
# demos the def functions from other modules by calling them with real values
# should import all modules
import Guy, Girl_build
from Preference import Pref
from Db import Db


def main():

    db=Db()
    Henry=Guy.Guy(1,"Henry")
    Troy=Guy.Guy(2,"Troy")
    Isaac=Guy.Guy(3,"Isaac")
    Richard=Guy.Guy(4, "Richard")
    John=Guy.Guy(5, "John")


    

    if __name__=="__main__":
        main()