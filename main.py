"""
This is the main entry point of the application.
"""

import os
import logging
from src.auth import SmartAPIHandler, AuthenticationError, APIDataError
from src.db_handler import DBHandler
from src.fetch_data import fetch_historical_data
from src.utils import setup_logging
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get the logger
logger = logging.getLogger(__name__)

def main():
    """
    Main function to demonstrate the usage of SmartAPIHandler.
    """
    # Setup logging
    setup_logging()

    # Load credentials from environment variables
    api_key = os.getenv("SMARTAPI_API_KEY")
    username = os.getenv("SMARTAPI_USERNAME")
    password = os.getenv("SMARTAPI_PASSWORD")
    totp_token = os.getenv("SMARTAPI_TOTP_TOKEN")

    if not all([api_key, username, password, totp_token]):
        logger.error("Missing required environment variables. Please set SMARTAPI_API_KEY, SMARTAPI_USERNAME, SMARTAPI_PASSWORD, and SMARTAPI_TOTP_TOKEN.")
        return

    # Database connection parameters (replace with your actual credentials)
    db_params = {
        "dbname": "stock_data",
        "user": os.getenv("POSTGRES_USERNAME"),
        "password": os.getenv("POSTGRES_PASSWORD"),
        "host": "localhost",
        "port": "5432"
    }

    # Initialize handlers
    api_handler = SmartAPIHandler(api_key, username, password, totp_token)
    db_handler = DBHandler(db_params)

    try:
        # Connect to the database
        db_handler.connect()

        # Authenticate
        auth_token = api_handler.authenticate()
        logger.info(f"Authentication successful. Token: {auth_token}")

        # Fetch user profile
        # user_profile = api_handler.fetch_user_profile()
        # logger.info(f"User Profile: {user_profile}")

        # Fetch historical data
        symbol = "SBIN-EQ"
        from_date = "2023-01-01 09:15"
        to_date = "2023-01-31 15:30"

        # if not db_handler.data_exists(symbol, to_date):
        #     historical_data = fetch_historical_data(
        #         api_handler=api_handler,
        #         symbol=symbol,
        #         interval="ONE_DAY",
        #         from_date=from_date,
        #         to_date=to_date
        #     )
        #     if historical_data:
        #         logger.info(f"Historical Data: {historical_data}")
        #         # Here you would typically save the data to the database
        # else:
        #     logger.info(f"Data for {symbol} up to {to_date} already exists in the database.")

    except AuthenticationError as e:
        logger.error(f"Authentication failed: {e}")
    except APIDataError as e:
        logger.error(f"API data error: {e}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
    finally:
        # Logout and disconnect
        api_handler.logout()
        db_handler.disconnect()

if __name__ == "__main__":
    main()
