from src.extractor import BaseExtractor
from src.logger import setup_logging, get_logger
from src.exceptions import ExtractionError


setup_logging()

logger = get_logger(__name__)


print("\nTASK 1: ABSTRACT CLASS")
print("-" * 50)

try:

    extractor = BaseExtractor("Test Source")

except TypeError as e:

    logger.info("Expected error: %s", e)


print("\nTASK 2: INCOMPLETE CHILD CLASS")
print("-" * 50)


class IncompleteExtractor(BaseExtractor):
    pass


try:

    extractor = IncompleteExtractor(
        "Incomplete Source"
    )

except TypeError as e:

    logger.info("Expected error: %s", e)

print("\nTASK 3: COMPLETE CHILD CLASS")
print("-" * 50)


class MockExtractor(BaseExtractor):

    def extract(self):

        self.log_start()

        data = [
            {"id": 1, "name": "Breaking Bad"},
            {"id": 2, "name": "Dark"},
            {"id": 3, "name": "Friends"}
        ]

        self.log_completion(len(data))

        return data


extractor = MockExtractor("Mock TVMaze API")

data = extractor.extract()

print("Extracted data:", data)

print("Total records:", len(data))


print("\nTASK 4: POLYMORPHISM")
print("-" * 50)


class MockAPIExtractor(BaseExtractor):

    def extract(self):

        self.log_start()

        data = [
            {"id": 101, "name": "API Show 1"},
            {"id": 102, "name": "API Show 2"}
        ]

        self.log_completion(len(data))

        return data


class MockCSVExtractor(BaseExtractor):

    def extract(self):

        self.log_start()

        data = [
            {"id": 201, "name": "CSV Show 1"},
            {"id": 202, "name": "CSV Show 2"},
            {"id": 203, "name": "CSV Show 3"}
        ]

        self.log_completion(len(data))

        return data


extractors = [
    MockAPIExtractor("API Source"),
    MockCSVExtractor("CSV Source")
]


all_data = []

for extractor in extractors:

    records = extractor.extract()

    all_data.extend(records)


print("Combined records:", all_data)

print("Total records:", len(all_data))


print("\nTASK 5: EXTRACTION FAILURE")
print("-" * 50)


class FailingExtractor(BaseExtractor):

    def extract(self):

        self.log_start()

        raise ExtractionError(
            "Unable to connect to data source"
        )


extractor = FailingExtractor("Failed API")


try:

    data = extractor.extract()

except ExtractionError:

    logger.exception("Extraction failed")


logger.info("BaseExtractor testing completed")