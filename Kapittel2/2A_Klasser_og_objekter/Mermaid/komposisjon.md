```mermaid
classDiagram
    class Hus {
        + String adresse 
        + dict rom
        + legg_til_rom(romnavn, areal)
        + fjern_rom(romnavn)
        + husareal()
    }

    class Rom {
        + String romnavn
        + float areal
    }

Hus *-- Rom