import sqlite3
from gdp_to_db import make_gdp_db
from laureate_to_db import make_laureate_db
from countries_to_db import make_countries_db

#this code creates additional tables for the database
#the next step is populating the tables with elements from the main laureate table that we started with

db_name = 'nobel_prize_2nf.db'

# Recreates the table in first normal form to then translate

make_gdp_db('GDP.csv',db_name)
make_laureate_db(db_name)
make_countries_db(db_name)

with sqlite3.connect(db_name) as con:
    cur = con.cursor()
    
# We first create all the new tables into which we will dump the normalized data. Appropriate primary and foreign keys are declared
    
    cur.execute("""
        create table JoinCountries (
            nobel_country_code TEXT,
            gdp_country_name TEXT
        )
    """)

    cur.execute("""
        create table GDPFull(
            country TEXT,
            year INTEGER,
            gdp FLOAT,
            foreign key (country) references JoinCountries (gdp_country_name)
        )
    """)

    cur.execute("""
        create table Affiliation (
            affiliation_id INTEGER PRIMARY KEY,
            affiliation_name TEXT,
            city TEXT,
            country TEXT,
            affiliation_country_code TEXT,
            foreign key (affiliation_country_code) references JoinCountries(nobel_country_code)
        )
    """)

    cur.execute("""
        create table Laureate (
            laureate_id INTEGER PRIMARY KEY,
            laureate_name TEXT,
            born DATE,
            died DATE,
            born_country_code TEXT,
            died_country_code TEXT,
            gender TEXT,
            foreign key (born_country_code) references JoinCountries (nobel_country_code),
            foreign key (died_country_code) references JoinCountries (nobel_country_code)
        )
    """)

    cur.execute("""
        create table LaureateJoinAffiliation (
            laureate_id INTEGER,
            affiliation_id INTEGER,
            foreign key (laureate_id) references Laureate (laureate_id),
            foreign key (affiliation_id) references Affiliation (affiliation_id)
        )
    """)

    cur.execute("""
        create table Prize (
            prize_id INTEGER PRIMARY KEY,
            year INTEGER,
            category TEXT,
            share INTEGER,
            motivation TEXT
        )
    """)

    cur.execute("""
        create table LaureateJoinPrize (
            prize_id INTEGER,
            laureate_id INTEGER,
            foreign key (prize_id) references Prize (prize_id),
            foreign key (laureate_id) references Laureate (laureate_id)
        )
    """)

# Those tables are now created. This code takes all rows in the database and appropriately distributes the information.
    
    con.executescript("""
        INSERT INTO JoinCountries (nobel_country_code, gdp_country_name)
        SELECT DISTINCT code, country FROM gdp_codes;

        INSERT INTO GDPFull (country, year, gdp)
        SELECT DISTINCT country, year, gdp FROM gdp
        WHERE gdp IS NOT NULL;

        INSERT INTO Affiliation (affiliation_name, city, country, affiliation_country_code)
        SELECT DISTINCT affiliation_name, affiliation_city, affiliation_country, affiliation_country_code FROM laureates
        WHERE affiliation_name IS NOT NULL;

        INSERT INTO Laureate (laureate_name, born, died, born_country_code, died_country_code, gender)
        SELECT DISTINCT CONCAT(firstname, ' ', surname), born, died, bornCountryCode, diedCountryCode, gender FROM laureates;

        INSERT INTO PRIZE (year, category, share, motivation)
        SELECT DISTINCT prize_year, prize_category, prize_share, prize_motivation FROM laureates;

        INSERT INTO LaureateJoinAffiliation (laureate_id, affiliation_id)
        SELECT DISTINCT l.laureate_id, a.affiliation_id
        FROM laureates o
        JOIN Laureate l ON l.laureate_name = CONCAT(o.firstname, ' ', o.surname)
        JOIN Affiliation a ON a.affiliation_name = o.affiliation_name 
        AND a.country IS o.affiliation_country 
        AND a.city IS o.affiliation_city;

        INSERT INTO LaureateJoinPrize (prize_id, laureate_id)
        SELECT DISTINCT p.prize_id, l.laureate_id
        FROM laureates o
        JOIN Laureate l ON l.laureate_name = CONCAT(o.firstname, ' ', o.surname) AND l.born = o.born
        JOIN Prize p ON p.year = o.prize_year AND p.category = o.prize_category AND p.motivation = o.prize_motivation;

        DROP TABLE gdp;
        DROP TABLE laureates;
        DROP TABLE nobel_codes;
        DROP TABLE gdp_codes;
    """)

con.close()
