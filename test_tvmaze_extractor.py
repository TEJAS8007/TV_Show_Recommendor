from src.extractor import BaseExtractor, TVMazeExtractor
from src.logger import setup_logging, get_logger
from src import config

setup_logging()

logger = get_logger(__name__)


print("\nTASK 1: OBJECT CREATION")
print("-" * 50)

extractor = TVMazeExtractor()

print("Object:", type(extractor).__name__)
print("Source:", extractor.source_name)
print("Logger:", extractor.logger.name)


print("\nTASK 2: INHERITANCE")
print("-" * 50)

print(isinstance(extractor, BaseExtractor))
print(issubclass(TVMazeExtractor, BaseExtractor))

assert isinstance(extractor, BaseExtractor)
assert issubclass(TVMazeExtractor, BaseExtractor)


print("\nTASK 3: CONFIGURATION")
print("-" * 50)

for key, value in extractor.get_configuration().items():
    print(f"{key}: {value}")


print("\nTASK 4: PROPERTIES")
print("-" * 50)

print("Base URL:", extractor.base_url)
print("Timeout:", extractor.timeout)
print("Max pages:", extractor.max_pages)
print("Use cache:", extractor.use_cache)

assert extractor.base_url == config.API_BASE_URL
assert extractor.timeout == config.API_TIMEOUT
assert extractor.max_pages == config.MAX_PAGES
assert extractor.use_cache == config.USE_CACHE


print("\nTASK 5: PRIVATE ATTRIBUTES")
print("-" * 50)

try:
    print(extractor.__timeout)

except AttributeError as e:
    logger.info("Expected error: %s", e)

else:
    raise AssertionError("Expected AttributeError")


print("\nTASK 6: READ-ONLY PROPERTY")
print("-" * 50)

try:
    extractor.timeout = 100

except AttributeError as e:
    logger.info("Expected error: %s", e)

else:
    raise AssertionError("Property must be read-only")

print("Current timeout:", extractor.timeout)


print("\nTASK 7: METHOD OVERRIDING")
print("-" * 50)

data = extractor.extract()

print("Extracted data:", data)
print("Total records:", len(data))

assert isinstance(data, list)
assert len(data) == 0

logger.info("All TVMazeExtractor tests completed")