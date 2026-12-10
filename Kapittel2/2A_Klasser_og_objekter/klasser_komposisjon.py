#Rom er en del av et Hus og kan ikke eksistere utenfor
class Rom:
    def __init__(self, navn, areal, hus):
        #Rommet vil ikke la seg opprette om det ikke er en dle av et hus
        if not isinstance(hus, Hus):
            raise ValueError

        self.navn = navn
        self.areal = areal

class Hus:
    def __init__(self, adresse):
        self.adresse = adresse
        self.rom = {}
    def legg_til_rom(self, romnavn, areal):
        self.rom[romnavn]=Rom(romnavn, areal, self)    
    def fjern_rom(self, romnavn):
        del self.rom[romnavn]
    @property
    def husareal(self):
        return sum(rom.areal for rom in self.rom.values())


oksvalveien = Hus("Oksvalveien") 
olavsvei = Hus("Olavsvei")
olavsvei.legg_til_rom("Stue", 22)
oksvalveien.legg_til_rom("Stue",45)
oksvalveien.legg_til_rom("Kjøkken",20)
oksvalveien.legg_til_rom("Bad",14)
oksvalveien.legg_til_rom("Sov 1",12)
oksvalveien.legg_til_rom("Sov 2",20)

print(oksvalveien.husareal)
oksvalveien.fjern_rom("Stue")
print(oksvalveien.husareal)
