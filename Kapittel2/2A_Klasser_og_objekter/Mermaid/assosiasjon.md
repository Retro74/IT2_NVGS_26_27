```mermaid
classDiagram
    class Elev{
        + string : navn
        + dict : fag_karakter 
    }

    class Lærer{
        + string : navn
        + string : fag
        + gi_karakter(Elev, karakter)
    }

Lærer --> Elev
```