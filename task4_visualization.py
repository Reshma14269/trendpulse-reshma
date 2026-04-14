import os
import textwrap

import matplotlib.pyplot as plt
import pandas as pd


INPUT_CSV = os.path.join("data", "trends_analysed.csv")
OUTPUT_DIR = "outputs"


def shorten_title(title, max_len=50):
    """Shorten long titles so chart labels stay readable."""
    title = str(title).strip()
    if len(title) <= max_len:
        return title
    return textwrap.shorten(title, width=max_len, placeholder="...")


def load_data():
    """Load analysed CSV and ensure output directory exists."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    return pd.read_csv(INPUT_CSV)


def chart_top_stories(df):
    """Chart 1: horizontal bar chart for top 10 stories by score."""
    top_10 = df.nlargest(10, "score").copy()
    top_10["short_title"] = top_10["title"].apply(shorten_title)

    plt.figure(figsize=(10, 6))
    plt.barh(top_10["short_title"], top_10["score"], color="steelblue")
    plt.xlabel("Score")
    plt.ylabel("Story Title")
    plt.title("Top 10 Stories by Score")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "chart1_top_stories.png"), dpi=300)
    plt.close()


def chart_categories(df):
    """Chart 2: bar chart of stories per category."""
    category_counts = df["category"].value_counts()
    colors = ["#4c78a8", "#f58518", "#54a24b", "#e45756", "#72b7b2"]

    plt.figure(figsize=(8, 5))
    plt.bar(category_counts.index, category_counts.values, color=colors[: len(category_counts)])
    plt.xlabel("Category")
    plt.ylabel("Number of Stories")
    plt.title("Stories per Category")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "chart2_categories.png"), dpi=300)
    plt.close()


def chart_scatter(df):
    """Chart 3: scatter of score vs comments by popularity."""
    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    plt.figure(figsize=(8, 6))
    plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular", alpha=0.7, color="#f58518")
    plt.scatter(popular["score"], popular["num_comments"], label="Popular", alpha=0.7, color="#4c78a8")
    plt.xlabel("Score")
    plt.ylabel("Number of Comments")
    plt.title("Score vs Comments")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "chart3_scatter.png"), dpi=300)
    plt.close()


def dashboard(df):
    """Bonus: combine all three visualizations in one figure."""
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    # Panel 1: Top stories
    top_10 = df.nlargest(10, "score").copy()
    top_10["short_title"] = top_10["title"].apply(shorten_title)
    axes[0].barh(top_10["short_title"], top_10["score"], color="steelblue")
    axes[0].set_title("Top 10 Stories by Score")
    axes[0].set_xlabel("Score")
    axes[0].set_ylabel("Story Title")
    axes[0].invert_yaxis()

    # Panel 2: Category counts
    category_counts = df["category"].value_counts()
    colors = ["#4c78a8", "#f58518", "#54a24b", "#e45756", "#72b7b2"]
    axes[1].bar(category_counts.index, category_counts.values, color=colors[: len(category_counts)])
    axes[1].set_title("Stories per Category")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Count")
    axes[1].tick_params(axis="x", rotation=20)

    # Panel 3: Scatter by popularity
    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]
    axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular", alpha=0.7, color="#f58518")
    axes[2].scatter(popular["score"], popular["num_comments"], label="Popular", alpha=0.7, color="#4c78a8")
    axes[2].set_title("Score vs Comments")
    axes[2].set_xlabel("Score")
    axes[2].set_ylabel("Comments")
    axes[2].legend()

    fig.suptitle("TrendPulse Dashboard", fontsize=16)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(os.path.join(OUTPUT_DIR, "dashboard.png"), dpi=300)
    plt.close(fig)


def main():
    df = load_data()
    chart_top_stories(df)
    chart_categories(df)
    chart_scatter(df)
    dashboard(df)
    print("Saved chart files to outputs/")


if __name__ == "__main__":
    main()
