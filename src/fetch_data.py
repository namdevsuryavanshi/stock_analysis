"""
This module handles fetching data from the SmartAPI.
"""

import logging
from src.auth import SmartAPIHandler, APIDataError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_historical_data(api_handler: SmartAPIHandler, symbol: str, interval: str, from_date: str, to_date: str):
    """
    Fetches historical data using the SmartAPIHandler.

    Args:
        api_handler (SmartAPIHandler): An authenticated instance of the SmartAPIHandler.
        symbol (str): The stock symbol.
        interval (str): The data interval (e.g., 'ONE_MINUTE', 'ONE_DAY').
        from_date (str): The start date for the data (YYYY-MM-DD HH:MM).
        to_date (str): The end date for the data (YYYY-MM-DD HH:MM).

    Returns:
        HistoricalData: A data model containing the historical data, or None if an error occurs.
    """
    try:
        historical_data = api_handler.fetch_historical_data(symbol, interval, from_date, to_date)
        logger.info(f"Successfully fetched historical data for {symbol}.")
        return historical_data
    except APIDataError as e:
        logger.error(f"Error fetching historical data for {symbol}: {e}")
        return None
