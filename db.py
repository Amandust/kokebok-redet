import sqlite3

DATABASEFIL = "kokebok.db"


# Åpner døra til databasen. Alt som trenger databasen, går gjennom denne.
def koble_til():
    kobling = sqlite3.connect(DATABASEFIL)
    # Gjør at vi kan skrive oppskrift["tittel"] i stedet for oppskrift[1]
    kobling.row_factory = sqlite3.Row
    # SQLite sjekker ikke fremmednøkler før vi slår det på.
    # Må gjøres hver gang vi kobler til.
    kobling.execute("PRAGMA foreign_keys = ON")
    return kobling


# Leser tegningen i schema.sql og bygger tomme tabeller
def lag_tabeller():
    kobling = koble_til()
    with open("schema.sql", encoding="utf-8") as fil:
        kobling.executescript(fil.read())
    kobling.close()
