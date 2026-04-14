import os



import numpy as np

import pandas as pd





INPUT_CSV = os.path.join("data", "trends_clean.csv")

OUTPUT_CSV = os.path.join("data", "trends_analysed.csv")





def load_and_explore():

  """Load cleaned data and print quick exploration output."""

  df = pd.read_csv(INPUT_CSV)



  print(f"Loaded data: {df.shape}")

  print("\nFirst 5 rows:")

  print(df.head())



  avg_score = df["score"].mean()

  avg_comments = df["num_comments"].mean()

  print(f"\nAverage score : {avg_score:.2f}")

  print(f"Average comments: {avg_comments:.2f}")



  return df, avg_score





def run_numpy_analysis(df):

  """Use NumPy to compute required score and category statistics."""

  scores = df["score"].to_numpy()

  comments = df["num_comments"].to_numpy()



  mean_score = np.mean(scores)

  median_score = np.median(scores)

  std_score = np.std(scores)

  max_score = np.max(scores)

  min_score = np.min(scores)



  # Use NumPy unique to find which category appears most.

  categories = df["category"].to_numpy()

  unique_categories, counts = np.unique(categories, return_counts=True)

  max_category_index = np.argmax(counts)

  most_common_category = unique_categories[max_category_index]

  most_common_count = counts[max_category_index]



  # Use NumPy argmax to find story with the most comments.

  top_comment_index = np.argmax(comments)

  top_comment_title = df.iloc[top_comment_index]["title"]

  top_comment_count = comments[top_comment_index]



  print("\n--- NumPy Stats ---")

  print(f"Mean score : {mean_score:.2f}")

  print(f"Median score : {median_score:.2f}")

  print(f"Std deviation: {std_score:.2f}")

  print(f"Max score  : {max_score}")

  print(f"Min score  : {min_score}")

  print(f"\nMost stories in: {most_common_category} ({most_common_count} stories)")

  print(f'\nMost commented story: "{top_comment_title}" - {top_comment_count} comments')





def add_columns(df, avg_score):

  """Add engagement and popularity columns required for Task 3."""

  # Engagement indicates discussion relative to the voting score.

  df["engagement"] = df["num_comments"] / (df["score"] + 1)



  # Mark stories as popular if they are above average score.

  df["is_popular"] = df["score"] > avg_score

  return df





def save_output(df):

  """Save analysed output for Task 4."""

  os.makedirs("data", exist_ok=True)

  df.to_csv(OUTPUT_CSV, index=False)

  print(f"\nSaved to {OUTPUT_CSV}")





def main():

  dataframe, average_score = load_and_explore()

  run_numpy_analysis(dataframe)

  analysed_dataframe = add_columns(dataframe, average_score)

  save_output(analysed_dataframe)





if __name__ == "__main__":

  main()