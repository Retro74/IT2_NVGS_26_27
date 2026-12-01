class Planet:
    def __init__(self, navn:str, solavstand:float, radius:float, antallRinger:int = 0, antallMaaner:int = 0 ):
        """Klasse for planet

        Args:
            navn (string): Navn på planeten
            solavstand (float): Avstand fra solen til planet i km
            radius (float): Planetens raius i km
            antallRinger (int, optional): Antall ringer rundt planeten. Defaults to 0.
            antallMaaner (int, optional): Antall måneder rundt planeten. Defaults to 0.
        """
        self.navn = navn
        self.solavstand = solavstand
        if radius < 0:
            raise ValueError("Radius kan ikke være negativ")
        else:
            self.radius = radius
        self.antallRinger = antallRinger
        self.antallMaaner= antallMaaner
        self. __hav = "Ja"

    def planetdiameter(self) -> float:
        return 2* self.radius
    def planetInfo(self) -> str:
        return f"{self.navn} er {self.solavstand} km fra sola, den har {self.antallMaaner} antall måner.{self.navn} har en diameter på {self.planetdiameter()}"

    def __str__(self):
        returnstr = ""
        for attr, value in vars(self).items():
            returnstr += f"{attr}:  {value} \n" 
        return returnstr


mars = Planet("Mars", 227.9, 3389.5)
jupiter = Planet("Jupiter", 778.5, 69911, antallRinger=4, antallMaaner=115)
jorda = Planet("Jorda", 149, 116000, antallMaaner=1)
jorda.hav = "Ja"

print(str(jorda))

#print(mars.navn)
#print(mars.solavstand)
#print(jupiter.antallRinger)
#print(jorda.antallRinger)
#print(jorda.antallMaaner)
#print(jorda.planetInfo())

#mars.solavstand=2229
#print(mars.solavstand)



        