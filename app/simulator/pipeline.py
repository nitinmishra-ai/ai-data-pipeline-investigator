import logging

from pathlib import Path

import pandas as pd 
# Its responsibility is to execute the entire ETL workflow.
#1. Imports
#2. Logging configuration
#3. Extraction
#4. Transformation
#5. Validation and loading
#6. Pipeline orchestration

Path("app/logs").mkdir(parents=True, exist_ok = True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("app/logs/pipeline.log"),
        logging.StreamHandler()
    ],
    force= True
)

logger = logging.getLogger("sales_pipeline")

def extract_data():
    logger.info("EXTRACTION_STARTED")

    file_path = Path("data/orders.csv")

    if not file_path.exists():
        raise FileNotFoundError(f"Source file not found: {file_path}")

    df = pd.read_csv(file_path)

    logger.info(
        "EXTRACTION_COMPLETED | records=%s",
        len(df)
    )

    return df

def transform_data(df):
    logger.info("TRANSFORMATION_STARTED")

    df = df.copy()

    df["total_sales"] = df["price"] *df["quantity"]

    logger.info(
        "TRANSFORMATION_COMPLETED | records =%s",
        len(df)
    )
    return df

def validate_data(df):
    logger.info("VALIDATION_STARTED")

    required_columns = [
        "order_id",
        "customer",
        "product",
        "price",
        "quantity",
        "total_sales"
    ]

    missing_columns = [
        column 
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.isnull().any().any():
        raise ValueError("Data contains missing values")

    if (df["price"]< 0).any():
        raise ValueError("Negative prices detected")

    if (df["quantity"]<= 0).any():
        raise ValueError("Invalid quantities detected")

    logger.info("VALIDATION_COMPLETED")

    return True

def load_data(df):
    logger.info("LOADING_STARTED")

    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "processed_orders.csv"

    df.to_csv(output_file, index=False)

    logger.info(
        "LOADING_COMPLETED | file=%s | records=%s",
        output_file,
        len(df)
    )

    return output_file

def run_pipeline():
    logger.info("PIPELINE_STARTED")

    try:
        # extract
        df = extract_data()

        #transform

        transformed_df = transform_data(df)

        # validate
        validate_data(transformed_df)

        # load

        output_file = load_data(transformed_df)

        logger.info("PIPELINE_COMPLETED_SUCCESSFULLY")

        return{
            "status": "sucess",
            "records_processed": len(transformed_df),
            "output_file": str(output_file)
        }
    except Exception:
        logger.exception("PIPELINE_FAILED")

        return{
            "status": "failed",
            "records_processed": 0,
            "error": "Pipeline execution failed. Check logs."
        }

if __name__ =="__main__":
    result = run_pipeline()

    print("\n Pipeline Result:")
    print(result)