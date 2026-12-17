import requests

from unittest.mock import Mock, patch

from src import config
from src.extractor import TVMazeExtractor
from src.logger import setup_logging, get_logger


setup_logging()

logger = get_logger(__name__)


# Simulated clock

class FakeClock:

    def __init__(self):

        self.current_time = 0

    def monotonic(self):

        return self.current_time

    def sleep(self, seconds):

        self.current_time += seconds

    def advance(self, seconds):

        self.current_time += seconds


# TASK 1: REQUESTS WITHIN LIMIT

print("\nTASK 1: REQUESTS WITHIN LIMIT")
print("-" * 50)

clock = FakeClock()
extractor = TVMazeExtractor()

with patch(
    "src.extractor.time.monotonic",
    side_effect=clock.monotonic
):

    with patch(
        "src.extractor.time.sleep",
        side_effect=clock.sleep
    ) as mock_sleep:

        for i in range(config.RATE_LIMIT_CALLS):

            extractor._enforce_rate_limit()

        mock_sleep.assert_not_called()

        print("Requests allowed:", config.RATE_LIMIT_CALLS)
        print("Waiting time:", clock.current_time)

        assert clock.current_time == 0


# TASK 2: RATE LIMIT EXCEEDED

print("\nTASK 2: RATE LIMIT EXCEEDED")
print("-" * 50)

clock = FakeClock()
extractor = TVMazeExtractor()

with patch(
    "src.extractor.time.monotonic",
    side_effect=clock.monotonic
):

    with patch(
        "src.extractor.time.sleep",
        side_effect=clock.sleep
    ) as mock_sleep:

        for i in range(config.RATE_LIMIT_CALLS):

            extractor._enforce_rate_limit()

        # One additional request

        extractor._enforce_rate_limit()

        mock_sleep.assert_called_once_with(
            config.RATE_LIMIT_WINDOW
        )

        print("Waiting time:", clock.current_time)

        assert (
            clock.current_time
            == config.RATE_LIMIT_WINDOW
        )


# TASK 3: PARTIALLY ELAPSED WINDOW

print("\nTASK 3: PARTIALLY ELAPSED WINDOW")
print("-" * 50)

clock = FakeClock()
extractor = TVMazeExtractor()

with patch(
    "src.extractor.time.monotonic",
    side_effect=clock.monotonic
):

    with patch(
        "src.extractor.time.sleep",
        side_effect=clock.sleep
    ) as mock_sleep:

        for i in range(config.RATE_LIMIT_CALLS):

            extractor._enforce_rate_limit()

        clock.advance(7)

        extractor._enforce_rate_limit()

        mock_sleep.assert_called_once_with(3)

        print("Elapsed time: 7 seconds")
        print("Required waiting: 3 seconds")

        assert clock.current_time == 10


# TASK 4: EXPIRED TIMESTAMPS

print("\nTASK 4: EXPIRED TIMESTAMPS")
print("-" * 50)

clock = FakeClock()
extractor = TVMazeExtractor()

with patch(
    "src.extractor.time.monotonic",
    side_effect=clock.monotonic
):

    with patch(
        "src.extractor.time.sleep",
        side_effect=clock.sleep
    ) as mock_sleep:

        for i in range(config.RATE_LIMIT_CALLS):

            extractor._enforce_rate_limit()

        clock.advance(config.RATE_LIMIT_WINDOW)

        extractor._enforce_rate_limit()

        mock_sleep.assert_not_called()

        print("Expired timestamps removed")
        print("New request allowed without waiting")


# TASK 5: RATE LIMIT APPLIED TO RETRIES

print("\nTASK 5: RATE LIMIT APPLIED TO RETRIES")
print("-" * 50)

extractor = TVMazeExtractor()

response = Mock()

response.status_code = 200
response.headers = {}
response.json.return_value = {"id": 1}

with patch(
    "src.extractor.requests.get",
    side_effect=[
        requests.exceptions.Timeout(
            "Simulated timeout"
        ),
        response
    ]
) as mock_get:

    with patch(
        "src.extractor.time.sleep"
    ):

        with patch.object(
            extractor,
            "_enforce_rate_limit",
            wraps=extractor._enforce_rate_limit
        ) as mock_limiter:

            data = extractor._request("/shows/1")

            assert mock_get.call_count == 2

            assert mock_limiter.call_count == 2

            assert data["id"] == 1

            print("API attempts:", mock_get.call_count)

            print(
                "Rate limiter calls:",
                mock_limiter.call_count
            )


logger.info(
    "All rate limiter tests completed successfully"
)