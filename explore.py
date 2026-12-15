import requests
import time
import json
import pandas as pd

# ==================================================
# 1. JSONPlaceholder GET Request
# ==================================================

print("\n----- GET REQUEST -----")

url = "https://jsonplaceholder.typicode.com/posts"


try:

    response = requests.get(
        url=url,
        params={"id": 1},
        timeout=10
    )

    response.raise_for_status()

    responseData = response.json()

    print("Status Code:", response.status_code)
    print(responseData)

    for post in responseData:
        print("Post ID:", post["id"])
        print("User ID:", post["userId"])
        print("Title:", post["title"])


except requests.exceptions.RequestException as e:
    print('API Requests Failed',e)


# ==================================================
# 2. JSONPlaceholder POST Request
# ==================================================

print("\n----- POST REQUEST -----")

new_post = {
    "title": "TV Show Project",
    "body": "Learning API for Data Engineering",
    "userId": 103
}

try:

    response = requests.post(
        url=url,
        params={},
        json=new_post,
        timeout=10
    )

    response.raise_for_status()

    print("Status Code:", response.status_code)
    print(response.json())

except requests.exceptions.RequestException as e:

    print(f"POST Request Failed: {e}")


# ==================================================
# 3. TVmaze API Exploration
# ==================================================

print("\n----- TVMAZE GET REQUEST -----")

url = "https://api.tvmaze.com/shows"

shows = {}

try:

    response = requests.get(
        url=url,
        params={"page": 0},
        timeout=10
    )

    response.raise_for_status()

    showsData = response.json()

    print("Status Code:", response.status_code)
    print("Data Type:", type(showsData))
    print("Total Shows:", len(showsData))

    # Getting first show

    if showsData:

        print(json.dumps(showsData[0], indent=4))

        shows = showsData[0]

        print("Show Name:", shows.get("name"))
        print("Language:", shows.get("language"))
        print("Genres:", shows.get("genres"))
        print("Runtime:", shows.get("runtime"))

        rating = (shows.get("rating") or {}).get("average")

        print("Rating:", rating)

        network = shows.get("network") or {}
        web_channel = shows.get("webChannel") or {}

        if network.get("name"):
            platform = network["name"]

        elif web_channel.get("name"):
            platform = web_channel["name"]

        else:
            platform = "Unknown"

        print("Platform:", platform)

    # Getting first five shows 

    for show in showsData[:5]:

        show_id = show.get("id")
        name = show.get("name")
        genres = show.get("genres")
        runtime = show.get("runtime")

        rating = (show.get("rating") or {}).get("average")

        network = show.get("network") or {}
        web_channel = show.get("webChannel") or {}

        platform = (
            network.get("name")
            or web_channel.get("name")
            or "Unknown"
        )

        print("-----------------------")
        print("Show ID:", show_id)
        print("Name:", name)
        print("Genres:", genres)
        print("Rating:", rating)
        print("Runtime:", runtime)
        print("Platform:", platform)

except requests.exceptions.RequestException as e:
    print("API Request Failed:", e)

print('\n-------------------Episode API--------------------------------')

#------------------------------------------------------------------
# TV-Maze Episodes API
#----------------------------------------------------------------

show_id = 1

url = f"https://api.tvmaze.com/shows/{show_id}/episodes"

try:
    response = requests.get(
        url=url,
        params={},
        timeout=10
    )

    response.raise_for_status()

    episodes = response.json()

    print('status code : ',response.status_code)
    print('Data Type : ',type(episodes))
    print('No of Episodes : ',len(episodes))

    if episodes:
        print(json.dumps(episodes[0],indent=4))

    # extracting first five episodes.....

    for episode in episodes[:5]:

        episode_id = episode.get('id')
        name = episode.get('name')
        season = episode.get('season')
        number = episode.get('number')
        runtime = episode.get('runtime')
        rating = (episode.get('rating') or {}).get('average')

        print('episode_id : ',episode_id)
        print('name : ',name)
        print('season : ',season)
        print('number : ',number)
        print('runtime : ',runtime)
        print('rating : ',rating)

    # extracting no of seasons....

    seasons = set()

    for episode in episodes:

        number = episode.get('season')

        if number is not None:
            seasons.add(number) 

    print('Seasons : ',seasons)
    print('No of Seasons : ',len(seasons))    


    # calculating Binge Hours....

    total_episodes = len(episodes)

    if shows.get('id') == show_id:
        show_runtime = shows.get('runtime')
    else:
        show_runtime = None

    if show_runtime is not None and show_runtime > 0:

        binge_hours = (total_episodes * show_runtime) / 60

        print('Total Episodes:', total_episodes)
        print('Show Runtime:', show_runtime)
        print('Binge Hours:', round(binge_hours, 2))

    else:
        print('Binge Hours: Unavailable')


    # Calculating thee average episode ratings 

    ratings = []

    for episode in episodes:

        rating = (episode.get('rating') or {}).get('average')

        if rating is not None:
            ratings.append(rating)

    if ratings:

        average_rating = round(sum(ratings) / len(ratings),1)
        print('Average Rating : ',average_rating)

    else:
        print("Rating Unavailable")

except requests.exceptions.RequestException as e:
    print("API Request Failed : ",e)

print('\n----------------------------------------------------------------------------------------------')
#-----------------------------------------------------------------------------------------------
# CAST API Exploration.....
# -------------------------------------------------------------

url = f"https://api.tvmaze.com/shows/{show_id}/cast"
try:
    response = requests.get(
        url=url,
        params={},
        timeout=10
    )

    response.raise_for_status()

    print("response : ", response.status_code)

    castData = response.json()
    print("Type: ",type(castData))

    if castData:
        print(json.dumps(castData[0],indent=4))

    for cast in castData[:5]:
        person = cast.get('person') or {}
        character = cast.get('character') or {}
        country = person.get('country') or {}

        # id and name
        id = person.get('id')
        name = person.get('name')

        # country name and code
        countryname = country.get('name')
        countrycode = country.get('code')

        # birthday gender
        birthday = person.get('birthday')
        gender = person.get('gender')

        # character details
        character_id = character.get('id')
        character_name = character.get('name')

        # self and voice
        self = cast.get('self')
        voice = cast.get('voice')

        print('person_id : ',id)
        print('person_name : ',name)
        print('country : ',countryname)
        print('country_code : ',countrycode)
        print('birthday : ',birthday)
        print('geneder : ',gender)
        print('character_id : ',character_id)
        print('character_name : ',character_name)
        print('self : ',self)
        print('voice : ',voice)

        print('#############################################################################')

# ============================================================
# STEP 2.9 - CAST DATA AGGREGATION
# ============================================================

# Calculate the total number of cast records.

    print('total records : ',len(castData))

# Extract all unique actor countries.
    unique_actors = set()
    unique_countries = set()
    country_actors = {}

    for cast in castData:
        person = cast.get('person') or {}
        country = person.get('country') or {}

        person_id = person.get('id')
        country_name = country.get('name')

        if person_id is not None:
            unique_actors.add(person_id)

        if country_name:
            unique_countries.add(country_name)

        if country_name and person_id is not None:

            if country_name not in country_actors:
                country_actors[country_name] = set()

            country_actors[country_name].add(person_id)    

    print("total Unique Actors:", len(unique_actors))
    print("Unique Countries:", unique_countries)

# Converting sets into actor counts

    country_wise_count = {}

    for country, actors in country_actors.items():

        country_wise_count[country] = len(actors)

    print("Country-wise Actor Count:", country_wise_count)


# Country with highest actor count

    if country_wise_count:
        highest_country = max(
        country_wise_count,
        key=country_wise_count.get
    )

        print("Highest Actor Country:", highest_country)

        print("Actor Count:", country_wise_count[highest_country])

    else:
        print("No country data available")

except requests.exceptions.RequestException as e:
    print("Api REquest Failed : ",e)


# ============================================================
# STEP 2.10 - SEARCH API EXPLORATION
# ============================================================

print('\n-------------------Search API-------------------')

url = "https://api.tvmaze.com/search/shows"

show_name = input("Enter TV Show Name: ")

try:

    response = requests.get(
        url=url,
        params={"q": show_name},
        timeout=10
    )

    response.raise_for_status()

    searchData = response.json()

    print("Status Code:", response.status_code)
    print("Data Type:", type(searchData))
    print("Total Matching Shows:", len(searchData))

    if searchData:

        print(json.dumps(searchData[0], indent=4))

        # Extracting first five matching shows

        for result in searchData[:5]:

            score = result.get('score')
            show = result.get('show') or {}

            show_id = show.get('id')
            name = show.get('name')
            language = show.get('language')
            genres = show.get('genres')
            status = show.get('status')

            rating = (show.get('rating') or {}).get('average')

            network = show.get('network') or {}
            web_channel = show.get('webChannel') or {}

            platform = (
                network.get('name')
                or web_channel.get('name')
                or "Unknown"
            )

            print('----------------------------------')
            print('Search Score:', score)
            print('Show ID:', show_id)
            print('Show Name:', name)
            print('Language:', language)
            print('Genres:', genres)
            print('Rating:', rating)
            print('Status:', status)
            print('Platform:', platform)


        # Finding best matching show

        best_match = max(
            searchData,
            key=lambda result: result.get('score', 0)
        )

        best_show = best_match.get('show') or {}

        best_show_id = best_show.get('id')

        print('\nBest Matching Show:', best_show.get('name'))
        print('Best Matching Show ID:', best_show_id)


        # Finding highest rated show

        rated_shows = []

        for result in searchData:

            show = result.get('show') or {}

            rating = (show.get('rating') or {}).get('average')

            if rating is not None:
                rated_shows.append(show)

        if rated_shows:

            highest_rated = max(
                rated_shows,
                key=lambda show: show['rating']['average']
            )

            print('Highest Rated Show:', highest_rated.get('name'))

            print('Highest Rating:',
                  highest_rated['rating']['average'])

        else:
            print('No rated shows available')


# Dynamic API chaining

        if best_show_id is not None:

            episode_url = (
                f"https://api.tvmaze.com/shows/{best_show_id}/episodes"
            )

            episode_response = requests.get(
                url=episode_url,
                timeout=10
            )

            episode_response.raise_for_status()

            search_episodes = episode_response.json()

            print('Total Episodes:', len(search_episodes))


            cast_url = (
                f"https://api.tvmaze.com/shows/{best_show_id}/cast"
            )

            cast_response = requests.get(
                url=cast_url,
                timeout=10
            )

            cast_response.raise_for_status()

            search_cast = cast_response.json()

            print('Total Cast Records:', len(search_cast))

    else:

        print('No matching shows found')

except requests.exceptions.RequestException as e:

    print('API Request Failed:', e)    


print('\n------------------Schedule API------------------------------------------------')
#==================================================
# Schedule API exploration
# ================================================================

url = "https://api.tvmaze.com/schedule"

try:

    response = requests.get(
        url=url,
        params={
            "country": "US",
            "date": "2026-12-15"
        },
        timeout=10
    )

    response.raise_for_status()

    scheduleData = response.json()

    print('Status Code:', response.status_code)
    print('Data Type:', type(scheduleData))
    print('Total Scheduled Episodes:', len(scheduleData))

    if scheduleData:

        print(json.dumps(scheduleData[0], indent=4))

# Extracting first five scheduled episodes

    for episode in scheduleData[:5]:

        episode_id = episode.get('id')
        episode_name = episode.get('name')
        season = episode.get('season')
        number = episode.get('number')
        airdate = episode.get('airdate')
        airtime = episode.get('airtime')
        runtime = episode.get('runtime')

        show = episode.get('show') or {}

        show_id = show.get('id')
        show_name = show.get('name')

        network = show.get('network') or {}

        network_name = network.get('name') or "Unknown"

        print('----------------------------------')
        print('episode ID:', episode_id)
        print('Episode Name:', episode_name)
        print('Season:', season)
        print('Episode Number:', number)
        print('Air Date:', airdate)
        print('air Time:', airtime)
        print('Runtime:', runtime)
        print('Show ID:', show_id)
        print('show Name:', show_name)
        print('Network:', network_name)


# Finding unique scheduled showse

    unique_shows = set()

    for episode in scheduleData:

        show = episode.get('show') or {}
        show_id = show.get('id')

        if show_id is not None:

            unique_shows.add(show_id)

    print('Total Unique Shows:', len(unique_shows))


# Network-wise episode count

    network_count = {}
    for episode in scheduleData:

        show = episode.get('show') or {}

        network = show.get('network') or {}

        network_name = network.get('name') or "Unknown"

        if network_name not in network_count:

            network_count[network_name] = 0

        network_count[network_name] += 1

    print('Network-wise Episode Count:', network_count)


# Calculating total scheduled runtime

    total_runtime = 0

    for episode in scheduleData:
        runtime = episode.get('runtime')

        if runtime is not None:

            total_runtime += runtime

    print('Total Known Runtime in Minutes:', total_runtime)

    print('Total Known Runtime in Hours:',round(total_runtime / 60, 2))

except requests.exceptions.RequestException as e:

    print('API Request Failed:', e)


# ============================================================
# STEP 2.12 - PAGINATION EXPLORATION
# ============================================================

print('\n-------------------Pagination API-------------------')

url = "https://api.tvmaze.com/shows"

all_shows = []
final_shows = []

max_pages = 5

try:

    for page in range(max_pages):

        response = requests.get(
            url=url,
            params={"page": page},
            timeout=10
        )

        if response.status_code == 404:

            print('No more pages available')

            break

        response.raise_for_status()

        pageData = response.json()

        print('----------------------------------')
        print('Page Number:', page)
        print('Status Code:', response.status_code)
        print('Records Received:', len(pageData))

        all_shows.extend(pageData)

        print('Total Records Collected:', len(all_shows))

        time.sleep(1)


    # Finding unique show IDs

    unique_show_ids = set()

    for show in all_shows:

        show_id = show.get('id')

        if show_id is not None:

            unique_show_ids.add(show_id)

    print('\nTotal Shows Collected:', len(all_shows))
    print('Total Unique Shows:', len(unique_show_ids))


    # Removing duplicate shows

    unique_shows = {}

    for show in all_shows:

        show_id = show.get('id')

        if show_id is not None:

            unique_shows[show_id] = show

    final_shows = list(unique_shows.values())

    print('Final Records After Deduplication:', len(final_shows))


    # Displaying first five shows

    for show in final_shows[:5]:

        print('Show ID:', show.get('id'))
        print('Show Name:', show.get('name'))


except requests.exceptions.RequestException as e:

    print('API Request Failed:', e)


# ============================================================
# STEP 2.13 - HTTP 404 HANDLING
# ============================================================

print('\n-------------------HTTP 404 Handling-------------------')

show_id = 999999999

url = f"https://api.tvmaze.com/shows/{show_id}"

try:

    response = requests.get(
        url=url,
        timeout=10
    )

    print('Status Code:', response.status_code)

    if response.status_code == 404:

        print('Show Not Found')
        print('Please provide a valid Show ID')

    else:

        response.raise_for_status()

        showData = response.json()

        print('Show Name:', showData.get('name'))

except requests.exceptions.Timeout as e:

    print('Request Timed Out:', e)

except requests.exceptions.ConnectionError as e:

    print('Connection Failed:', e)

except requests.exceptions.HTTPError as e:

    print('HTTP Error:', e)

except requests.exceptions.RequestException as e:

    print('API Request Failed:', e)


# ============================================================
# STEP 2.14 - HTTP 429 SIMULATION
# ============================================================

print('\n-------------------HTTP 429 Simulation-------------------')

status_codes = [429, 429, 429, 200]

retry_delay = 2

for status_code in status_codes:

    print('Status Code:', status_code)

    if status_code == 429:

        print('Too Many Requests')

        print('Retrying after', retry_delay, 'seconds')

        time.sleep(retry_delay)

        retry_delay = retry_delay * 2

    elif status_code == 200:

        print('API Request Successful')

        break


# ============================================================
# actuals HTTP 429 RETRY HANDLING
# ============================================================

print('\n-------------------Actual Retry Handling-------------------')

url = "https://api.tvmaze.com/shows"

max_retries = 3

retry_delay = 2

for attempt in range(max_retries + 1):

    try:

        print('Attempt Number:', attempt + 1)

        response = requests.get(
            url=url,
            params={"page": 0},
            timeout=10
        )

        print('Status Code:', response.status_code)

        if response.status_code == 429:

            print('API Rate Limit Reached')

            if attempt == max_retries:

                print('Maximum Retry Limit Reached')

                break

            retry_after = response.headers.get('Retry-After')

            if retry_after and retry_after.isdigit():

                wait_time = max(int(retry_after), retry_delay)

            else:

                wait_time = retry_delay

            print('Waiting for', wait_time, 'seconds')

            time.sleep(wait_time)

            retry_delay = retry_delay * 2

            continue

        elif response.status_code == 404:

            print('Requested Resource Not Found')

            break

        response.raise_for_status()

        retryData = response.json()

        print('API Request Successful')
        print('Total Records:', len(retryData))

        break

    except requests.exceptions.RequestException as e:

        print('API Request Failed:', e)

        break    


# ============================================================
# recursive json fLATTENING
# ============================================================

print('\n-------------------JSON Flattening---------------')

if not final_shows:
    raise RuntimeError("No shows available for transformation")

def flatten_json(data, parent_key='', sep='_'):

    items = {}

    for key, value in data.items():

        new_key = (
            parent_key + sep + key
            if parent_key else key
        )

        if isinstance(value, dict):

            items.update(
                flatten_json(value, new_key, sep)
            )

        else:

            items[new_key] = value

    return items


# Flattening all extracted shows

flattened_shows = []

for show in final_shows:

    flattened_show = flatten_json(show)

    flattened_shows.append(flattened_show)


print('Total Original Records:', len(final_shows))

print('Total Flattened Records:', len(flattened_shows))


# Comparing original and flattened records

if flattened_shows:

    print('\nOriginal JSON:')

    print(json.dumps(final_shows[0], indent=4))

    print('\nFlattened JSON:')

    print(json.dumps(flattened_shows[0], indent=4))


# Extracting flattened fields

for show in flattened_shows[:5]:

    print('----------------------------------')

    print('Show ID:', show.get('id'))

    print('Show Name:', show.get('name'))

    print('Rating:', show.get('rating_average'))

    print('Network:', show.get('network_name'))

    print('Country:', show.get('network_country_name'))

    print('Genres:', show.get('genres'))


# ============================================================
# STEP 2.16 - PANDAS JSON NORMALIZATION
# ============================================================

print('\n-------------------JSON Normalization-------------------')


# Converting nested JSON into a DataFrame

df = pd.json_normalize(final_shows, sep='_')


# Basic DataFrame information

print('DataFrame Shape:', df.shape)

print('Total Rows:', df.shape[0])

print('Total Columns:', df.shape[1])

print('\nColumn Names:')

print(df.columns.tolist())


# Selecting required columns

required_columns = [

    'id',
    'name',
    'language',
    'genres',
    'status',
    'runtime',
    'premiered',
    'rating_average',
    'network_name',
    'network_country_name',
    'webChannel_name'

]


# Creating a clean reporting DataFrame

shows_df = df.reindex(columns=required_columns).copy()


# Renaming columns

shows_df = shows_df.rename(columns={

    'id': 'show_id',
    'name': 'show_name',
    'rating_average': 'rating',
    'network_country_name': 'country'

})


# Handling missing platform values

shows_df['platform'] = (

    shows_df['network_name']

    .fillna(shows_df['webChannel_name'])

    .fillna('Unknown')

)


print('\nNormalized Data:')

print(shows_df.head().to_string(index=False))


# Checking missing values

print('\nMissing Values:')

print(shows_df.isnull().sum())


# Checking duplicate IDs

print('\nDuplicate Show IDs:')

print(shows_df['show_id'].duplicated().sum())


# Comparing original and transformed record counts

print('\nOriginal Records:', len(final_shows))

print('Normalized Records:', len(shows_df))

print('\n========== FINAL VALIDATION ==========')

assert len(final_shows) > 0

assert len(final_shows) == len(flattened_shows)

assert len(flattened_shows) == len(shows_df)

assert shows_df['show_id'].duplicated().sum() == 0

assert shows_df['show_id'].isnull().sum() == 0

print('Original Records:', len(final_shows))
print('Flattened Records:', len(flattened_shows))
print('Normalized Records:', len(shows_df))
print('Final DataFrame Shape:', shows_df.shape)

print('All Data Quality Checks Passed')
print('Milestone 2 Technical Tasks Completed')