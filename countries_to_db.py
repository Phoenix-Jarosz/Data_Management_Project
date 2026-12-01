import pandas as pd
import requests
import json
import sqlite3
from gdp_to_db import get_gdp_countries

headers = {
    'user-agent': 'Student/ I am studying data science/ WashU in St Louis'
}

manual_match = [
    ['CD', 'Congo, Dem. Rep.'],
    ['CZ', 'Czechia'],
    ['EG', 'Egypt, Arab Rep.'],
    ['GP', 'France'],
    ['IR', 'Iran, Islamic Rep.'],
    ['KR', 'Korea, Rep.'],
    ['LC', 'St. Lucia'],
    ['NL', 'Netherlands'],
    ['RU', 'Russian Federation'],
    ['SK', 'Slovak Republic'],
    ['TL', 'Timor-Leste'],
    ['TR', 'Turkiye'],
    ['TW', 'China'],
    ['US', 'United States'],
    ['VE', 'Venezuela, RB'],
    ['YE', 'Yemen, Rep.'],
    ['YU', 'Serbia']]


def make_countries_db():
    countries_url = 'https://api.nobelprize.org/v1/country.json'

    countries_response = requests.get(countries_url, headers=headers)
    countries = json.loads(countries_response.text)
    
    nobel_codes = [[c.get('name'),c.get('code')] for c in countries.get('countries') if c.get('code') != None]
    gdp_countries = get_gdp_countries('GDP.csv')
    gdp_codes = []
    for pair in nobel_codes:
        if pair[0] in gdp_countries:
            gdp_codes.append([pair[0],pair[1]])
        else:
            pass
    gdp_codes.extend(manual_match)
    
    nobel_codes = pd.DataFrame(nobel_codes,columns=['country','code'])
    gdp_codes = pd.DataFrame(gdp_codes,columns=['country','code'])
    
    conn = sqlite3.connect("nobel_prize_1nf.db")
    cursor = conn.cursor()
    
    nobel_codes.to_sql(
        name = "nobel_codes",
        con = conn,
        if_exists="replace",
        index = True,
    )

    gdp_codes.to_sql(
        name = "gdp_codes",
        con = conn,
        if_exists="replace",
        index = True,
    )
    
    conn.commit()
    conn.close()