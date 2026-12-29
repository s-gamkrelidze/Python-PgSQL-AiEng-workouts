Week 2 — HTTP APIs and Resilient Python Scripts
Goal: Build a reusable Python API client that can collect real data, handle network failures, avoid unnecessary requests, and save processed results.

Don't try to learn everything theoretically first. Build the project in stages.
Project: Public API Data Collector
Main project
 Python + HTTP + JSON + Testing


You'll build a small data collection system that retrieves records from a public API, processes them, and stores them locally.

I recommend starting with JSONPlaceholder because it provides public endpoints without requiring authentication.

API documentation: JSONPlaceholder Guide.

Example endpoint:
https://jsonplaceholder.typicode.com/posts


Task 1 — Understand HTTP and make API requests
Beginner
Objective: Understand how Python communicates with external APIs.


Practice:
1. GET — retrieve records.
2. POST — create a record.
3. PUT — replace a record.
4. PATCH — update part of a record.
5. DELETE — delete a record.
6. Understand HTTP status codes.
7. Read response headers.
8. Parse JSON request and response bodies.

Exercises:
- Retrieve all posts.
- Retrieve a specific post by ID.
- Retrieve posts belonging to a specific user.
- Create a fake post using POST.
- Update a post using PATCH.
- Inspect the response status code and headers.
- Handle a 404 response.


Deliverable: http_practice.py
Task 2 — Build a reusable API client
Intermediate
Objective: Stop writing requests directly inside your main script. Create a reusable API client.

Create this structure:
api_collector/
│
├── src/
│   ├── __init__.py
│   ├── client.py
│   ├── processor.py
│   ├── storage.py
│   └── main.py
│
├── data/
│   └── posts.json
│
├── tests/
│   └── test_client.py
│
├── .env
├── .gitignore
└── pyproject.toml


Requirements:

In client.py:
- Create an API client class.
- Store the base URL.
- Create a reusable GET method.
- Support query parameters.
- Support request headers.
- Support API keys through environment variables.
- Set request timeouts.
- Handle unsuccessful HTTP responses.
Example interface:
class APIClient:    def __init__(self, base_url, api_key=None):        ...    def get(self, endpoint, params=None):        ...    def post(self, endpoint, payload):        ...


Important: JSONPlaceholder doesn't require an API key. Practice API key handling using a placeholder configuration, but don't invent a key or commit real credentials.

Deliverable: A reusable client.py that can work with different API endpoints.
Task 3 — Make your API client resilient
Important
Objective: Make sure your script doesn't crash whenever the network or API behaves unexpectedly.

Implement these features:
Feature	Practical exercise
Timeout	Stop waiting after 10 seconds
Retries	Retry failed requests up to 3 times
Backoff	Wait 1, 2, then 4 seconds
Status codes	Handle 400, 401, 403, 404, 429, 500
Rate limits	Respect the Retry-After header
Safe errors	Don't expose API keys or sensitive information
Exceptions	Handle connection errors and malformed JSON
Example retry logic:
for attempt in range(3):    try:        response = requests.get(URL, timeout=10)        response.raise_for_status()        data = response.json()        break    except requests.Timeout:        if attempt == 2:            raise        time.sleep(2 ** attempt)


This is only a starting example. Your actual client should distinguish retryable errors from permanent errors.

Deliverable: client.py with bounded retries and meaningful error handling.
Task 4 — Implement pagination
Intermediate
Objective: Learn how APIs deliver large datasets in smaller batches.

Not every API returns all records in one request.

Practice two common pagination styles:
- Page-based: ?page=1&limit=10  
- Offset-based: ?offset=0&limit=10
JSONPlaceholder also supports _start and _limit:
/posts?_start=0&_limit=10
/posts?_start=10&_limit=10
/posts?_start=20&_limit=10


Your task:
1. Retrieve 10 records per request.
2. Move to the next page.
3. Continue until no records remain.
4. Combine records into one dataset.
5. Avoid duplicate records.
6. Handle a failed page without losing previously collected data.
Deliverable: pagination.py
Task 5 — Build caching and checkpoints
Very important for data pipelines
Objective: Avoid downloading the same records every time you run your script.

Implement two mechanisms:

A. Cache
- Save downloaded records locally.
- Check whether a valid cached file exists.
- Reuse cached data instead of requesting it again.
- Allow cache expiration (for example, 1 hour).
B. Checkpoint
- Track which records have already been processed.
- Save completed record IDs.
- On the next execution, skip previously processed records.
- Save progress after each batch.
Example:
{
    "last_processed_id": 100,
    "processed_ids": [1, 2, 3, 4, 5]    
}


Test this:
1. Run the script.
2. Download and process 100 records.
3. Stop the script.
4. Run it again.
5. Verify that previously processed records aren't downloaded or processed unnecessarily.
Deliverable: cache.py and checkpoint.py.

Important distinction: A cache avoids repeating requests by reusing stored responses. A checkpoint tracks processing progress. They solve related but different problems.
Task 6 — Data processing and storage
Objective: Turn raw API responses into clean structured data.

In processor.py:
- Validate required fields.
- Remove unwanted fields.
- Normalize text.
- Convert data types where necessary.
- Skip malformed records.
- Avoid duplicates.
For example, transform:
{
    "userId": 1,
    "id": 1,
    "title": "   My FIRST POST   ",
    "body": "Example text"
}


Into:
{
    "user_id": 1,
    "post_id": 1,
    "title": "My first post",
    "body": "Example text"
}


In storage.py:
- Save results to JSON.
- Support JSONL output.
- Create output directories automatically.
- Avoid overwriting data accidentally.
Deliverable: processor.py and storage.py.
Task 7 — Write automated tests
Required
Objective: Verify that your API client works without depending on a real external API every time.

Use pytest and unittest.mock or requests-mock.

Write tests for:
Test	Expected result
Successful request	Returns parsed JSON
Timeout	Retries and eventually raises a controlled error
Bad status (404)	Handles the HTTP error
Server error (500)	Retries within the configured limit
Malformed JSON	Raises a controlled parsing error
Missing fields	Invalid records are skipped
Cache hit	No additional HTTP request
Pagination	All pages are collected without duplicates
Example:
def test_successful_request():    ...


Deliverable: tests/test_client.py and other tests where necessary.
Final project — Put everything together
Your final main.py should execute this pipeline:
1. API request

Connect to public API

2. Error handling

Timeouts, retries, status codes, rate limits

3. Pagination

Collect all available records

4. Cache and checkpoint

Avoid unnecessary downloads and repeated processing

5. Data processing

Validate and normalize records

6. Save results

JSON / JSONL + progress checkpoint


Final acceptance criteria
Your project is complete when:
- [ ] API client is reusable.
- [ ] HTTP methods and status codes are understood.
- [ ] API keys are loaded from environment variables.
- [ ] Requests have timeouts.
- [ ] Retries are bounded and use backoff.
- [ ] Rate limits are respected.
- [ ] Pagination works.
- [ ] Cache prevents unnecessary requests.
- [ ] Checkpoints allow resuming work.
- [ ] Data is validated and normalized.
- [ ] Results are saved to JSON or JSONL.
- [ ] Automated tests cover success and failure cases.
- [ ] README explains installation, configuration, execution, and testing.
Recommended learning order
Day	Work
1	Task 1 — HTTP fundamentals
2	Task 2 — API client
3	Task 3 — Resilience and retries
4	Task 4 — Pagination
5	Task 5 — Cache and checkpoint
6	Task 6 — Processing and storage
7	Task 7 — Testing and final integration
My advice: Don't use FastAPI, Docker, MLflow, or cloud services for this exercise. Keep it as a normal Python project. You are learning how to build reliable data ingestion scripts, which is a foundation for production ML pipelines.

The next stage should be connecting this kind of API collector to a real data pipeline: collecting data, validating it, storing it, and making it available for model training or inference.