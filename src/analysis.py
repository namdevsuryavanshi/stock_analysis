"""
This module handles stock data analysis.
"""

import logging
import pandas as pd

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def perform_analysis(data: pd.DataFrame) -> pd.DataFrame:
    """
    Performs data analysis on the given DataFrame.

    Args:
        data (pd.DataFrame): A DataFrame containing historical stock data.

    Returns:
        pd.DataFrame: The DataFrame with analysis results.
    """
    logger.info("Performing data analysis.")

    # Example analysis: Calculate a 20-day moving average
    if not data.empty and 'close' in data.columns:
        data['moving_average_20'] = data['close'].rolling(window=20).mean()
        logger.info("Calculated 20-day moving average.")
    else:
        logger.warning("DataFrame is empty or does not contain a 'close' column. Skipping analysis.")

    return data
