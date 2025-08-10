"""
This module handles the interaction with the PostgreSQL database.
"""

import psycopg2
import logging
import pandas as pd

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DBHandler:
    """
    A handler for all database operations.
    """

    def __init__(self, db_params: dict):
        """
        Initializes the DBHandler.

        Args:
            db_params (dict): A dictionary containing the database connection parameters
                              (e.g., dbname, user, password, host, port).
        """
        self.db_params = db_params
        self.connection = None
        self.cursor = None
        self.logger = logging.getLogger(__name__)

    def connect(self):
        """
        Connects to the PostgreSQL database.
        """
        try:
            self.connection = psycopg2.connect(**self.db_params)
            self.cursor = self.connection.cursor()
            self.logger.info("Successfully connected to the database.")
        except psycopg2.Error as e:
            self.logger.error(f"Error connecting to the database: {e}")
            raise

    def disconnect(self):
        """
        Disconnects from the PostgreSQL database.
        """
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
            self.logger.info("Successfully disconnected from the database.")

    def past_data_summary(self):
        """
        Retrieves summary information about the previously stored stock data.

        Returns:
            tuple: A tuple containing:
                - max_date (datetime.date or None): The latest date for which data is available.
                - row_count (int): The total number of rows in the stocks_data table.
                - unique_token_count (int): The number of unique company tokens.
                Returns (None, 0, 0) if an error occurs or no data is found.
        """
        query = "SELECT MAX(date), COUNT(*), COUNT(DISTINCT company_token) FROM stocks_data;"
        try:
            self.cursor.execute(query)
            result = self.cursor.fetchone()
            if result:
                max_date, row_count, unique_token_count = result
                return (max_date, row_count, unique_token_count)
            else:
                return (None, 0, 0) # Should not happen with COUNT(*), but as a safeguard
        except psycopg2.Error as e:
            self.logger.error(f"Error fetching previous data info: {e}")
            return (None, 0, 0)
