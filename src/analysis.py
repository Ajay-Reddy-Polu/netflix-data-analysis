# src/analysis.py
"""
Netflix Data Analysis - Beginner friendly script
Run: python src/analysis.py
Outputs: console summaries and saved plots in ../plots/
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ensure plots directory exists
ROOT = os.path.dirname(os.path.dirname(__file__))  # project root
PLOTS_DIR = os.path.join(ROOT, "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

DATA_PATH = os.path.join(ROOT, "data", "netflix_titles.csv")

def load_data(path=DATA_PATH):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at: {path}")
    df = pd.read_csv(path)
    return df

def basic_info(df):
    print("== Basic info == ")
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nMissing values per column:")
    print(df.isnull().sum())

def clean_data(df):
    df = df.dropna(subset=['title', 'type'])
    if 'release_year' in df.columns:
        df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce').astype('Int64')
    return df

def plot_type_counts(df):
    counts = df['type'].value_counts()
    ax = counts.plot(kind='bar', rot=0)
    ax.set_title("Movies vs TV Shows")
    ax.set_xlabel("Type")
    ax.set_ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "type_counts.png"))
    plt.close()
    print("Saved plot: plots/type_counts.png")
    print(counts.to_string())

def top_genres(df, top_n=10):
    if 'listed_in' not in df.columns:
        return
    s = df['listed_in'].dropna().str.split(',').explode().str.strip()
    top = s.value_counts().head(top_n)
    ax = top.plot(kind='bar', rot=45)
    ax.set_title(f"Top {top_n} Genres")
    ax.set_xlabel("Genre")
    ax.set_ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "top_genres.png"))
    plt.close()
    print("Saved plot: plots/top_genres.png")
    print(top.to_string())

def releases_per_year(df):
    if 'release_year' not in df.columns:
        return
    counts = df['release_year'].dropna().astype(int).value_counts().sort_index()
    ax = counts.plot(kind='line')
    ax.set_title("Releases per Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "releases_per_year.png"))
    plt.close()
    print("Saved plot: plots/releases_per_year.png")

def top_countries(df, top_n=10):
    if 'country' not in df.columns:
        return
    countries = df['country'].dropna().str.split(',').explode().str.strip().value_counts().head(top_n)
    ax = countries.plot(kind='bar', rot=45)
    ax.set_title(f"Top {top_n} Production Countries")
    ax.set_xlabel("Country")
    ax.set_ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "top_countries.png"))
    plt.close()
    print("Saved plot: plots/top_countries.png")
    print(countries.to_string())

def main():
    try:
        df = load_data()
    except FileNotFoundError as e:
        print(e)
        print("Place the CSV at:", DATA_PATH)
        return

    basic_info(df)
    df = clean_data(df)
    plot_type_counts(df)
    top_genres(df)
    releases_per_year(df)
    top_countries(df)
    print("\nAnalysis complete. Check the 'plots/' folder for images.")

if __name__ == "__main__":
    main()
