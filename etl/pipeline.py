
"""
ETL Pipeline Orchestrator — CSV + Live API data.

Flow:
Extract → Combine → Transform → Validate → Load
"""

import time
import pandas as pd

from config.logging_config import setup_logger
from etl.extractor import extract_all
from etl.live_job_extractor import fetch_live_jobs
from etl.transformer import transform
from etl.validators import validate_records
from etl.loader import load_to_database

logger = setup_logger("etl.pipeline")


def run_pipeline(data_dir=None) -> dict:

    start_time = time.time()

    logger.info("=" * 70)
    logger.info("TECH TALENT INTELLIGENCE PLATFORM — ETL PIPELINE")
    logger.info("=" * 70)

    # STEP 1: Extract CSV data
    logger.info("[1/5] Extracting CSV data...")

    csv_df = extract_all(data_dir)
    csv_count = len(csv_df)

    logger.info("CSV jobs extracted: %d", csv_count)

    # STEP 2: Extract live API data
    logger.info("[2/5] Extracting live Himalayas jobs...")

    try:
        live_df = fetch_live_jobs(limit=20)
        live_count = len(live_df)

        logger.info("Live jobs extracted: %d", live_count)

    except Exception as e:
        logger.exception("Live API extraction failed: %s", e)
        live_df = pd.DataFrame()
        live_count = 0

    # STEP 3: Combine both datasets
    logger.info("[3/5] Combining datasets...")

    raw_df = pd.concat(
        [csv_df, live_df],
        ignore_index=True,
        sort=False
    )

    logger.info("Total extracted jobs: %d", len(raw_df))

    # STEP 4: Transform and validate
    logger.info("[4/5] Transforming and validating...")

    transformed_df = transform(raw_df)

    valid_records = validate_records(transformed_df)

    logger.info("Valid records: %d", len(valid_records))

    # STEP 5: Load into PostgreSQL
    logger.info("[5/5] Loading into PostgreSQL...")

    load_stats = load_to_database(valid_records)

    duration = time.time() - start_time

    summary = {
        "csv_jobs": csv_count,
        "live_api_jobs": live_count,
        "total_extracted": len(raw_df),
        "after_transform": len(transformed_df),
        "valid_records": len(valid_records),
        "loaded": load_stats,
        "duration_seconds": round(duration, 2),
    }

    logger.info("ETL PIPELINE COMPLETED")
    logger.info("Summary: %s", summary)

    return summary
