import logging

from src import config


def setup_logging():

    # Ensure required directories exist
    config.create_directories()

    # Read logging level from configuration
    log_level = getattr(logging, config.LOG_LEVEL)

    # Get the root logger
    root_logger = logging.getLogger()

    # Set minimum logging level
    root_logger.setLevel(log_level)

    # Remove existing handlers to prevent duplicates
    for handler in root_logger.handlers[:]:

        root_logger.removeHandler(handler)
        handler.close()

    # Define logging format
    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Create console handler
    console_handler = logging.StreamHandler()

    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)

    # Create file handler
    file_handler = logging.FileHandler(
        config.LOG_FILE,
        mode="a",
        encoding="utf-8"
    )

    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)

    # Attach handlers to root logger
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)


def get_logger(name):

    return logging.getLogger(name)