import logging

from src import config
from src.logger import setup_logging, get_logger


logger = get_logger(__name__)


def main():

    try:

        # Validate configuration
        config.validate_config()

        # Create directories
        config.create_directories()

        # Initialise logging
        setup_logging()

        logger.info("=" * 50)
        logger.info("TV SHOW RECOMMENDER PIPELINE")
        logger.info("=" * 50)

        logger.info("Pipeline started")

        # API configuration
        logger.info(
            "API Base URL: %s",
            config.API_BASE_URL
        )

        logger.info(
            "API Timeout: %s",
            config.API_TIMEOUT
        )

        logger.info(
            "Maximum Pages: %s",
            config.MAX_PAGES
        )

        logger.info(
            "Maximum Retries: %s",
            config.MAX_RETRIES
        )

        logger.info(
            "Retry Delay: %s",
            config.RETRY_DELAY
        )

        logger.info(
            "Rate Limit Calls: %s",
            config.RATE_LIMIT_CALLS
        )

        logger.info(
            "Rate Limit Window: %s",
            config.RATE_LIMIT_WINDOW
        )

        logger.info(
            "Top N Shows: %s",
            config.TOP_N_SHOWS
        )

        logger.info(
            "Use Cache: %s",
            config.USE_CACHE
        )

        logger.info(
            "Log Level: %s",
            config.LOG_LEVEL
        )

        # Directory configuration
        logger.debug(
            "Base Directory: %s",
            config.BASE_DIR
        )

        logger.debug(
            "Raw Directory: %s",
            config.RAW_DIR
        )

        logger.debug(
            "Processed Directory: %s",
            config.PROCESSED_DIR
        )

        logger.debug(
            "Reports Directory: %s",
            config.REPORTS_DIR
        )

        logger.debug(
            "Log Directory: %s",
            config.LOG_DIR
        )

        # File configuration
        logger.debug(
            "Shows File: %s",
            config.SHOWS_FILE
        )

        logger.debug(
            "Episodes File: %s",
            config.EPISODES_FILE
        )

        logger.debug(
            "Cast File: %s",
            config.CAST_FILE
        )

        logger.info(
            "Log File: %s",
            config.LOG_FILE
        )

        logger.info(
            "Configuration validation successful"
        )

        logger.info(
            "Pipeline initialisation completed"
        )

        return 0

    except Exception:

        # Fallback if logging setup failed
        if not logging.getLogger().handlers:

            logging.basicConfig(
                level=logging.ERROR
            )

        logger.exception(
            "Pipeline initialisation failed"
        )

        return 1


if __name__ == "__main__":

    raise SystemExit(main())