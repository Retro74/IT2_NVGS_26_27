#Et objekt bruker, eller kjenner til et annet objekt

class Elev:
    def __init__(self, navn):
        self.navn = navn
        self.fag_karakter ={}

class Laerer:
    def __init__(self, navn, fag):
        self.navn = navn
        self.fag = fag
    def gi_karakter(self, elev, karakter):
        elev.fag_karakter[self.fag]=karakter

ole = Elev("Ole")
roger = Laerer("Roger", "IT-2")
marit = Laerer("Marit", "Norsk")

marit.gi_karakter(ole, 3)
roger.gi_karakter(ole, 5)

print(ole.fag_karakter)