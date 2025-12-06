import datetime
import logging
import os

class LogGen:

    @staticmethod
    def loggen():
        # Create logs folder if not exists
        # Get project root path (one level up from this file)
        root_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        log_path = os.path.join(root_path, "logs")
        if not os.path.exists(log_path):
            os.makedirs(log_path)

        current_time = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')

        log_file = os.path.join(log_path, f"automation_{current_time}.log")

        logger = logging.getLogger("nopCommerceLogger")
        logger.setLevel(logging.INFO)

        # Avoid duplicate log handlers
        if not logger.handlers:
            file_handler = logging.FileHandler(log_file)
            formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s',
                                          datefmt='%Y-%m-%d %H:%M:%S')
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

        return logger
