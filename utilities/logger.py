
import logging
import os

# Create a logs folder if it does not exist
os.makedirs("logs", exist_ok=True)

# Configure application logging
logging.basicConfig(
    filename="logs/recruitment_system.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_info(message):
    logging.info(message)


def log_error(message):
    logging.error(message)


def log_warning(message):
    logging.warning(message)
