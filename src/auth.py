"""
This module provides a client for interacting with the SmartAPI.
"""

import pyotp
from SmartApi import SmartConnect
import sys
import os
from dataclasses import dataclass
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AuthenticationError(Exception):
    """Custom exception for authentication failures."""
    pass

class APIDataError(Exception):
    """Custom exception for API data fetching errors."""
    pass

@dataclass
class UserProfile:
    """Data model for user profile information."""
    username: str
    email: str
    # Add other relevant user profile fields here

@dataclass
class HistoricalData:
    """Data model for historical data."""
    symbol: str
    data: list
    # Add other relevant historical data fields here

class SmartAPIHandler:
    """
    A handler for interacting with the SmartAPI, including authentication and data fetching.
    """

    def __init__(self, api_key: str, username: str, password: str, totp_secret: str):
        """
        Initializes the SmartAPIHandler.

        Args:
            api_key (str): The API key for the SmartAPI.
            username (str): The user's username.
            password (str): The user's password.
            totp_secret (str): The TOTP secret for two-factor authentication.
        """
        self.api_key = api_key
        self.username = username
        self.password = password
        self.totp_secret = totp_secret
        self.smart_api = self._initialize_session()
        self.logger = logging.getLogger(__name__)
        self.auth_token = None
        self.refresh_token = None

    def _initialize_session(self) -> SmartConnect:
        """
        Initializes the SmartConnect session.

        Returns:
            SmartConnect: An instance of the SmartConnect class.
        """
        return SmartConnect(self.api_key)

    def generate_totp(self):
        """Generates a TOTP token."""
        return pyotp.TOTP(self.totp_secret).now()

    def authenticate(self):
        """
        Authenticates the user with the SmartAPI.
        """
        totp = self.generate_totp()
        try:
            data = self.smart_api.generateSession(self.username, self.password, totp)
            if data['status'] == False:
                self.logger.error(data)
                return False
            self.auth_token = data['data']['jwtToken']
            self.refresh_token = data['data']['refreshToken']
            return self.auth_token
        except Exception as e:
            self.logger.error(f"Error during authentication: {e}")
            return False

    def fetch_user_profile(self) -> UserProfile:
        """
        Fetches the user profile from the SmartAPI.

        Returns:
            UserProfile: A data model containing the user profile information.

        Raises:
            APIDataError: If fetching the user profile fails.
        """
        try:
            # This is a placeholder for the actual API call
            # Replace with the correct method to fetch user profile
            profile_data = {"username": self.username, "email": "user@example.com"}
            return UserProfile(**profile_data)
        except Exception as e:
            self.logger.error(f"An error occurred while fetching user profile: {e}")
            raise APIDataError(f"An error occurred while fetching user profile: {e}") from e

    def fetch_historical_data(self, symbol: str, interval: str, from_date: str, to_date: str) -> HistoricalData:
        """
        Fetches historical data for a given symbol.

        Args:
            symbol (str): The stock symbol.
            interval (str): The data interval (e.g., 'ONE_MINUTE', 'ONE_DAY').
            from_date (str): The start date for the data (YYYY-MM-DD HH:MM).
            to_date (str): The end date for the data (YYYY-MM-DD HH:MM).

        Returns:
            HistoricalData: A data model containing the historical data.

        Raises:
            APIDataError: If fetching historical data fails.
        """
        try:
            # This is a placeholder for the actual API call
            # Replace with the correct method to fetch historical data
            # For now, using the placeholder from fetch_data.py
            historical_data = self.authenticate().fetch_historical_data(symbol, interval, from_date, to_date)
            print("Successfully fetched data for namdev")
            self.logger.info(f"Successfully fetched historical data for {symbol}.")
            return HistoricalData(**historical_data)
        except Exception as e:
            self.logger.error(f"Error fetching historical data for {symbol}: {e}")
            raise APIDataError(f"An error occurred while fetching historical data: {e}") from e

    def logout(self) -> None:
        """
        Terminates the user's session.
        """
        try:
            if self.smart_api.terminateSession(self.username):
                self.logger.info("Session terminated successfully.")
        except Exception as e:
            self.logger.error(f"An error occurred during logout: {e}")
