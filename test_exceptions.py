from src.exceptions import ExtractionError, DataValidationError


def simulate_extraction(status_code):

    if status_code == 200:
        return "Extraction successful"

    elif status_code == 429:
        raise ExtractionError("API rate limit exceeded")

    elif status_code == 500:
        raise ExtractionError("Internal server error")

    else:
        raise ExtractionError(
            f"Extraction failed with status code {status_code}"
        )


print("\nTASK 1: EXTRACTION ERROR")
print("-" * 50)

status_codes = [200, 429, 500, 404]

for status_code in status_codes:

    try:
        result = simulate_extraction(status_code)
        print(f"{status_code}: {result}")

    except ExtractionError as e:
        print(f"{status_code}: {e}")


def validate_rating(rating):

    if rating is None:
        return True

    if isinstance(rating, bool):
        raise DataValidationError(
            "Rating cannot be a Boolean value"
        )

    if not isinstance(rating, (int, float)):
        raise DataValidationError(
            "Rating must be numeric"
        )

    if not 0 <= rating <= 10:
        raise DataValidationError(
            "Rating must be between 0 and 10"
        )

    return True


print("\nTASK 2: RATING VALIDATION")
print("-" * 50)

ratings = [8.5, 0, 10, None, -1, 11, "abc", True]

for rating in ratings:

    try:
        validate_rating(rating)
        print(f"{rating}: Valid rating")

    except DataValidationError as e:
        print(f"{rating}: {e}")     


def validate_show(show):

    if not isinstance(show, dict):
        raise DataValidationError(
            "Show must be a dictionary"
        )

    show_id = show.get("id")

    if show_id is None:
        raise DataValidationError(
            "Show ID is missing"
        )

    show_name = show.get("name")

    if not isinstance(show_name, str) or not show_name.strip():
        raise DataValidationError(
            "Show name is invalid or missing"
        )

    rating_data = show.get("rating")

    if rating_data is None:
        rating_data = {}

    if not isinstance(rating_data, dict):
        raise DataValidationError(
            "Rating data must be a dictionary"
        )

    rating = rating_data.get("average")

    validate_rating(rating)

    return True


print("\nTASK 3: SHOW VALIDATION")
print("-" * 50)

shows = [
    {
        "id": 101,
        "name": "Breaking Bad",
        "rating": {"average": 9.5}
    },
    {
        "id": None,
        "name": "Dark",
        "rating": {"average": 8.8}
    },
    {
        "id": 103,
        "name": "",
        "rating": {"average": 7.5}
    },
    {
        "id": 104,
        "name": "Friends",
        "rating": {"average": 12}
    },
    {
        "id": 105,
        "name": "Unknown Show",
        "rating": {"average": None}
    },
    {
        "id": 106,
        "name": "Test Show",
        "rating": "invalid"
    },
    "Invalid Show"
]


for index, show in enumerate(shows, start=1):

    try:
        validate_show(show)
        print(f"Record {index}: Valid show")

    except DataValidationError as e:
        print(f"Record {index}: {e}")

import traceback


def convert_show_id(value):

    try:
        return int(value)

    except (ValueError, TypeError) as e:

        raise DataValidationError(
            f"Cannot convert {value} into a valid show ID"
        ) from e


print("\nTASK 4: EXCEPTION CHAINING")
print("-" * 50)

try:

    result = convert_show_id("abc")
    print(result)

except DataValidationError:

    traceback.print_exc()        