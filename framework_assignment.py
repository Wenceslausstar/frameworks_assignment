# framework_assignment.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud


# Load and Clean Data
def load_and_clean_data(file_path="data/metadata.csv"):
    df = pd.read_csv(file_path)

    # Drop columns with >50% missing values
    df = df.dropna(axis=1, thresh=len(df) * 0.5)

    # Fill remaining missing values
    df = df.fillna("unknown")

    # Convert dates
    if "publish_time" in df.columns:
        df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
        df["year"] = df["publish_time"].dt.year

    # Word counts
    if "abstract" in df.columns:
        df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))
    if "title" in df.columns:
        df["title_word_count"] = df["title"].apply(lambda x: len(str(x).split()))

    return df


# Data Analysis Functions

def get_papers_per_year(df):
    if "year" in df.columns:
        return df["year"].value_counts().sort_index()
    return pd.Series([])


def get_top_journals(df, n=10):
    if "journal" in df.columns:
        return df["journal"].value_counts().head(n)
    return pd.Series([])


def get_common_title_words(df, n=10):
    if "title" in df.columns:
        all_titles = " ".join(df["title"].dropna().astype(str)).lower()
        words = re.findall(r"\b\w+\b", all_titles)
        return Counter(words).most_common(n)
    return []


def get_top_sources(df, n=10):
    if "source" in df.columns:
        return df["source"].value_counts().head(n)
    return pd.Series([])


def generate_wordcloud(df):
    if "title" in df.columns:
        all_titles = " ".join(df["title"].dropna().astype(str)).lower()
        return WordCloud(width=800, height=400, background_color="white").generate(all_titles)
    return None



# Visualization Functions

def plot_papers_per_year(df):
    papers_per_year = get_papers_per_year(df)
    if not papers_per_year.empty:
        plt.figure(figsize=(10, 6))
        sns.barplot(x=papers_per_year.index, y=papers_per_year.values, palette="viridis")
        plt.title("Number of Papers Published Per Year")
        plt.xlabel("Year")
        plt.ylabel("Number of Papers")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


def plot_top_journals(df, n=10):
    top_journals = get_top_journals(df, n)
    if not top_journals.empty:
        plt.figure(figsize=(10, 6))
        sns.barplot(x=top_journals.values, y=top_journals.index, palette="magma")
        plt.title(f"Top {n} Journals Publishing COVID-19 Research")
        plt.xlabel("Number of Papers")
        plt.ylabel("Journal")
        plt.tight_layout()
        plt.show()


def plot_common_title_words(df, n=10):
    common_words = get_common_title_words(df, n)
    if common_words:
        words, counts = zip(*common_words)
        plt.figure(figsize=(10, 6))
        sns.barplot(x=list(counts), y=list(words), palette="coolwarm")
        plt.title(f"Top {n} Most Frequent Words in Titles")
        plt.xlabel("Frequency")
        plt.ylabel("Word")
        plt.tight_layout()
        plt.show()


def plot_top_sources(df, n=10):
    top_sources = get_top_sources(df, n)
    if not top_sources.empty:
        plt.figure(figsize=(10, 6))
        sns.barplot(x=top_sources.values, y=top_sources.index, palette="cubehelix")
        plt.title(f"Top {n} Sources of Papers")
        plt.xlabel("Number of Papers")
        plt.ylabel("Source")
        plt.tight_layout()
        plt.show()
