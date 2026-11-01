import sqlite3   # biblioteket for å snakke med en SQLite-database


# Denne funksjonen lager selve databasen og tabellen
def opprett_database():
    conn = sqlite3.connect("kokebok.db")   # kobler til (og lager) databasefila
    cur = conn.cursor()                    # "markøren" vi sender SQL-kommandoer gjennom

    # CREATE TABLE lager en tabell. IF NOT EXISTS = ikke lag på nytt hvis den finnes
    cur.execute("""
        CREATE TABLE IF NOT EXISTS oppskrifter (
            id INTEGER PRIMARY KEY,     -- unikt nummer per rad, teller automatisk
            tittel TEXT NOT NULL,       -- tekst, MÅ fylles ut (NOT NULL)
            beskrivelse TEXT,           -- tekst, kan være tom
            ingredienser TEXT,          -- alle ingrediensene som én tekst
            fremgangsmate TEXT          -- fremgangsmåten som tekst
        )
    """)

    conn.commit()   # lagrer endringene i fila (uten denne skjer ingenting permanent)
    conn.close()    # lukker forbindelsen
    print("Database opprettet!")

opprett_database()   # kaller funksjonen så den faktisk kjører


# Denne funksjonen fyller tabellen med oppskrifter
def fyll_database():
    conn = sqlite3.connect("kokebok.db")
    cur = conn.cursor()

    # Hver oppskrift er en "tuple" (verdier i parentes), i samme rekkefølge som kolonnene:
    # tittel, beskrivelse, ingredienser, fremgangsmåte
    oppskrifter = [
        ("Pannekaker", "Enkle, tynne pannekaker.", "3 dl mel\n5 dl melk\n3 egg\n1 klype salt", "Visp alt sammen. Stek i panne. Server med syltetøy."),
        ("Vafler", "Sprø vafler til helgen.", "3 dl mel\n3 dl melk\n2 egg\n100 g smør", "Rør sammen. Stek i vaffeljern."),
        ("Tomatsuppe", "Rask hverdagssuppe.", "1 boks tomater\n5 dl buljong\n1 løk\n1 ss olje", "Fres løk. Ha i tomater og buljong. La koke 15 min.")
    ]

    # executemany kjører samme INSERT for hver oppskrift i lista.
    # De fire ?-ene er plassholdere — SQLite fyller inn verdiene trygt (vern mot SQL-injection)
    cur.executemany(
        "INSERT INTO oppskrifter (tittel, beskrivelse, ingredienser, fremgangsmate) VALUES (?, ?, ?, ?)",
        oppskrifter
    )

    conn.commit()
    conn.close()
    print("Oppskrifter lagt til!")

fyll_database()   # kaller funksjonen så oppskriftene faktisk legges inn