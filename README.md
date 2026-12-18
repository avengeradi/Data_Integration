# MovieLens 1M Data Integration & Analytics (Databricks + PySpark)

An end-to-end PySpark ETL and Spark SQL analytics pipeline built on **Databricks Unity Catalog Volumes** using the MovieLens 1M dataset (1,000,209 ratings, 6,040 users, 3,883 movies) enriched with semi-structured JSON demographic lookups.

## How to Run

### Databricks
1. Clone this repository into **Databricks Git Folders (Repos)**.
2. Open `notebooks/movielens_1m_etl.py` and run the setup cell to create `/Volumes/workspace/default/movielens_1m/`.
3. Upload `ratings.dat`, `users.dat`, and `movies.dat` to `raw/` and the JSON files from `data/raw/lookups/` to `raw/lookups/`.
4. Click **Run All**.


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

