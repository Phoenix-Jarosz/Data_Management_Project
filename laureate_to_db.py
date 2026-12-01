import requests
import json
import sqlite3
import pandas as pd
import code

#outputs a csv and db file of the laureate dataset


def normalize_df_to_1nf(df):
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

    return pd.DataFrame(rows)


headers = {
    'user-agent': 'Student/ I am studying data science/ WashU in St Louis'
}


prizes_url = 'https://api.nobelprize.org/2.1/nobelPrizes'

laureate_url = 'https://api.nobelprize.org/v1/laureate.json'

# prizes_response = requests.get(prizes_url, headers=headers)
# prizes = json.loads(prizes_response.text)

def make_laureate_db():
    laureate_response = requests.get(laureate_url, headers=headers)
    laureates = json.loads(laureate_response.text)
    
    df_laureates = pd.DataFrame(laureates)
    df_laureates_1nf = normalize_df_to_1nf(df_laureates)
    
    # df_laureates_1nf.to_csv("1nf_laureate.csv", index=False) 
    
    conn = sqlite3.connect("nobel_prize_1nf.db")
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