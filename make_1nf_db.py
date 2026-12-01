from gdp_to_db import make_gdp_db
from laureate_to_db import make_laureate_db
from countries_to_db import make_countries_db

make_gdp_db('GDP.csv')
make_laureate_db()
make_countries_db()