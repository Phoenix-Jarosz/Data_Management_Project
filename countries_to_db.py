# The purpose of this script is to match up the different countries in the nobel dataset and the gdp dataset

# Import necessary libraries
import pandas as pd
import requests
import json
import sqlite3
from gdp_to_db import get_gdp_countries

# Some countries had to be manually matched because of the unique namings in either dataset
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

# Header used in API request
headers = {
    'user-agent': 'Student/ I am studying data science/ WashU in St Louis'
}

# This function gets the countries codes that the Nobel API uses and matches those names up with those in the Kaggle GDP dataset
def make_countries_db(db_name):
    countries_url = 'https://api.nobelprize.org/v1/country.json' # API request

    countries_response = requests.get(countries_url, headers=headers)
    countries = json.loads(countries_response.text)

    # Lists the country code pairs for the Nobel dataset
    nobel_codes = [[c.get('name'),c.get('code')] for c in countries.get('countries') if c.get('code') != None] 
    
    gdp_countries = get_gdp_countries('GDP.csv') # Calls for row names in the GDP dataset
    gdp_codes = []

    # First, if names match then the two countries are automatically paired
    for pair in nobel_codes:
        if pair[0] in gdp_countries:
            gdp_codes.append([pair[0],pair[1]])
        else:
            pass
    
    # If a country code is left without match in the GDP dataset, it is paired manually using the table above
    gdp_codes.extend(manual_match)

    # These two tables are then put into the db file
    nobel_codes = pd.DataFrame(nobel_codes,columns=['country','code'])
    gdp_codes = pd.DataFrame(gdp_codes,columns=['country','code'])
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    nobel_codes.to_sql(
        name = "nobel_codes",
        con = conn,
        if_exists="replace",
        index = False,
    )

    gdp_codes.to_sql(
        name = "gdp_codes",
        con = conn,
        if_exists="replace",
        index = False,
    )
    
    conn.commit()
    conn.close()