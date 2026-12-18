# Databricks notebook source
# MAGIC %md
# MAGIC # MovieLens 1M Data Integration Project (Databricks)
# MAGIC
# MAGIC **Goal:** Load raw movie, user, and rating files in Databricks, clean and combine them into Parquet files, run Spark SQL queries to answer business questions, and plot clear charts.
# MAGIC
# MAGIC **Structure (3 Stages):**
# MAGIC 1. **Stage 1: Setup & Raw Ingestion** — Configure Unity Catalog Volume paths, validate uploaded `.dat` and `.json` files, load with explicit schemas, and save as Parquet.
# MAGIC 2. **Stage 2: Cleaning & Combining** — Clean ratings, users, and movies, run SQL data quality checks, and write a partitioned combined Parquet dataset (`release_decade`).
# MAGIC 3. **Stage 3: Business Analytics & Visualization** — Run Spark SQL queries (`Q1`–`Q7`) and generate 4 `matplotlib` charts.

# COMMAND ----------

import os
import sys

# Add repository root to sys.path so `src` imports cleanly in Databricks Git Folders
repo_root = os.path.abspath("..")
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)

from src.config import PipelinePaths
from src.ingestion import load_raw_tables, save_raw_as_parquet
from src.transformations import (
    clean_movies,
    clean_ratings,
    clean_users,
    combine_and_save,
    run_data_quality_checks,
)
from src.analytics import run_business_queries
from src.visualization import generate_all_charts

# COMMAND ----------

# MAGIC %md
# MAGIC ## Stage 1: Setup & Loading Raw Data

# COMMAND ----------

spark.conf.set("spark.sql.session.timeZone", "UTC")
spark.sql("CREATE VOLUME IF NOT EXISTS workspace.default.movielens_1m")

paths = PipelinePaths.from_base("/Volumes/workspace/default/movielens_1m")
paths.ensure_directories(dbutils=dbutils)

print("Spark version:", spark.version)
print("Raw data dir :", paths.raw_dir)
display(dbutils.fs.ls(paths.raw_dir))
display(dbutils.fs.ls(paths.lookups_dir))

# COMMAND ----------

raw_tables = load_raw_tables(spark, paths)
for table_name, df in raw_tables.items():
    print(f"{table_name:12s} rows: {df.count()}")

save_raw_as_parquet(raw_tables, paths)
print("All 5 raw tables saved to Parquet in:", paths.step1_dir)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Stage 2: Cleaning, Quality Checks & Combining Data

# COMMAND ----------

ratings_clean = clean_ratings(spark.read.parquet(f"{paths.step1_dir}/ratings"))
users_clean = clean_users(
    spark.read.parquet(f"{paths.step1_dir}/users"),
    spark.read.parquet(f"{paths.step1_dir}/age_lookup"),
    spark.read.parquet(f"{paths.step1_dir}/occ_lookup"),
)
movies_clean = clean_movies(spark.read.parquet(f"{paths.step1_dir}/movies"))

print("Clean ratings:", ratings_clean.count())
print("Clean users  :", users_clean.count())
print("Clean movies :", movies_clean.count())

display(ratings_clean.limit(5))
display(users_clean.limit(5))
display(movies_clean.limit(5))

# COMMAND ----------

# Data quality checks before joining
quality_check = run_data_quality_checks(spark, ratings_clean, users_clean, movies_clean)
display(quality_check)

# COMMAND ----------

# Combine tables, save partitioned Parquet, register `movie_ratings` temp view, verify row counts
combined_df, row_check = combine_and_save(spark, ratings_clean, users_clean, movies_clean, paths)
display(row_check)
display(combined_df.limit(5))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Stage 3: Answering Business Questions (Spark SQL & Charts)

# COMMAND ----------

sql_results = run_business_queries(spark)

for query_name, result_df in sql_results.items():
    print(f"=== {query_name} ===")
    display(result_df)

# COMMAND ----------

# Generate and display all 4 charts (also saved at 200 DPI in charts/)
saved_charts = generate_all_charts(spark, paths.charts_dir, show=True)
print("Saved charts:", saved_charts)
