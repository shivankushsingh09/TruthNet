import pandas as pd
import os

def split_dataset(input_file, part1_file, part2_file, split_row=3000):
    print(f"Reading {input_file}...")
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    df = pd.read_csv(input_file)
    print(f"Dataset loaded. Total rows: {len(df)}")
    
    print(f"Splitting at row {split_row}...")
    df_part1 = df.iloc[:split_row]
    df_part2 = df.iloc[split_row:]
    
    print(f"Saving {part1_file}...")
    df_part1.to_csv(part1_file, index=False)
    
    print(f"Saving {part2_file}...")
    df_part2.to_csv(part2_file, index=False)
    
    print("Split complete!")
    print(f"Part 1 size: {os.path.getsize(part1_file) / (1024*1024):.2f} MB")
    print(f"Part 2 size: {os.path.getsize(part2_file) / (1024*1024):.2f} MB")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_csv = os.path.join(base_dir, "data", "fake_real_news.csv")
    p1 = os.path.join(base_dir, "data", "fake_real_news_part1.csv")
    p2 = os.path.join(base_dir, "data", "fake_real_news_part2.csv")
    
    split_dataset(input_csv, p1, p2)
