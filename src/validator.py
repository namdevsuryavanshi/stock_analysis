"""
This module handles data validation.
"""

import logging
from src.db_handler import DBHandler
from datetime import date, timedelta

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_data_completeness(db_handler: DBHandler, token: str, start_date: date, end_date: date) -> bool:
    """
    Validates the completeness of data for a given token and date range.

    Args:
        db_handler (DBHandler): An instance of the DBHandler.
        token (str): The stock token.
        start_date (date): The start date of the validation period.
        end_date (date): The end date of the validation period.

    Returns:
        bool: True if the data is complete, False otherwise.
    """
    logger.info(f"Validating data completeness for token {token} from {start_date} to {end_date}.")
    
    # This is a placeholder for the actual validation logic.
    # You would typically query the database for the dates present for the given token
    # and compare them against the expected dates in the range.
    
    current_date = start_date
    while current_date <= end_date:
        # Assuming weekends are not trading days
        if current_date.weekday() < 5: # Monday is 0 and Sunday is 6
            if not db_handler.data_exists(token, current_date.strftime("%Y-%m-%d")):
                logger.warning(f"Missing data for token {token} on date {current_date}.")
                return False
        current_date += timedelta(days=1)
        
    logger.info(f"Data for token {token} is complete from {start_date} to {end_date}.")
    return True
