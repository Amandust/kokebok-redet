-- Tegningen av databasen: hvilke tabeller som finnes, og hva de inneholder.
-- Engelske ord med STORE bokstaver er SQL. Norske ord er navn vi har valgt selv.

-- DROP = fjern den gamle tabellen, så vi alltid starter med tomme hyller.
-- Tabeller som peker på andre må fjernes før dem de peker på.
DROP TABLE IF EXISTS oppskrift_kategorier;
DROP TABLE IF EXISTS kommentarer;
DROP TABLE IF EXISTS kategorier;
DROP TABLE IF EXISTS oppskrifter;
DROP TABLE IF EXISTS brukere;

CREATE TABLE brukere (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    brukernavn TEXT NOT NULL UNIQUE,
    -- Aldri selve passordet, bare en hash (en kode som ikke kan gjøres om til passordet)
    passord_hash TEXT NOT NULL,
    opprettet TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE oppskrifter (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tittel TEXT NOT NULL,
    beskrivelse TEXT,
    -- Én ingrediens per linje i ett tekstfelt
    ingredienser TEXT NOT NULL,
    fremgangsmate TEXT NOT NULL,
    -- Tom når du skriver inn selv, fylles ut ved URL-import
    kilde_url TEXT,
    -- Databasen setter tidspunktet selv. Trengs for "nyeste først".
    opprettet TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Fremmednøkkel: en lapp som peker på hvem som eier oppskriften
    bruker_id INTEGER NOT NULL,
    FOREIGN KEY (bruker_id) REFERENCES brukere (id)
);

CREATE TABLE kommentarer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    oppskrift_id INTEGER NOT NULL,
    bruker_id INTEGER NOT NULL,
    tittel TEXT NOT NULL,
    tekst TEXT NOT NULL,
    opprettet TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- CASCADE: slettes oppskriften, slettes kommentarene også
    FOREIGN KEY (oppskrift_id) REFERENCES oppskrifter (id) ON DELETE CASCADE,
    FOREIGN KEY (bruker_id) REFERENCES brukere (id)
);

CREATE TABLE kategorier (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    navn TEXT NOT NULL UNIQUE
);

-- Koblingstabell: én rad betyr "denne oppskriften har denne kategorien"
CREATE TABLE oppskrift_kategorier (
    oppskrift_id INTEGER NOT NULL,
    kategori_id INTEGER NOT NULL,
    PRIMARY KEY (oppskrift_id, kategori_id),
    FOREIGN KEY (oppskrift_id) REFERENCES oppskrifter (id) ON DELETE CASCADE,
    FOREIGN KEY (kategori_id) REFERENCES kategorier (id) ON DELETE CASCADE
);
