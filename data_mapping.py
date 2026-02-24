import pandas as pd
import logging
import sys

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

#Maps rows from reference file based on values in raw file.
def map_data(raw_file,
             reference_file,
             raw_column="lookup_key",
             lookup_column="lookup_key",
             output_file="mapped_output.csv"):

    logger.info("Mapping Process Started")
    try:
        # Load Files
        raw_df = pd.read_csv(raw_file)
        reference_df = pd.read_excel(reference_file)

        logger.info(f"Raw file loaded with {len(raw_df)} rows")
        logger.info(f"Reference file loaded with {len(reference_df)} rows")

        
        # Validate Columns
        if raw_column not in raw_df.columns:
            raise ValueError(f"Missing column '{raw_column}' in raw file")

        if lookup_column not in reference_df.columns:
            raise ValueError(f"Missing column '{lookup_column}' in reference file")

        # Clean Raw Column
        raw_df = raw_df.dropna(subset=[raw_column])
        raw_df[raw_column] = (
            raw_df[raw_column]
            .astype(str)
            .str.replace(".0", "", regex=False)
            .str.strip()
        )

        # Clean Reference Column
        reference_df[lookup_column] = (
            reference_df[lookup_column]
            .astype(str)
            .str.replace(".0", "", regex=False)
            .str.strip()
        )

        # Extract Unique Keys
        unique_keys = raw_df[raw_column].unique()
        logger.info(f"Unique lookup keys in raw data: {len(unique_keys)}")

        # Filter Matching Rows       
        mapped_df = reference_df[
            reference_df[lookup_column].isin(unique_keys)
        ].drop_duplicates()

        logger.info(f"Matching rows found: {len(mapped_df)}")

        # Save Output
        mapped_df.to_csv(output_file, index=False)
        logger.info("Mapping process completed successfully")
        return mapped_df

    except Exception as e:
        logger.error(f"Process failed: {str(e)}")
        raise

#run pipeline
if __name__ == "__main__":
    try:
        map_data(
            raw_file="raw_data.csv",
            reference_file="reference_data.xlsx"
        )
        print("Mapping completed successfully.")
    except Exception:
        print("Error occurred.")
        sys.exit(1)