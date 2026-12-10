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
    
ole= Person("Ole", 2010, 1234556789)
#ole._fodselsaar = 1999             # Fy!
#ole._Person__personnummer = 56387  # Fy, fy!!
ole.endrepersonnummer(12344321)
print(ole.personnummer)       