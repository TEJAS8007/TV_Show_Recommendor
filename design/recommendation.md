START

INPUT selected_show
INPUT all_shows

CREATE empty recommendations list

FOR each candidate in all_shows

    IF candidate ID equals selected show ID
        CONTINUE

    IF candidate rating is missing
        CONTINUE

    CONVERT both genre lists into sets

    CALCULATE intersection
    CALCULATE union

    IF union is empty
        SET similarity = 0
    ELSE
        SET similarity = intersection / union

    CALCULATE score =
        0.7 * similarity
        + 0.3 * (candidate rating / 10)

    ADD candidate and score to recommendations

END FOR

SORT recommendations by score descending

RETURN first 5 recommendations

END