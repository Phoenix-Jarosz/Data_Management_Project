import sqlite3

#this code creates additional tables for the database
#the next step is populating the tables with elements from the main laureate table that we started with

with sqlite3.connect("laureate_1nf.db") as con:
    cur = con.cursor()

    cur.execute("""
        create table Countries (
            country_code TEXT,
            country_name TEXT,
            primary key (country_code)
        )
    """)

    cur.execute("""
            create table Prizes (
            prize_id INTEGER,
            laureate_id INTEGER,
            prize_category TEXT,
            prize_motivation TEXT,
            prize_year INTEGER,
            primary key (prize_id),
            foreign key (laureate_id) references laureates (id)
        )
        """)

    cur.execute("""
            create table Affiliation (
                affiliation_id INTEGER,
                afiliation_name TEXT,
                city TEXT,
                country_code TEXT,
                primary key (affiliation_id),
                foreign key (country_code) references Countries (country_code)
            )
        """)


con.close()
