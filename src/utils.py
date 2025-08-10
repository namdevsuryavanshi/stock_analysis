"""
This module contains utility functions.
"""

import logging

def setup_logging(level=logging.INFO):
    """
    Sets up the logging configuration for the application.

    Args:
        level (int): The logging level.
    """
    logging.basicConfig(
        filename='app.log',
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
