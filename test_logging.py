from src.logger import setup_logging, get_logger
from src.exceptions import (
    ExtractionError,
    DataValidationError
)


# Initialise logging
setup_logging()

# Create module logger
logger = get_logger(__name__)


# TASK 1: Test all logging levels

logger.debug("Debug message")
logger.info("Pipeline started")
logger.warning("API rate limit approaching")
logger.error("Failed to extract show data")
logger.critical("Simulated critical pipeline failure")


# TASK 2: Log extraction activity

logger.info("Starting TVMaze extraction")

page_number = 0
records_count = 240

logger.info(
    "Page %s extracted successfully. Records: %s",
    page_number,
    records_count
)


# TASK 3: Log a custom exception

try:

    raise ExtractionError(
        "TVMaze API unavailable"
    )

except ExtractionError as e:

    logger.error("Extraction failed: %s", e)


# TASK 4: Log exception with traceback

try:

    rating = 15

    if not 0 <= rating <= 10:

        raise DataValidationError(
            f"Invalid rating: {rating}"
        )

except DataValidationError:

    logger.exception("Show validation failed")


# TASK 5: Completion message

logger.info("Logging demonstration completed")