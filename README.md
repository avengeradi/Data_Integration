# MovieLens 1M Data Integration & Analytics (Databricks + PySpark)

An end-to-end PySpark ETL and Spark SQL analytics pipeline built on **Databricks Unity Catalog Volumes** using the MovieLens 1M dataset (1,000,209 ratings, 6,040 users, 3,883 movies) enriched with semi-structured JSON demographic lookups.

## Pipeline Architecture

1. **Stage 1 — Ingestion (`src/ingestion.py`)**
   - Reads headerless `::`-delimited `.dat` files (`ratings.dat`, `users.dat`, `movies.dat`) with explicit `StructType` schemas.
   - Preserves leading zeros in US ZIP codes (`StringType`) and fixes accented characters in titles using `ISO-8859-1` encoding.
   - Loads `age_lookup.json` and `occupation_lookup.json` and writes all 5 raw tables to Parquet.
2. **Stage 2 — Cleaning, QA & Integration (`src/transformations.py`)**
   - Filters valid 1–5 star ratings, deduplicates `(UserID, MovieID)`, and parses Unix timestamps to UTC date/year/month columns.
   - Standardizes gender/ZIP codes and enriches numeric demographic codes via broadcast joins.
   - Replaces HTML entities (`&#8230;` -> `...`), extracts `release_year` and `release_decade`, and splits pipe-delimited `Genres` into arrays.
   - Runs automated SQL quality checks and writes a combined Parquet dataset partitioned by `release_decade`, verifying zero row-count inflation (1,000,209 rows).
3. **Stage 3 — Spark SQL Analytics & Charts (`src/analytics.py`, `src/visualization.py`)**
   - Answers 7 analytical business questions covering star distribution, genre volume vs. quality (`LATERAL VIEW EXPLODE`), top 10 films (`HAVING COUNT(*) >= 250`), age/gender trends, occupation activity, release decades, and monthly activity.
   - Generates 4 publication-ready `matplotlib` charts saved at 200 DPI.

## Key Verified Findings

| Metric / Question | Result |
| :--- | :--- |
| **Total Clean Ratings** | 1,000,209 (0 duplicates dropped) |
| **Unrated Catalog Movies** | 177 out of 3,883 |
| **Leading-Zero ZIP Codes Preserved** | 662 users |
| **Most Common Star Rating** | 4 Stars (34.89%), followed by 3 Stars (26.11%) |
| **Most Rated Genre** | Comedy (356,580 ratings; avg 3.52) |
| **Highest-Rated Genre** | Film-Noir (4.08 avg across 44 movies) |
| **#1 Movie (>= 250 Ratings)** | *Seven Samurai* (1954) — 4.56 avg (628 ratings) |
| **Peak Rating Decade (Avg Score)** | 1940s (4.05 avg) vs. 1990s highest volume (532,843 ratings) |

## How to Run

### Option A: Databricks (Recommended)
1. Clone this repository into **Databricks Git Folders (Repos)**.
2. Open `notebooks/movielens_1m_etl.py` and run the setup cell to create `/Volumes/workspace/default/movielens_1m/`.
3. Upload `ratings.dat`, `users.dat`, and `movies.dat` to `raw/` and the JSON files from `data/raw/lookups/` to `raw/lookups/`.
4. Click **Run All**.

### Option B: Local PySpark
```bash
pip install -r requirements.txt
# Place ratings.dat, users.dat, movies.dat inside ./data/raw/
python -m src.pipeline --base-dir ./data
```
