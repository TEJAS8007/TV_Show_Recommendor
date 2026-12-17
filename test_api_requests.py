import requests

from unittest.mock import Mock, patch, call

from src.extractor import TVMazeExtractor
from src.exceptions import ExtractionError
from src.logger import setup_logging, get_logger


setup_logging()

logger = get_logger(__name__)

extractor = TVMazeExtractor()


def create_response(
    status_code,
    data=None,
    headers=None
):

    response = Mock()

    response.status_code = status_code
    response.headers = headers or {}

    response.json.return_value = data

    if status_code >= 400:

        response.raise_for_status.side_effect = (
            requests.exceptions.HTTPError(
                f"HTTP {status_code}",
                response=response
            )
        )

    return response


# TASK 1: LIVE API REQUEST

print("\nTASK 1: LIVE API REQUEST")
print("-" * 50)

show = extractor._request("/shows/1")

print("Show ID:", show["id"])
print("Show Name:", show["name"])

assert show["id"] == 1


# TASK 2: QUERY PARAMETERS

print("\nTASK 2: QUERY PARAMETERS")
print("-" * 50)

results = extractor._request(
    "/search/shows",
    params={"q": "Dark"}
)

print("Search results:", len(results))

assert isinstance(results, list)
assert len(results) > 0

print(
    "First result:",
    results[0]["show"]["name"]
)


# TASK 3: EXPONENTIAL BACKOFF

print("\nTASK 3: EXPONENTIAL BACKOFF")
print("-" * 50)

for attempt in range(3):

    delay = extractor._calculate_retry_delay(
        attempt
    )

    print(f"Retry {attempt + 1}: {delay} seconds")

    assert delay == 2 * (2 ** attempt)


# TASK 4: SIMULATED RETRY SUCCESS

print("\nTASK 4: SIMULATED RETRY SUCCESS")
print("-" * 50)

responses = [

    create_response(429),

    create_response(500),

    create_response(503),

    create_response(
        200,
        [{"id": 1, "name": "Test Show"}]
    )
]

with patch(
    "src.extractor.requests.get",
    side_effect=responses
) as mock_get:

    with patch(
        "src.extractor.time.sleep"
    ) as mock_sleep:

        data = extractor._request("/shows")

        print("Returned data:", data)
        print("Total attempts:", mock_get.call_count)

        assert mock_get.call_count == 4

        assert mock_sleep.call_args_list == [
            call(2),
            call(4),
            call(8)
        ]

        assert data[0]["id"] == 1


# TASK 5: RETRY-AFTER HEADER

print("\nTASK 5: RETRY-AFTER HEADER")
print("-" * 50)

responses = [

    create_response(
        429,
        headers={"Retry-After": "10"}
    ),

    create_response(200, {"id": 1})
]

with patch(
    "src.extractor.requests.get",
    side_effect=responses
):

    with patch(
        "src.extractor.time.sleep"
    ) as mock_sleep:

        data = extractor._request("/shows/1")

        mock_sleep.assert_called_once_with(10)

        print("Retry-After respected")
        print("Waiting time: 10 seconds")


# TASK 6: TIMEOUT RECOVERY

print("\nTASK 6: TIMEOUT RECOVERY")
print("-" * 50)

with patch(
    "src.extractor.requests.get",
    side_effect=[
        requests.exceptions.Timeout(
            "Simulated timeout"
        ),
        create_response(200, {"id": 1})
    ]
) as mock_get:

    with patch("src.extractor.time.sleep"):

        data = extractor._request("/shows/1")

        assert mock_get.call_count == 2
        assert data["id"] == 1

        print("Recovered after timeout")


# TASK 7: RETRY EXHAUSTION

print("\nTASK 7: RETRY EXHAUSTION")
print("-" * 50)

with patch(
    "src.extractor.requests.get",
    return_value=create_response(503)
) as mock_get:

    with patch(
        "src.extractor.time.sleep"
    ) as mock_sleep:

        try:

            extractor._request("/shows")

        except ExtractionError as e:

            logger.info(
                "Expected error: %s",
                e
            )

            assert mock_get.call_count == 4
            assert mock_sleep.call_count == 3

            assert isinstance(
                e.__cause__,
                requests.exceptions.HTTPError
            )

        else:

            raise AssertionError(
                "Expected ExtractionError"
            )


# TASK 8: NON-RETRYABLE ERROR

print("\nTASK 8: NON-RETRYABLE ERROR")
print("-" * 50)

with patch(
    "src.extractor.requests.get",
    return_value=create_response(404)
) as mock_get:

    with patch(
        "src.extractor.time.sleep"
    ) as mock_sleep:

        try:

            extractor._request("/invalid")

        except ExtractionError as e:

            logger.info(
                "Expected error: %s",
                e
            )

            assert mock_get.call_count == 1

            mock_sleep.assert_not_called()

        else:

            raise AssertionError(
                "Expected ExtractionError"
            )


# TASK 9: ALLOWED 404

print("\nTASK 9: ALLOWED 404")
print("-" * 50)

with patch(
    "src.extractor.requests.get",
    return_value=create_response(404)
) as mock_get:

    data = extractor._request(
        "/shows",
        params={"page": 999999},
        allow_not_found=True
    )

    assert data is None
    assert mock_get.call_count == 1

    print("404 handled without retry")


# TASK 10: INVALID JSON

print("\nTASK 10: INVALID JSON")
print("-" * 50)

response = create_response(200)

response.json.side_effect = ValueError(
    "Invalid JSON"
)

with patch(
    "src.extractor.requests.get",
    return_value=response
) as mock_get:

    try:

        extractor._request("/shows")

    except ExtractionError as e:

        logger.info(
            "Expected error: %s",
            e
        )

        assert mock_get.call_count == 1

    else:

        raise AssertionError(
            "Expected ExtractionError"
        )


# TASK 11: COMPLETE EXTRACTION

print("\nTASK 11: COMPLETE EXTRACTION")
print("-" * 50)

shows = extractor.extract()

print("Total shows extracted:", len(shows))

assert isinstance(shows, list)
assert len(shows) > 0

for show in shows[:5]:

    print(
        show["id"],
        show["name"]
    )


logger.info(
    "All API request tests completed successfully"
)