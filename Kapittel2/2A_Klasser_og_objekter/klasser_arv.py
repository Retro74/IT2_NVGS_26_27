#Et objekt !er! et annet objekt (i tillegg til noe annet)
 
class Person:
    def __init__(self, navn:str, fodselsaar:int, personnummer:int ):
        self.navn = navn
        self._fodselsaar = fodselsaar
        self.__personnummer = personnummer
    def endrepersonnummer(self, nyttpersonnummer):
        self.__personnummer = nyttpersonnummer
    
    def __str__(self):
        returnstr = ""
        for attr, value in vars(self).items():
            returnstr += f"{attr}:  {value} \n" 
        return returnstr
    @property
    def fodselsaar(self):
        return self._fodselsaar
    @property
    def personnummer(self):
        return self.__personnummer

class Elev(Person):
    def __init__(self, navn, fodselsaar, personnummer, klasse):
        super().__init__(navn, fodselsaar, personnummer)
        self.klasse = klasse

class Ansatt(Person):
    def __init__(self, navn, fodselsaar, personnummer, ansattnr):
        super().__init__(navn, fodselsaar, personnummer)
        self.ansattnr = ansattnr

ole = Elev("ole", 2013, 123456, "9A")

print(ole.personnummer)
vidar= Ansatt("vidar", 1999, 1099909, 10101)
#print(ole.personnummer)
print(vidar)
