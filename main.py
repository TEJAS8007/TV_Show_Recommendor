
from src import config


def main():

    config.validate_config()

    config.create_directories()

    print("=" * 50)
    print("PROJECT CONFIGURATION")
    print("=" * 50)

    print("API Base URL:", config.API_BASE_URL)
    print("API Timeout:", config.API_TIMEOUT)

    print("Maximum Pages:", config.MAX_PAGES)
    print("Maximum Retries:", config.MAX_RETRIES)
    print("Retry Delay:", config.RETRY_DELAY)

    print("Rate Limit Calls:", config.RATE_LIMIT_CALLS)
    print("Rate Limit Window:", config.RATE_LIMIT_WINDOW)

    print("Top N Shows:", config.TOP_N_SHOWS)
    print("Use Cache:", config.USE_CACHE)
    print("Log Level:", config.LOG_LEVEL)

    print("\nDIRECTORY CONFIGURATION")

    print("Base Directory:", config.BASE_DIR)
    print("Raw Directory:", config.RAW_DIR)
    print("Processed Directory:", config.PROCESSED_DIR)
    print("Reports Directory:", config.REPORTS_DIR)
    print("Log Directory:", config.LOG_DIR)

    print("\nFILE CONFIGURATION")

    print("Shows File:", config.SHOWS_FILE)
    print("Episodes File:", config.EPISODES_FILE)
    print("Cast File:", config.CAST_FILE)
    print("Log File:", config.LOG_FILE)

    print("\nConfiguration validation successful")


if __name__ == "__main__":

    main()
