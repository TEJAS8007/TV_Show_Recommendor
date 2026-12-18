import time
import math
import requests

from abc import ABC, abstractmethod
from collections import deque
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from src.logger import get_logger
from src.exceptions import ExtractionError
from src import config


# Abstract Base Extractor

class BaseExtractor(ABC):

    def __init__(self, source_name):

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

    def log_completion(self, records_count):

        self.logger.info(
            "Extraction completed from %s. Records: %s",
            self.source_name,
            records_count
        )


# TVMaze Extractor Class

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
        self.__request_timestamps = deque()

        self.__top_n_shows = config.TOP_N_SHOWS
        self.__use_cache = config.USE_CACHE

        self.logger.info(
            "TVMazeExtractor initialized successfully"
        )

    # Read-only properties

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

    # Return extractor configuration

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

    # Calculate exponential backoff and Retry-After delay

    def _calculate_retry_delay(
        self,
        attempt,
        retry_after=None
    ):

        delay = self.__retry_delay * (2 ** attempt)

        if retry_after is not None:

            try:

                server_delay = float(retry_after)

            except (ValueError, TypeError):

                try:

                    retry_date = parsedate_to_datetime(
                        retry_after
                    )

                    if retry_date.tzinfo is None:

                        retry_date = retry_date.replace(
                            tzinfo=timezone.utc
                        )

                    server_delay = (
                        retry_date -
                        datetime.now(timezone.utc)
                    ).total_seconds()

                except (
                    ValueError,
                    TypeError,
                    OverflowError
                ):

                    server_delay = 0

            if math.isfinite(server_delay):

                delay = max(delay, server_delay)

        return delay

    # Enforce API rate limit using a sliding window

    def _enforce_rate_limit(self):

        while True:

            current_time = time.monotonic()

            # Remove expired request timestamps

            while (
                self.__request_timestamps
                and current_time - self.__request_timestamps[0]
                >= self.__rate_limit_window
            ):

                self.__request_timestamps.popleft()

            # Check if another request is allowed

            if (
                len(self.__request_timestamps)
                < self.__rate_limit_calls
            ):

                self.__request_timestamps.append(
                    current_time
                )

                return

            # Calculate required waiting time

            oldest_request = self.__request_timestamps[0]

            wait_time = (
                self.__rate_limit_window
                - (current_time - oldest_request)
            )

            self.logger.warning(
                "Rate limit reached. Waiting %.2f seconds",
                wait_time
            )

            time.sleep(wait_time)

    # Reusable API request method

    def _request(
        self,
        endpoint,
        params=None,
        allow_not_found=False
    ):

        url = (
            f"{self.__base_url}/"
            f"{endpoint.lstrip('/')}"
        )

        total_attempts = self.__max_retries + 1

        retryable_status_codes = {
            429, 500, 502, 503, 504
        }

        for attempt in range(total_attempts):

            self.logger.info(
                "GET %s | Attempt %s/%s",
                url,
                attempt + 1,
                total_attempts
            )

            retry_after = None

            try:

                # Enforce rate limit before every API attempt

                self._enforce_rate_limit()

                response = requests.get(
                    url,
                    params=params,
                    timeout=self.__timeout
                )

            except (
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError
            ) as e:

                failure = e

            except requests.exceptions.RequestException as e:

                raise ExtractionError(
                    f"Request failed for {url}"
                ) from e

            else:

                status = response.status_code

                # Handle an explicitly allowed 404

                if status == 404 and allow_not_found:

                    self.logger.info(
                        "Resource not found: %s",
                        url
                    )

                    return None

                # Handle retryable HTTP errors

                if status in retryable_status_codes:

                    retry_after = response.headers.get(
                        "Retry-After"
                    )

                    failure = requests.exceptions.HTTPError(
                        f"HTTP {status}",
                        response=response
                    )

                else:

                    # Handle non-retryable HTTP errors

                    try:

                        response.raise_for_status()

                    except requests.exceptions.HTTPError as e:

                        raise ExtractionError(
                            f"HTTP {status} for {url}"
                        ) from e

                    # Convert JSON response into Python data

                    try:

                        data = response.json()

                    except ValueError as e:

                        raise ExtractionError(
                            f"Invalid JSON received from {url}"
                        ) from e

                    self.logger.info(
                        "Request successful: %s",
                        url
                    )

                    return data

            # Stop if all attempts are exhausted

            if attempt == total_attempts - 1:

                self.logger.error(
                    "All attempts failed for %s",
                    url
                )

                raise ExtractionError(
                    f"Request failed after "
                    f"{total_attempts} attempts: {url}"
                ) from failure

            # Calculate waiting time before retry

            delay = self._calculate_retry_delay(
                attempt,
                retry_after
            )

            self.logger.warning(
                "Request failed: %s | Retrying in %s seconds",
                failure,
                delay
            )

            time.sleep(delay)

    # Extract shows from TVMaze API
    # Extract shows using pagination and deduplication
    def extract(self):
        self.log_start()

        unique_shows = {}
        total_records = 0
        duplicate_records = 0

        for page in range(self.__max_pages):
            self.logger.info("Extracting page %s", page)

            data = self._request(
                "/shows",
                params={"page": page},
                allow_not_found=True
            )

            # HTTP 404 indicates end of pagination
            if data is None:
                self.logger.info("End of pagination at page %s", page)
                break

            # Validate API response
            if not isinstance(data, list):
                raise ExtractionError(f"Expected a list on page {page}")

            total_records += len(data)

            # Deduplicate using show ID
            for show in data:
                if (
                    not isinstance(show, dict)
                    or type(show.get("id")) is not int
                ):
                    raise ExtractionError(f"Invalid show record on page {page}")

                show_id = show["id"]

                if show_id in unique_shows:
                    duplicate_records += 1

                unique_shows[show_id] = show

            self.logger.info("Page %s extracted. Records: %s", page, len(data))

        final_shows = list(unique_shows.values())

        self.logger.info("Total extracted records: %s", total_records)
        self.logger.info("Duplicate records removed: %s", duplicate_records)

        self.log_completion(len(final_shows))

        return final_shows
