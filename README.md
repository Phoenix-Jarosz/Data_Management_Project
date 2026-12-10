# Nobel Laureates and GDP

This GitHub repo contains the final database construction and querying scripts written by Phoneix Jarosz and Zach Nowacek for their final project in Data Manipulation and Managment at WashU for the Fall 2026 semester. The purpose of the database is to relate two data sources (the Nobel Prize API and a Kaggle Dataset on GDP). Having built that connection, data resulting from SQL queries made graphs that revealed the connections and correlations between Nobel laurates and GDP.

## Features
- make_1nf_db.py makes a first normal form database
- transforming_database_queries.py normalize the previous database into second normal form
- graphs_from_query_results.py makes graphs from queries designed to assess any relationship between laurates and GDP.

## Installation

Necessary libraries are pandas, requests, json, sqlite3, and code

## Usage

To make the first normal form database, run the following code in the terminal

```bash
python3 make_1nf_db.py
```

To make the second normal form database, run the following code in the terminal

```bash
python3 transforming_database_queries.py
```

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License
MIT License

Copyright (c) 2026 Phoneix Jarosz and Zach Nowacek

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

