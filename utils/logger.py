import logging
import os
from datetime import datetime

class ActivityLogger:
    """Handles logging of application events to both a file and a UI callback."""
    def __init__(self, log_file="organizer_activity.log"):
        self.log_file = log_file
        self.ui_callback = None
        
        # Setup standard logging configuration
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[
                logging.FileHandler(self.log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )

    def set_ui_callback(self, callback):
        """Registers a callback function to send log text to the UI in real time."""
        self.ui_callback = callback

    def log(self, message, level="INFO"):
        """Logs a message and dispatches it to the active UI terminal frame."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        formatted_message = f"[{timestamp}] [{level}] {message}"
        
        if level == "INFO":
            logging.info(message)
        elif level == "WARNING":
            logging.warning(message)
        elif level == "ERROR":
            logging.error(message)

        if self.ui_callback:
            self.ui_callback(formatted_message)

# Global singleton instance for app-wide usage
logger = ActivityLogger()