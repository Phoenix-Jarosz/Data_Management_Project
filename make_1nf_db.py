from gdp_to_db import make_gdp_db
from laureate_to_db import make_laureate_db
from countries_to_db import make_countries_db

db_name = 'nobel_prize_1nf.db'

make_gdp_db('GDP.csv',db_name)
make_laureate_db(db_name)
make_countries_db(db_name)