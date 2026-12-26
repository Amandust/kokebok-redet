# Nullstiller databasen og legger inn eksempeldata.
# OBS: alt som lå der fra før, blir borte.
import db

# Hver oppskrift: tittel, beskrivelse, ingredienser, fremgangsmåte.
# \n betyr linjeskift, så hver ingrediens får sin egen linje.
OPPSKRIFTER = [
    ("Pannekaker", "Enkle, tynne pannekaker.",
     "3 dl mel\n5 dl melk\n3 egg\n1 klype salt",
     "Visp alt sammen. Stek i panne. Server med syltetøy."),
    ("Vafler", "Sprø vafler til helgen.",
     "3 dl mel\n3 dl melk\n2 egg\n100 g smør",
     "Rør sammen. Stek i vaffeljern."),
    ("Tomatsuppe", "Rask hverdagssuppe.",
     "1 boks tomater\n5 dl buljong\n1 løk\n1 ss olje",
     "Fres løk. Ha i tomater og buljong. La koke 15 min."),
]

db.lag_tabeller()
kobling = db.koble_til()

# Brukeren må inn først, fordi oppskriftene peker på en bruker.
# "ingen" er ikke en ekte hash, så ingen kan logge inn med denne.
ny_bruker = kobling.execute(
    "INSERT INTO brukere (brukernavn, passord_hash) VALUES (?, ?)",
    ("amanda", "ingen"),
)
bruker_id = ny_bruker.lastrowid  # id-en databasen ga den nye brukeren

for tittel, beskrivelse, ingredienser, fremgangsmate in OPPSKRIFTER:
    # ? er tomme plasser. SQLite fyller dem med verdiene og behandler
    # dem som ren tekst, aldri som SQL. Det stopper SQL-injection.
    kobling.execute(
        "INSERT INTO oppskrifter (tittel, beskrivelse, ingredienser, fremgangsmate, bruker_id) "
        "VALUES (?, ?, ?, ?, ?)",
        (tittel, beskrivelse, ingredienser, fremgangsmate, bruker_id),
    )

kobling.commit()  # uten denne blir ingenting lagret i fila
kobling.close()
print("Ferdig! La inn", len(OPPSKRIFTER), "oppskrifter.")
