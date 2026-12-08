# This code outputs adds to our db file the laureate dataset in first normal form

# Import necessary libraries
import requests
import json
import sqlite3
import pandas as pd
import code

add_affil_country = []

# This function iterates through every laurate, then every prize, then every affiliation to eliminate non-atomic values
def normalize_df_to_1nf(df):
    countries_url = 'https://api.nobelprize.org/v1/country.json' # API request

    countries_response = requests.get(countries_url, headers=headers)
    countries = json.loads(countries_response.text).get('countries')

    match = {}
    for c in countries:
        match[c.get('name')] = c.get('code')
    
    match['Czechoslovakia (now Czech Republic)'] = 'CZ'
    match['Germany (now France)'] = 'GP'
    match['USSR (now Russia)'] = 'RU'
    
    rows = []
    
    for laureate in df.iloc[:, 0]:

        column_names = {}
        for key, value in laureate.items():
            if key != "prizes":
                column_names[key] = value
        
        prize_column_names = {}
        for prize in laureate.get("prizes") or [None]:
            prize = prize or {}

            for key, value in prize.items():
                if key != "affiliations":
                    prize_column_names[f"prize_{key}"] = value

            for affiliation in prize.get("affiliations") or [None]:
                row = column_names.copy()
                
                row.update(prize_column_names)
                row.update({
                    f"affiliation_{key}": value
                    for key, value in (affiliation or {}).items()
                })
                
                rows.append(row)
    df = pd.DataFrame(rows)
    df['affiliation_country_code'] = df['affiliation_country'].map(match)
    return df

# Header explains to the Nobel API the request being made
headers = {
    'user-agent': 'Student/ I am studying data science/ WashU in St Louis'
}

# prizes_url = 'https://api.nobelprize.org/2.1/nobelPrizes'
# prizes_response = requests.get(prizes_url, headers=headers)
# prizes = json.loads(prizes_response.text)

laureate_url = 'https://api.nobelprize.org/v1/laureate.json'

# This function makes the API request, calls the function outlined above, and puts the newly formed database into the db file

def make_laureate_db(db_name):
    laureate_response = requests.get(laureate_url, headers=headers)
    laureates = json.loads(laureate_response.text)

    # a_countries = set()
    # for l in laureates.get('laureates'):
    #     for p in l.get('prizes'):
    #         for a in p.get('affiliations'):
    #             try:
    #                 a_countries.add(a.get('country'))
    #             except:
    #                 pass

    # make_affil_match(a_countries)
    
    df_laureates = pd.DataFrame(laureates)
    df_laureates_1nf = normalize_df_to_1nf(df_laureates)
    
    # df_laureates_1nf.to_csv("1nf_laureate.csv", index=False) 
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    df_laureates_1nf.to_sql(
        name = "laureates",
        con = conn,
        if_exists="replace",
        index = True,
    )

    sql = """
        ALTER TABLE laureates
        DROP COLUMN id;
    """.strip()

    cursor.execute(sql)
    
    conn.commit()
    conn.close()