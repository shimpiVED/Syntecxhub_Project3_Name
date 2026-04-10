import os
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 1. LOAD DATA
# =========================
FILE_NAME = "netflix_titles.csv"

if not os.path.exists(FILE_NAME):
    raise FileNotFoundError(f"{FILE_NAME} not found in current folder")

df = pd.read_csv(FILE_NAME)

# =========================
# 2. DATA CLEANING
# =========================
df.drop_duplicates(inplace=True)

# Convert date
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

# Clean duration (extract number)
df['duration_int'] = df['duration'].str.extract('(\d+)').astype(float)

# Drop rows with missing important values
df = df.dropna(subset=['type', 'listed_in'])

# =========================
# 3. CREATE OUTPUT FOLDER
# =========================
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# 4. TYPE DISTRIBUTION
# =========================
type_counts = df['type'].value_counts()

plt.figure()
type_counts.plot(kind='bar')
plt.title('Content Distribution (Movies vs TV Shows)')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/type_distribution.png")
plt.close()

# =========================
# 5. CONTENT GROWTH OVER TIME
# =========================
year_trend = df['year_added'].value_counts().sort_index()

plt.figure()
year_trend.plot(kind='line', marker='o')
plt.title('Content Growth Over Time')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.grid()
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/growth_trend.png")
plt.close()

# =========================
# 6. GENRE ANALYSIS
# =========================
genres = df['listed_in'].str.split(', ')
genres_exploded = genres.explode()

top_genres = genres_exploded.value_counts().head(10)

plt.figure()
top_genres.sort_values().plot(kind='barh')
plt.title('Top 10 Genres')
plt.xlabel('Count')
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/top_genres.png")
plt.close()

# =========================
# 7. RUNTIME DISTRIBUTION (MOVIES ONLY)
# =========================
movies = df[df['type'] == 'Movie']

plt.figure()
movies['duration_int'].dropna().plot(kind='hist', bins=30)
plt.title('Movie Duration Distribution')
plt.xlabel('Minutes')
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/duration_distribution.png")
plt.close()

# =========================
# 8. TOP 10 YEARS
# =========================
top_years = df['year_added'].value_counts().head(10)

# =========================
# 9. SAVE TOP LISTS
# =========================
top_genres.to_csv(f"{OUTPUT_DIR}/top_genres.csv")
top_years.to_csv(f"{OUTPUT_DIR}/top_years.csv")

# =========================
# 10. SUMMARY REPORT
# =========================
summary = f"""
========== NETFLIX DATASET EDA REPORT ==========

Total Titles: {len(df)}

Movies: {type_counts.get('Movie', 0)}
TV Shows: {type_counts.get('TV Show', 0)}

Top Genre: {top_genres.index[0]}
Top Genre Count: {top_genres.iloc[0]}

Year with Most Content: {top_years.index[0]}
Titles in that Year: {top_years.iloc[0]}

================================================
"""

print(summary)

with open(f"{OUTPUT_DIR}/summary.txt", "w") as f:
    f.write(summary)

# =========================
# 11. DONE MESSAGE
# =========================
print(f"All outputs saved in '{OUTPUT_DIR}' folder.")