#Spiller en del av et lag og esksisterer i laget, men kan også eksistere utenfor
class Spiller:
    def __init__(self, navn):
        self.navn = navn
        self.lag = None

class Lag:
    def __init__(self, lagnavn):
        self.lagnavn = lagnavn
        self._spillere = []

    def leggTilSpiller(self, spiller):
        if spiller.navn not in [spiller.navn for spiller in self._spillere]:
            spiller.lag = self
            self._spillere.append(spiller)
    @property
    def spillerliste(self):
        return [spiller.navn for spiller in self._spillere]
    def spillerdata(self, fornavn):
        for spiller in self._spillere:
            if spiller.navn == fornavn:
                return f"{spiller.navn} spiller for {spiller.lag.lagnavn}"
        

ole = Spiller("Ole")
ola = Spiller("Ola")

nif = Lag("NIF")
nif.leggTilSpiller(ole)
nif.leggTilSpiller(ola)

#print(nif.spillerliste)        

print(nif.spillerdata("Ola"))       