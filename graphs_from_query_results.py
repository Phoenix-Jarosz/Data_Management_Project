import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def graph_prizes_per_country(): #good
    df = pd.read_csv("query_results/gdp_per_prize.csv")

    counts = df["country"].value_counts()
    print(counts)
    counts.plot.bar(edgecolor="black")
    plt.xlabel("Country")
    plt.ylabel("Number of Prizes")
    plt.title("Prizes per Country")

    plt.savefig("graphs/prizes_per_country.png")
    plt.clf()


def us_gdp(): #good
    df = pd.read_csv("query_results/previous_gdp.csv")

    us_df = df[df["country"] == "United States"]
    plt.plot(us_df["year"], us_df["previousAvgGDP"])
    #plt.plot(us_df["year"], us_df["gdp"])

    plt.xlabel("Year")
    plt.ylabel("Averaged GDP")
    plt.title("Average GDP of Previous Years for the US")

    plt.savefig("graphs/us_gdp.png")
    plt.clf()


def bar_graph_category(): #good
    df = pd.read_csv("query_results/gdp_per_prize.csv")
    df = df[df["country"] == "US"]
    counts = df["category"].value_counts()
    counts.plot.bar(edgecolor="black")
    
    plt.xlabel("Category")
    plt.ylabel("Number of Prizes")
    plt.title("Number of Prizes per Category in the US")
    plt.tight_layout()
    plt.savefig("graphs/us_category_bar.png")
    plt.clf()


def us_prize_per_decade(): #good
    df = pd.read_csv("query_results/gdp_per_prize.csv")
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["decade"] = (df["year"] // 10 * 10).astype("Int64")

    decades = range(1960, 2030, 10)

    us_df = df[df["country"] == "US"].drop_duplicates("prize_id")
    world_df = df.drop_duplicates("prize_id")

    counts = pd.DataFrame({
        "United States": us_df["decade"].value_counts().reindex(decades, fill_value=0),
        "World": world_df["decade"].value_counts().reindex(decades, fill_value=0),
    })

    counts.plot.bar(edgecolor="black")

    plt.xlabel("Decade")
    plt.ylabel("Number of Prizes")
    plt.title("Prizes per Decade: United States vs. World")
    plt.xticks(rotation=0)

    plt.savefig("graphs/us_prize_per_decade.png")
    plt.clf()


graph_prizes_per_country()
us_gdp()
bar_graph_category()


us_prize_per_decade()
