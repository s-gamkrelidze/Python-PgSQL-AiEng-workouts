uv run mypy .\src\practicing\week_1\main.py


type hinting checker



Task 2 — Resilient Public API Data Collector
Intermediate
 HTTP & API engineering


Scenario: You are building a data collector for an ML pipeline. It periodically retrieves public data from an API and stores it locally.

We'll use JSONPlaceholder because it doesn't require an API key.

API documentation: JSONPlaceholder.
1. Project structure
api_collector/
├── data/
│   ├── posts.json
│   └── checkpoint.json
├── logs/
│   └── collector.log
├── src/
│   └── collector/
│       ├── __init__.py
│       ├── main.py
│       ├── client.py
│       ├── processor.py
│       └── storage.py
├── tests/
│   ├── test_client.py
│   └── test_processor.py
├── .env
├── .gitignore
├── pyproject.toml
└── README.md


2. API endpoints
Use these endpoints:
Endpoint	Purpose
/posts	Retrieve all posts
/posts/1	Retrieve one post
/users	Retrieve users
Example:
import requestsresponse = requests.get(    "https://jsonplaceholder.typicode.com/posts",    timeout=10)print(response.status_code)print(response.json())


3. Your tasks
#	Task	Requirements
1	HTTP methods	Implement GET requests
2	Status codes	Handle 200, 400, 404 and 500 responses
3	Headers	Set appropriate request headers
4	API configuration	Store base URL in environment variables
5	Timeout	Every request must have a timeout
6	Retries	Retry failed requests up to 3 times
7	Rate limits	Respect HTTP 429 and Retry-After
8	Pagination	Retrieve records page by page using _page and _limit
9	Processing	Validate and normalize retrieved posts
10	Storage	Save collected data as JSON
11	Checkpoint	Remember the last successfully processed page
12	Logging	Log requests, failures, retries and collected records
4. Important behavior
Your collector must behave like this:

Scenario A — Successful request
Request page 1
Status: 200
Retrieved: 10 posts
Saved: 10 posts


Scenario B — Timeout
Request page 2
Timeout occurred
Retry 1/3
Retry 2/3
Request successful


Scenario C — Failed after retries
Request page 3
Retry 1/3
Retry 2/3
Retry 3/3
Request failed
Error logged


Scenario D — Restart

If the script stops after page 2, running it again should continue from the checkpoint instead of collecting everything again.
5. Testing requirements
Use pytest and unittest.mock to simulate:
1. Successful API response.
2. Timeout exception.
3. HTTP 404 response.
4. HTTP 500 response.
5. Malformed JSON response.
6. HTTP 429 response.
Don't depend on actual network failures to test your error handling.
How to approach the projects
I recommend completing them in this order:
1. Project 1 — Data Cleaner
   First
   Focus on Python fundamentals, project structure, file handling, validation and testing.
2. Project 2 — API Collector
   Second
   Focus on external data, network failures, retries, checkpoints and reliable data collection.

My recommendation: Don't use AI to generate the entire implementation. Build each module yourself. Use documentation when stuck.

These two projects should give you a practical foundation before moving deeper into FastAPI, Docker, CI/CD and ML pipeline development.