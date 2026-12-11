import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#Each function produces a graph that was used for analysis and was displayed in our presentation

def graph_prizes_per_country(country):
    df = pd.read_csv(f"query_results/{country}_gdp.csv")

    counts = df["country"].value_counts()
    print(counts)
    counts.plot.bar(edgecolor="black")
    plt.xlabel("Country")
    plt.ylabel("Number of Prizes")
    plt.title("Prizes per Country")

    plt.savefig(f"graphs/{country}_prizes_per_country.png")
    plt.clf()


def us_gdp():
    df = pd.read_csv("query_results/previous_gdp.csv")

    us_df = df[df["country"] == "United States"]
    plt.plot(us_df["year"], us_df["previousAvgGDP"])


    plt.xlabel("Year")
    plt.ylabel("Averaged GDP")
    plt.title("Average GDP of Previous Years for the US")

    plt.savefig("graphs/us_gdp.png")
    plt.clf()


def bar_graph_category_us(country): 
    df = pd.read_csv(f"query_results/{country}_gdp.csv")
    df = df[df["country"] == "US"]
    counts = df["category"].value_counts()
    counts.plot.bar(edgecolor="black")
    
    plt.xlabel("Category")
    plt.ylabel("Number of Prizes")
    plt.title("Number of Prizes per Category in the US")
    plt.tight_layout()
    plt.savefig(f"graphs/{country}_us_category_bar.png")
    plt.clf()

def bar_graph_category_world(country): 
    df = pd.read_csv(f"query_results/{country}_gdp.csv")
    counts = df["category"].value_counts()
    counts.plot.bar(edgecolor="black")
    
    plt.xlabel("Category")
    plt.ylabel("Number of Prizes")
    plt.title("Number of Prizes per Category")
    plt.tight_layout()
    plt.savefig(f"graphs/{country}_world_category_bar.png")
    plt.clf()

def us_prize_per_decade(country):
    df = pd.read_csv(f"query_results/{country}_gdp.csv")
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

    plt.savefig(f"graphs/{country}_us_prize_per_decade.png")
    plt.clf()

def prizes_vs_gdp_scatter(country):
    df = pd.read_csv(f"query_results/{country}_gdp.csv")

    stats = df.groupby("country").agg(
        prizes=("prize_id", "nunique"),
        gdp=("previousAvgGDP", "mean"),
    )

    others = stats.drop("US")
    plt.scatter(others["gdp"], others["prizes"], label="Other countries")
    plt.scatter(stats.loc["US", "gdp"], stats.loc["US", "prizes"],
                color="red", s=100, label="United States")

    plt.xscale("log")
    plt.xlabel("Previous Averaged GDP (log)")
    plt.ylabel("Number of Prizes")
    plt.title("Number of Prizes vs. GDP by Country")
    plt.legend()

    plt.savefig(f"graphs/{country}_prizes_vs_gdp_scatter.png")
    plt.clf()

def prizes_vs_gdp__specific_year_scatter(country):
    df = pd.read_csv(f"query_results/{country}_gdp.csv")

    stats = df.groupby("country").agg(
        prizes=("prize_id", "nunique"),
        gdp=("previousAvgGDP", "mean"),
    )

    others = stats.drop("US")
    plt.scatter(others["gdp"], others["prizes"], label="Other countries")
    plt.scatter(stats.loc["US", "gdp"], stats.loc["US", "prizes"],
                color="red", s=100, label="United States")

    plt.xscale("log")
    plt.xlabel("Previous Averaged GDP (log)")
    plt.ylabel("Number of Prizes")
    plt.title("Number of Prizes vs. GDP by Country")
    plt.legend()

    plt.savefig(f"graphs/{country}_prizes_vs_gdp_scatter.png")
    plt.clf()

us_gdp()

affiliation = "affiliation" #query_results/affiliation_gdp.csv"
born = "born" #"query_results/born_gdp.csv"
countries = [affiliation, born]
for type in countries:
    graph_prizes_per_country(type)

    bar_graph_category_us(type)
    bar_graph_category_world(type)


    us_prize_per_decade(type)
    prizes_vs_gdp_scatter(type)

