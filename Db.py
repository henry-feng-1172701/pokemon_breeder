# CREATE SCHEMA -> individual tables as Empty dicts
# SELECT functions (WHERE)
# make rows w/ id INT AUTOINCREMENT
# add rows to table w/ dict[id]=row object
# remove rows  from table w/dict.pop(id)
import Guy, Girl_build
from Preference import Pref

class Db:

    NEXT_ID=1

    def __init__(self):
        self.__guys={}
        self.__girl_builds={}
        self.__prefs={}

    @property
    def guys(self):
        return self.__guys
    @property
    def girl_builds(self):
        return self.__girl_builds
    @property    
    def prefs(self):
        return self.__prefs

# ---Add/Remove rows---
    def add_aGuy(self, aGuy):
        self.guys[aGuy.id]=aGuy
    def add_aGirl_build(self, aGirl_build):
        self.girl_builds[aGirl_build.id]=aGirl_build
    def add_pref(self, aPref):
        self.prefs[self.NEXT_ID]=aPref
        self.NEXT_ID+=1
    def remove_aGuy(self, aGuy):
        self.guys.pop(aGuy.id)
        print(f"'{aGuy.name}' removed from the system")
    def remove_aGirl_build(self, aGirl_build):
        self.girl_builds.pop(aGirl_build.id)
        print(f"'{aGirl_build}' removed from the system")
    def remove_aPref(self, aPref):
        self.prefs.pop(aPref.id)    
        print(f"'{aPref}' removed from the system")

# ---SELECT functions---
    def get_guy_by_name(self, name):
        matches=[]
        for id, aGuy in self.guys.items():
            if aGuy.name==name:
                matches.append(aGuy)
        if matches and len(matches)>1:
            print(f"{len(matches)} guys have that name {name}, returning a list.")
            return matches
        elif len(matches)==1:
            return matches[0]
        else:
            raise ValueError(f"{name} does not exist in the system.")

    def get_pref_by_name(self, name):
        matches=[]
        for id, aPref in self.prefs.items():
            if aPref.aGuy.name==name:
                matches.append(aPref)
        if matches and len(matches)>1:
            print(f"{len(matches)} matches found. Returning a list.")
        elif len(matches)==1:
            return matches[0]
        else:
            raise ValueError(f"No matches with that name {name} exist.")
