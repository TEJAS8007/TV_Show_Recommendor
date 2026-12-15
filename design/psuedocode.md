START

INPUT rating

IF rating is missing
    RETURN "Unrated"

ELSE IF rating is less than 0
        OR rating is greater than 10
    RAISE validation error

ELSE IF rating is greater than or equal to 8.5
    RETURN "Must watch"

ELSE IF rating is greater than or equal to 7.5
    RETURN "Great"

ELSE IF rating is greater than or equal to 6.5
    RETURN "Decent"

ELSE
    RETURN "Skip"

END IF

END