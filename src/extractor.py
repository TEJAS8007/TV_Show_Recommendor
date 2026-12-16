from abc import ABC, abstractmethod
from src.logger import get_logger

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