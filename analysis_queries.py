import csv
import sqlite3

db_path = "nobel_prize_2nf.db"  # or "nobel_prize_1nf.db" can be used

output_paths = []
queries = []

#adjust this if you want to average the gdp over a different amount of years for the window function
year_for_window = 20

#append a query and an output path everytime you want new query results

queries.append(f"""WITH query AS (
        SELECT
            country,
            year,
            gdp,
            AVG(gdp) OVER (
            PARTITION BY country
            ORDER BY year
            ROWS BETWEEN {year_for_window} PRECEDING AND 1 PRECEDING
            ) AS previousAvgGDP
        FROM GDPFull
        )
        SELECT DISTINCT
        p.prize_id,
        p.category,
        p.year,
        a.affiliation_country_code AS country,
        g.gdp,
        g.previousAvgGDP
        FROM Prize p
        JOIN LaureateJoinPrize ljp ON p.prize_id = ljp.prize_id
        JOIN LaureateJoinAffiliation lja ON ljp.laureate_id = lja.laureate_id
        JOIN Affiliation a ON lja.affiliation_id = a.affiliation_id
        JOIN JoinCountries jc ON a.affiliation_country_code = jc.nobel_country_code
        LEFT JOIN query g ON jc.gdp_country_name = g.country AND g.year = p.year
        """)
output_paths.append("query_results/affiliation_gdp.csv")

queries.append("""WITH prize_country AS (
        SELECT DISTINCT
            p.prize_id,
            p.year,
            l.born_country_code AS country,
            jc.gdp_country_name
        FROM Prize p
        JOIN LaureateJoinPrize ljp ON p.prize_id = ljp.prize_id
        JOIN Laureate l ON ljp.laureate_id = l.laureate_id
        JOIN JoinCountries jc ON l.born_country_code = jc.nobel_country_code
        
        )
        SELECT
        pc.country,
        COUNT(*) AS number_of_prizes,
        AVG(g.gdp) AS avg_gdp
        FROM prize_country pc
        LEFT JOIN GDPFull g
        ON pc.gdp_country_name = g.country
        AND g.year = pc.year
        GROUP BY pc.country
        ORDER BY avg_gdp ASC
""")
output_paths.append("query_results/gdp_asc_prize_count.csv")


queries.append(f"""SELECT
            country,
            year,
            gdp,
            AVG(gdp) OVER (
            PARTITION BY country
            ORDER BY year
            ROWS BETWEEN {year_for_window} PRECEDING AND 1 PRECEDING
            ) AS previousAvgGDP
        FROM GDPFull""")

output_paths.append("query_results/previous_gdp.csv")


queries.append(f"""WITH query AS (
        SELECT
            country,
            year,
            gdp,
            AVG(gdp) OVER (
            PARTITION BY country
            ORDER BY year
            ROWS BETWEEN {year_for_window} PRECEDING AND 1 PRECEDING
            ) AS previousAvgGDP
        FROM GDPFull
        )
        SELECT DISTINCT
        p.prize_id,
        p.category,
        p.year,
        l.born_country_code AS country,
        g.gdp,
        g.previousAvgGDP
        FROM Prize p
        JOIN LaureateJoinPrize ljp ON p.prize_id = ljp.prize_id
        JOIN Laureate l ON ljp.laureate_id = l.laureate_id
        JOIN JoinCountries jc ON l.born_country_code = jc.nobel_country_code
        LEFT JOIN query g ON jc.gdp_country_name = g.country AND g.year = p.year
""")

output_paths.append("query_results/born_gdp.csv")

for i in range(len(queries)):
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(queries[i])
        
        headers = [description[0] for description in cursor.description]
        rows = cursor.fetchall()

    with open(output_paths[i], "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

