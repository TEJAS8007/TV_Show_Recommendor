# API Exploration Notes

## 1. JSONPlaceholder Warm-up

Base URL: https://jsonplaceholder.typicode.com

| Method | Endpoint | Expected Status | Actual Status |
|---|---|---|---|
| GET | /posts | 200 | 200 |
| POST | /posts | 201 | 201 |

### GET Request

- Parameter: id = 1
- Response type: List of dictionaries
- Sample keys: userId, id, title, body
- Result: Successfully retrieved post ID 1.

### POST Request

- Request body: title, body, userId
- Status: 201 Created
- Returned post ID: 101
- Observation: JSONPlaceholder simulates record creation.

### Error Observed

- Exception: ReadTimeout
- Timeout: 10 seconds
- Behaviour: Intermittent request failure
- Handling: Try-except and basic retry tested earlier.
- Current implementation: Exception handling only.

---

## 2. TVmaze Show Index API

Base URL: https://api.tvmaze.com

| Property | Value |
|---|---|
| Endpoint | /shows |
| Method | GET |
| Parameter | page = 0 |
| Expected Status | 200 |
| Actual Status | 200 |
| Maximum records per page | 250 |
| Actual records received | 240 |
| Response Type | List of dictionaries |
| Authentication | Not required |

### Sample Keys

- id
- name
- language
- genres
- status
- runtime
- premiered
- ended
- rating
- network
- webChannel
- schedule
- summary

### Nested JSON Fields

| Field | Data Type | Sample Value |
|---|---|---|
| rating.average | Float | 6.6 |
| network.name | String | CBS |
| network.country.code | String | US |
| webChannel | Null / Dictionary | None |
| schedule.days | List | Thursday |
| genres | List | Drama, Science-Fiction, Thriller |
| summary | String | HTML-formatted text |

### Sample Extracted Records

| ID | Show Name | Rating | Runtime | Platform |
|---|---|---|---|---|
| 1 | Under the Dome | 6.6 | 60 | CBS |
| 2 | Person of Interest | 8.8 | 60 | CBS |
| 3 | Bitten | 7.4 | 60 | CTV Sci-Fi Channel |
| 4 | Arrow | 7.4 | 60 | The CW |
| 5 | True Detective | 8.1 | 60 | HBO |

---

## 3. Business Rule - Platform Selection

1. Check whether network name is available.
2. If available, use network name.
3. Otherwise, check webChannel name.
4. If available, use webChannel name.
5. Otherwise, assign Unknown.

```mermaid
flowchart TD
    A([Start]) --> B{Network name available?}
    B -->|Yes| C[Use network name]
    B -->|No| D{Web channel name available?}
    D -->|Yes| E[Use web channel name]
    D -->|No| F[Unknown]
    C --> G([Return platform])
    E --> G
    F --> G
```

### Dry Run

| Network | Web Channel | Expected Platform |
|---|---|---|
| CBS | None | CBS |
| None | Netflix | Netflix |
| HBO | None | HBO |
| None | None | Unknown |

---

## 4. Important Observations

- API response contains a list of dictionaries.
- Some dictionaries contain nested dictionaries.
- Genres and schedule days are lists.
- JSON null becomes None in Python.
- Nested fields require safe extraction.
- Summary contains HTML tags.
- Network and webChannel may contain null values.
- Page 0 returned 240 records instead of 250.
- A short page must not terminate pagination.
- Pagination should stop on page-end HTTP 404
  or the configured maximum page limit.

## 5. Data Quality Requirements

- Validate required fields.
- Handle missing ratings.
- Handle missing runtime.
- Handle missing platform information.
- Remove HTML tags from summary.
- Check duplicate show IDs.

## 6. References

https://www.tvmaze.com/api

https://jsonplaceholder.typicode.com


---

## 7. TVmaze Episodes API

| Property | Value |
|---|---|
| Endpoint | /shows/{show_id}/episodes |
| Method | GET |
| Show ID | 1 |
| Show Name | Under the Dome |
| Expected Status | 200 |
| Actual Status | 200 |
| Response Type | List of dictionaries |
| Total Episodes Received | 39 |
| Timeout | 10 seconds |

### Sample Keys

- id
- name
- season
- number
- airdate
- runtime
- rating.average
- summary

### Sample Extracted Records

| Episode ID | Name | Season | Number | Runtime | Rating |
|---|---|---|---|---|---|
| 1 | Pilot | 1 | 1 | 60 | 7.0 |
| 2 | The Fire | 1 | 2 | 60 | 6.8 |
| 3 | Manhunt | 1 | 3 | 60 | 6.5 |
| 4 | Outbreak | 1 | 4 | 60 | 6.5 |
| 5 | Blue on Blue | 1 | 5 | 60 | 6.7 |

### Observations

- Each episode belongs to a season.
- Multiple episodes share the same season number.
- A set identifies unique season numbers.
- Episode ratings are nested dictionaries.
- Episode runtime and rating may be missing.
- Business metrics should be calculated outside
  the episode display loop.

---

## 8. Episode Business Metrics

### 8.1 Total Episodes

Business Rule:

Count all episodes received from the API.

Formula:

Total Episodes = len(episodes)

Result: 39

### 8.2 Total Seasons

Business Rule:

- Extract season numbers from all episodes.
- Ignore missing season numbers.
- Store season numbers in a set.
- Count unique season numbers using len().

Unique Seasons: {1, 2, 3}

Total Seasons: 3

### 8.3 Binge Hours

Business Rule:

Calculate the estimated number of hours required
to watch the entire show.

Formula:

Binge Hours = (Total Episodes * Show Runtime) / 60

Calculation:

Binge Hours = (39 * 60) / 60

Result: 39.0 hours

Validation:

- Runtime must not be None.
- Runtime must be greater than zero.
- Show runtime must belong to the corresponding show.
- If runtime is unavailable, do not calculate binge hours.

### 8.4 Average Episode Rating

Business Rule:

- Extract rating.average from every episode.
- Ignore None ratings.
- Store valid ratings in a list.
- Calculate the average only if the list is not empty.

Formula:

Average Rating = sum(ratings) / len(ratings)

Reported Result: 6.4

---

## 9. Episode Processing Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Fetch Episodes API]
    B --> C[Convert Response to JSON]
    C --> D[Extract Episode Details]
    D --> E[Count Total Episodes]
    E --> F[Identify Unique Seasons]
    F --> G[Calculate Binge Hours]
    G --> H[Calculate Average Rating]
    H --> I[Display Business Metrics]
    I --> J([End])
```

---

## 10. Final Business Metrics

| Metric | Result |
|---|---|
| Show ID | 1 |
| Show Name | Under the Dome |
| Total Episodes | 39 |
| Unique Seasons | 1, 2, 3 |
| Total Seasons | 3 |
| Show Runtime | 60 minutes |
| Estimated Binge Hours | 39.0 |
| Average Episode Rating | 6.4 |

---

## 11. Errors Observed and Corrections

| Problem | Correction |
|---|---|
| Metrics printed multiple times | Move calculations outside display loop |
| Incorrect season count using sum() | Use len() on unique season set |
| Missing nested rating | Use or {} with get() |
| Empty ratings list | Check if ratings before division |
| Missing runtime | Validate runtime before calculation |
| Unnecessary show_id parameter | Pass show ID through endpoint URL |
| HTTPError handles only HTTP errors | Use RequestException |
| Undefined show dictionary | Initialize shows as empty dictionary |
| Runtime from incorrect show | Validate matching show ID |
| Intermittent ReadTimeout | Implement retry logic in Milestone 3 |

---

## 12. Python Concepts Practiced

- API GET and POST requests
- Dynamic API endpoints using f-strings
- JSON deserialization
- Lists and dictionaries
- Nested dictionary extraction
- List slicing
- For loops
- Sets and duplicate removal
- List append
- len() and sum()
- round()
- Conditional statements
- None handling
- Exception handling
- Business metric calculations

---

## 13. Cast API Exploration

Endpoint: GET /shows/{show_id}/cast

Test Show: Under the Dome (Show ID: 1)

Response Status: 200

Response Type: List of dictionaries

| Metric | Result |
|---|---:|
| Total Cast Records | 15 |
| Unique Actors | 15 |
| Unique Countries | 3 |
| United States | 12 |
| Canada | 2 |
| United Kingdom | 1 |

Highest Actor Country: United States

### Concepts Practiced

- Nested dictionary extraction.
- Boolean data extraction.
- Sets and deduplication.
- Dictionary-based aggregation.
- Country-wise distinct actor count.
- max() with key parameter.

### Mistakes and Learnings

- self and voice belong to the root cast dictionary.
- False and None represent different values.
- Use consistent variable names.
- Use sets to prevent duplicate actor counts.
- Use or {} for null-safe dictionary extraction.

Status: Completed

---

## 14. Search API Exploration

Endpoint: GET /search/shows

Parameter: q

Test Input: unser the dome

| Metric | Result |
|---|---|
| HTTP Status | 200 |
| Matching Shows | 1 |
| Best Matching Show | Under the Dome |
| Show ID | 1 |
| Search Score | 0.6339533 |
| Highest Rating | 6.6 |
| Total Episodes | 39 |
| Total Cast Records | 15 |

### Business Rules

- Identify the best matching show using search score.
- Identify the highest-rated show separately.
- Ignore missing ratings when finding the highest-rated show.
- Extract the selected show ID.
- Use the show ID to fetch episode and cast information.
- Handle empty search results.

### Concepts Practiced

- Dynamic user input.
- Query parameters.
- Lambda functions.
- max() with custom keys.
- API chaining.
- Conditional processing.

Status: Completed

---

## 15. Schedule API Exploration

Endpoint: GET /schedule

Parameters:

- country = US
- date = 2026-12-15

| Metric | Result |
|---|---:|
| HTTP Status | 200 |
| Total Scheduled Episodes | 80 |
| Unique Shows | 75 |
| Total Known Runtime in Minutes | 6487 |
| Total Known Runtime in Hours | 108.12 |

### Sample Network-wise Aggregation

| Network | Episode Count |
|---|---:|
| MS NOW | 13 |
| NBC | 8 |
| CBS | 8 |
| CNN | 7 |
| ABC | 7 |
| Unknown | 9 |

### Business Rules

- Extract show information from each scheduled episode.
- Count distinct shows using a set.
- Calculate network-wise episode counts using a dictionary.
- Assign Unknown when network information is unavailable.
- Ignore missing runtime values during runtime aggregation.

Status: Completed

---

## 16. Pagination Exploration

Endpoint: GET /shows

Parameter: page

Maximum Exploration Pages: 5

### Actual Extraction Results

| Page | HTTP Status | Records | Cumulative Records |
|---|---:|---:|---:|
| 0 | 200 | 240 | 240 |
| 1 | 200 | 245 | 485 |
| 2 | 200 | 242 | 727 |
| 3 | 200 | 243 | 970 |
| 4 | 200 | 238 | 1208 |

### Reconciliation

| Metric | Result |
|---|---:|
| Total Extracted Shows | 1208 |
| Unique Show IDs | 1208 |
| Records After Deduplication | 1208 |
| Duplicate Records | 0 |

### Business Rules

- Start pagination from page zero.
- Combine page responses using extend().
- Do not stop pagination when a page contains fewer than 250 records.
- Stop when the configured page limit is reached or the show index returns HTTP 404.
- Deduplicate records using show ID.
- Do not treat failed partial extraction as successful extraction.

### Concepts Practiced

- For loops.
- Dynamic query parameters.
- List extend().
- Dictionary-based deduplication.
- Break statements.
- Record count reconciliation.

Status: Completed

---

## 17. HTTP 404 Error Handling

Test Endpoint: GET /shows/999999999

Expected Status: 404

Actual Status: 404

Result: Show Not Found

### Error Handling Rules

- Handle missing resources gracefully.
- HTTP 404 on a show detail endpoint indicates a missing resource.
- HTTP 404 on the show index pagination endpoint indicates the end of available pages.
- Handle Timeout, ConnectionError, HTTPError and RequestException.

Status: Completed

---

## 18. HTTP 429 and Retry Handling

HTTP 429 indicates too many requests.

### Retry Simulation Results

| Attempt | Status | Waiting Time |
|---|---:|---|
| 1 | 429 | 2 seconds |
| 2 | 429 | 4 seconds |
| 3 | 429 | 8 seconds |
| 4 | 200 | Successful |

### Actual API Request

- Attempt: 1
- HTTP Status: 200
- Records Received: 240

### Retry Rules

- Maximum retries: 3.
- Maximum total attempts: 4.
- Initial retry delay: 2 seconds.
- Double the retry delay after each retry.
- Respect numeric Retry-After headers.
- Stop after reaching the maximum retry limit.

### Project Improvements for Milestone 3

- Implement centralized retry handling.
- Implement rate limiting.
- Handle transient connection failures.
- Handle request timeouts.
- Support Retry-After date formats.
- Configure a conservative rate limit of 18 requests per 10 seconds.

Validation Note:

Exponential backoff was successfully simulated. An actual server-side HTTP 429 response was not encountered during the live retry test.

Status: Exploration Completed

---

## 19. Recursive JSON Flattening

### Purpose

Convert nested JSON dictionaries into flat dictionaries suitable for tabular processing.

### Sample Field Mapping

| Original Field | Flattened Field |
|---|---|
| rating.average | rating_average |
| network.name | network_name |
| network.country.name | network_country_name |
| schedule.time | schedule_time |
| schedule.days | schedule_days |

### Business Rules

- Recursively process nested dictionaries.
- Join nested keys using underscores.
- Preserve list values.
- Preserve None values.
- Maintain one output record per input show.

### Concepts Practiced

- Recursive functions.
- isinstance().
- Dictionary items().
- Dictionary update().
- Function parameters.
- Return values.

### Validation Results

Original Records: 1208

Flattened Records: 1208

Record Count Reconciliation: Passed

Status: Completed

---

## 20. Pandas JSON Normalization

Function: pandas.json_normalize()

Separator: Underscore

### DataFrame Results

| Metric | Result |
|---|---:|
| Original Records | 1208 |
| Normalized Records | 1208 |
| Original Normalized Columns | 48 |
| Final Reporting Columns | 12 |
| Duplicate Show IDs | 0 |
| Missing Show IDs | 0 |

### Final DataFrame Columns

- show_id
- show_name
- language
- genres
- status
- runtime
- premiered
- rating
- network_name
- country
- webChannel_name
- platform

### Missing Value Analysis

| Column | Missing Records |
|---|---:|
| show_id | 0 |
| show_name | 0 |
| language | 0 |
| genres | 0 |
| status | 0 |
| runtime | 78 |
| premiered | 1 |
| rating | 152 |
| network_name | 63 |
| country | 63 |
| webChannel_name | 1136 |
| platform | 0 |

### Business Rules

- Select required columns.
- Rename columns using consistent naming conventions.
- Preserve missing numeric values.
- Use network name as the preferred platform.
- Use webChannel name as an alternative.
- Assign Unknown when neither is available.
- Validate duplicate and missing show IDs.

### Important Observations

- Zero missing platform values does not mean every platform is known.
- Unknown is a fallback value.
- Missing ratings must not automatically be replaced with zero.
- Missing runtime requires separate business logic.
- Country extraction currently uses network country. Web channel country fallback can be added during transformation.
- Empty genre lists are different from missing values.

Status: Completed

---

## 21. Final Data Quality Validation

| Validation | Result |
|---|---|
| Extracted records greater than zero | Passed |
| Original count equals flattened count | Passed |
| Flattened count equals normalized count | Passed |
| Duplicate show IDs equal zero | Passed |
| Missing show IDs equal zero | Passed |

Final DataFrame Shape: (1208, 12)

Execution Result: All Data Quality Checks Passed

---

## 22. Final Python Concepts Practiced

- HTTP GET and POST requests.
- API query parameters.
- Dynamic endpoints.
- JSON deserialization.
- Lists, dictionaries and sets.
- Nested dictionary extraction.
- Conditional statements.
- For loops.
- Lambda functions.
- Functions and recursion.
- Exception handling.
- API chaining.
- Pagination.
- Deduplication.
- Exponential backoff.
- Missing value handling.
- Pandas DataFrames.
- JSON normalization.
- Column selection and renaming.
- Assertions.
- Data quality validation.
- Business metric calculations.

---

## 23. Milestone 2 - Final Progress Tracker

- [x] JSONPlaceholder GET request
- [x] JSONPlaceholder POST request
- [x] Shows API exploration
- [x] Episodes API exploration
- [x] Cast API exploration
- [x] Search API exploration
- [x] Schedule API exploration
- [x] Pagination exploration
- [x] HTTP 404 handling
- [x] HTTP 429 exploration
- [x] Recursive JSON flattening
- [x] Pandas JSON normalization
- [x] Final API documentation

### Final Status

Milestone 1: Design and Planning - Completed

Milestone 2: API Exploration - Completed upon saving this documentation

Next Milestone: Data Extraction

---

## 24. Milestone 3 - Upcoming Implementation

- Professional project folder structure.
- Configuration management.
- Environment variables.
- Custom exceptions.
- Logging.
- Abstract base classes.
- Inheritance and encapsulation.
- Reusable API request methods.
- Centralized retry handling.
- Rate limiting.
- Paginated data extraction.
- Episode and cast extraction.
- Raw JSON storage.
- API response caching.
- Extraction testing.

Objective:

Convert exploratory Python code into a modular, reusable and reliable data extraction pipeline.