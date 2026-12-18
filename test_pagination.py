from unittest.mock import patch

from src.extractor import TVMazeExtractor
from src.exceptions import ExtractionError
from src.logger import setup_logging, get_logger


setup_logging()
logger = get_logger(__name__)


# TASK 1: MULTIPLE PAGE EXTRACTION

print("\nTASK 1: MULTIPLE PAGE EXTRACTION")
print("-" * 50)

with patch("src.extractor.config.MAX_PAGES", 3):

    extractor = TVMazeExtractor()

    with patch.object(
        extractor,
        "_request",
        side_effect=[
            [{"id": 1}, {"id": 2}],
            [{"id": 3}, {"id": 4}],
            [{"id": 5}]
        ]
    ) as mock_request:

        data = extractor.extract()

        assert len(data) == 5
        assert mock_request.call_count == 3

        print("Total records:", len(data))
        print("Pages extracted:", mock_request.call_count)


# TASK 2: MAXIMUM PAGE LIMIT

print("\nTASK 2: MAXIMUM PAGE LIMIT")
print("-" * 50)

with patch("src.extractor.config.MAX_PAGES", 2):

    extractor = TVMazeExtractor()

    with patch.object(
        extractor,
        "_request",
        side_effect=[
            [{"id": 1}],
            [{"id": 2}],
            [{"id": 3}]
        ]
    ) as mock_request:

        data = extractor.extract()

        assert mock_request.call_count == 2
        assert len(data) == 2

        print("Maximum page limit respected")


# TASK 3: END OF PAGINATION

print("\nTASK 3: END OF PAGINATION")
print("-" * 50)

extractor = TVMazeExtractor()

with patch.object(
    extractor,
    "_request",
    side_effect=[
        [{"id": 1}, {"id": 2}],
        None
    ]
) as mock_request:

    data = extractor.extract()

    assert len(data) == 2
    assert mock_request.call_count == 2

    print("Pagination stopped successfully")


# TASK 4: DUPLICATE REMOVAL

print("\nTASK 4: DUPLICATE REMOVAL")
print("-" * 50)

extractor = TVMazeExtractor()

with patch.object(
    extractor,
    "_request",
    side_effect=[
        [
            {"id": 1, "name": "Show A"},
            {"id": 2, "name": "Show B"}
        ],
        [
            {"id": 2, "name": "Updated Show B"},
            {"id": 3, "name": "Show C"}
        ],
        None
    ]
):

    data = extractor.extract()

    assert len(data) == 3

    show_ids = [show["id"] for show in data]

    assert len(show_ids) == len(set(show_ids))

    updated_show = next(
        show for show in data
        if show["id"] == 2
    )

    assert updated_show["name"] == "Updated Show B"

    print("Original records: 4")
    print("Unique records:", len(data))
    print("Duplicates removed: 1")
    print("Last encountered record retained")


# TASK 5: SHORT PAGE HANDLING

print("\nTASK 5: SHORT PAGE HANDLING")
print("-" * 50)

extractor = TVMazeExtractor()

with patch.object(
    extractor,
    "_request",
    side_effect=[
        [{"id": 1}],
        [{"id": 2}],
        [{"id": 3}],
        None
    ]
) as mock_request:

    data = extractor.extract()

    assert len(data) == 3
    assert mock_request.call_count == 4

    print("Short pages did not stop pagination")


# TASK 6: INVALID API RESPONSE

print("\nTASK 6: INVALID API RESPONSE")
print("-" * 50)

extractor = TVMazeExtractor()

with patch.object(
    extractor,
    "_request",
    return_value={"id": 1}
):

    try:

        extractor.extract()

    except ExtractionError as e:

        print("Expected error:", e)

    else:

        raise AssertionError(
            "ExtractionError was not raised"
        )


# TASK 7: MISSING SHOW ID

print("\nTASK 7: MISSING SHOW ID")
print("-" * 50)

extractor = TVMazeExtractor()

with patch.object(
    extractor,
    "_request",
    return_value=[
        {"name": "Invalid Show"}
    ]
):

    try:

        extractor.extract()

    except ExtractionError as e:

        print("Expected error:", e)

    else:

        raise AssertionError(
            "ExtractionError was not raised"
        )


logger.info(
    "All pagination tests completed successfully"
)