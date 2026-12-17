from abc import ABC, abstractmethod
from src.logger import get_logger
from src import config

class BaseExtractor(ABC):

    def __init__(self,source_name):
        super().__init__()
        self.source_name = source_name

        self.logger = get_logger(
            self.__class__.__name__
        )

    @abstractmethod
    def extract(self):
        pass

    def log_start(self):
        self.logger.info(
            "Starting extraction from %s",
            self.source_name
        )    

    def log_completion(self,records_count):
        self.logger.info(
            "Extraction completed from %s. Records: %s",
            self.source_name,
            records_count
        )    

# TV Maze extractor class 

class TVMazeExtractor(BaseExtractor):

    def __init__(self):

        super().__init__("TVMaze API")

        config.validate_config()

        self.__base_url = config.API_BASE_URL
        self.__timeout = config.API_TIMEOUT
        self.__max_pages = config.MAX_PAGES

        self.__max_retries = config.MAX_RETRIES
        self.__retry_delay = config.RETRY_DELAY

        self.__rate_limit_calls = config.RATE_LIMIT_CALLS
        self.__rate_limit_window = config.RATE_LIMIT_WINDOW

        self.__top_n_shows = config.TOP_N_SHOWS
        self.__use_cache = config.USE_CACHE

        self.logger.info(
            "TVMazeExtractor initialized successfully"
        )

    @property
    def base_url(self):
        return self.__base_url

    @property
    def timeout(self):
        return self.__timeout

    @property
    def max_pages(self):
        return self.__max_pages

    @property
    def use_cache(self):
        return self.__use_cache

    def get_configuration(self):

        return {
            "base_url": self.__base_url,
            "timeout": self.__timeout,
            "max_pages": self.__max_pages,
            "max_retries": self.__max_retries,
            "retry_delay": self.__retry_delay,
            "rate_limit_calls": self.__rate_limit_calls,
            "rate_limit_window": self.__rate_limit_window,
            "top_n_shows": self.__top_n_shows,
            "use_cache": self.__use_cache
        }

    def extract(self):

        self.log_start()

        self.logger.info(
            "Extraction engine is under development"
        )

        data = []

        self.log_completion(len(data))

        return data