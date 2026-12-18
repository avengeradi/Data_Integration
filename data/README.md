# Dataset Instructions

This project uses the **MovieLens 1M Dataset** (GroupLens Research) paired with two JSON lookup tables for user demographics.

## Required Files

1. Download the MovieLens 1M archive (`ml-1m.zip`) from GroupLens: https://grouplens.org/datasets/movielens/1m/
2. Extract the three raw `.dat` files into `data/raw/` (locally) or `/Volumes/workspace/default/movielens_1m/raw/` (in Databricks):
   - `ratings.dat` (1,000,209 ratings, `::` delimited, no header)
   - `users.dat` (6,040 users, `::` delimited, no header)
   - `movies.dat` (3,883 movies, `::` delimited, `ISO-8859-1` encoded, no header)
3. Upload the provided lookup files from `data/raw/lookups/` into `/Volumes/workspace/default/movielens_1m/raw/lookups/`:
   - `age_lookup.json`
   - `occupation_lookup.json`
