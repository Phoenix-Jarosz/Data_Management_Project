import pandas as pd
import sqlite3

def make_gdp_db(csv_filepath, db_name):
    df = pd.read_csv(csv_filepath)
    rows = []
    for country in df.itertuples():
        for i, year in enumerate(country[3:]):
            rows.append([country[1], df.columns[i+2], year])
    
    gdp_1nf = pd.DataFrame(rows,columns=['country','year','gdp'])
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    gdp_1nf.to_sql(
        name = "gdp",
        con = conn,
        if_exists="replace",
        index = False,
    )
    
    conn.commit()
    conn.close()

    return list(df.iloc[:,0])


def get_gdp_countries(csv_filepath):
    df = pd.read_csv(csv_filepath)
    return list(df.iloc[:,0])
    