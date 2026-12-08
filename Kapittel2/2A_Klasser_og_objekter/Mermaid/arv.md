```mermaid

classDiagram
    class Person{
        + string navn
        - int alder
        # int personnummer
        + visInfo()
        - alder_om_aar(ant_aar)
        + hentpersonnummer()
    }

    class Elev{
        + string klasse
    }
    class Ansatt {
        + int ansattnr   
    }
    Person <|-- Elev
    Ansatt --|> Person
```