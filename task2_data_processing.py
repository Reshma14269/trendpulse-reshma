import glob
import os

import pandas as pd


DATA_DIR = "data"
OUTPUT_CSV = os.path.join(DATA_DIR, "trends_clean.csv")


def find_latest_json_file():
    """Return the latest trends_YYYYMMDD.json file from data/."""
    pattern = os.path.join(DATA_DIR, "trends_*.json")
    json_files = sorted(glob.glob(pattern))
    if not json_files:
        return None
    return json_files[-1]


def load_data(json_path):
    """Load JSON file into a DataFrame and print initial row count."""
    df = pd.read_json(json_path)
    print(f"Loaded {len(df)} stories from {json_path}")
    return df


def clean_data(df):
    """Apply all required cleaning steps and print row counts."""
    # Remove duplicate stories by post_id.
    df = df.drop_duplicates(subset=["post_id"])
    print(f"After removing duplicates: {len(df)}")

    # Drop rows missing key fields.
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # Ensure numeric columns are integers.
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce").fillna(0)
    df = df.dropna(subset=["score"])
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].astype(int)

    # Strip extra spaces in title text.
    df["title"] = df["title"].astype(str).str.strip()

    # Remove low-quality stories with score < 5.
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    return df


def save_and_summarize(df):
    """Save cleaned CSV and print category summary."""
    os.makedirs(DATA_DIR, exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\nSaved {len(df)} rows to {OUTPUT_CSV}")

    print("\nStories per category:")
    category_counts = df["category"].value_counts()
    for category, count in category_counts.items():
        print(f"  {category:<14} {count}")


def main():
    json_path = find_latest_json_file()
    if json_path is None:
        print("No trends JSON file found in data/. Run Task 1 first.")
        return

    dataframe = load_data(json_path)
    cleaned_dataframe = clean_data(dataframe)
    save_and_summarize(cleaned_dataframe)


if __name__ == "__main__":
    main()
