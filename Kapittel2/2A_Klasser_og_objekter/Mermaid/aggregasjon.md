```mermaid
classDiagram
    class Spiller {
        + str navn
        + Lag lag
    }

    class Lag {
        + str lagnavn
        - list[Spiller] spillere
        + leggTilSpiller(Spiller)

    }
    Lag o--o Spiller