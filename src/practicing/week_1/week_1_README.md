Project: API Data Collector & Storage Manager
Build a small Python application that collects data from a public API, processes it, and stores it locally as JSON files.

Goal: Practice core Python and basic software engineering before moving deeper into pytest and backend development.
1. Project overview
Your application will collect information about users from a public API.

Use: JSONPlaceholder Users API


2. Project structure
Create this structure:
api_data_collector/
│
├── src/
│   └── collector/
│       ├── __init__.py
│       ├── main.py
│       ├── api.py
│       ├── processor.py
│       ├── storage.py
│       └── config.py
│
├── data/
│
├── logs/
│
├── tests/
│   ├── test_api.py
│   ├── test_processor.py
│   └── test_storage.py
│
├── .env
├── .gitignore
├── pyproject.toml
└── README.md


3. Features to implement
I'll divide the project into stages. Don't build everything at once.
Stage 1 — Project setup
Practice: uv, modules, Git basics.
- Initialize a project using uv init.
- Configure a src layout.
- Create the modules shown above.
- Initialize Git.
- Create .gitignore.
- Make your first commit.
Commands to start:
uv init api_data_collector
cd api_data_collector

uv add requests python-dotenv
uv add --dev pytest

git init


Stage 2 — API collection
Practice: functions, dictionaries, lists, types, exceptions.

Implement api.py.

Requirements:
- Make a GET request to the API.
- Check the HTTP status.
- Convert the response into Python objects.
- Return a list of users.
- Handle connection errors and invalid responses.
- Add type hints.
Expected function:
def fetch_users() -> list[dict]:    ...


Stage 3 — Data processing
Practice: collections, functions, types.

Implement processor.py.

Requirements:
- Extract usernames and emails.
- Filter users by city.
- Remove duplicate email addresses.
- Count the total number of users.
- Return processed data.
Example output:
[    {"username": "Bret", "email": "Sincere@april.biz"},    {"username": "Antonette", "email": "Shanna@melissa.tv"}]


Stage 4 — JSON and file handling
Practice: json, pathlib, reading and writing files.

Implement storage.py.

Requirements:
- Create the data directory if it doesn't exist.
- Save collected users into users.json.
- Read existing JSON data.
- Handle missing files.
- Handle malformed JSON.
- Add a function to check file size.
Expected functions:
def save_users(users: list[dict]) -> None:    ...def load_users() -> list[dict]:    ...def get_file_size() -> int:    ...


Stage 5 — Configuration
Practice: environment variables.

Implement config.py.

Requirements:
- Read API URL from .env.
- Read the output directory from .env.
- Set sensible defaults.
- Raise an exception if required configuration is missing.
Example .env:
API_URL=https://jsonplaceholder.typicode.com/users
DATA_DIR=data


Never commit .env to Git.
Stage 6 — Logging
Practice: Python logging.

Your application should log:
Event	Log level
Application started	INFO
API request successful	INFO
Data saved	INFO
Invalid JSON	ERROR
API connection failed	ERROR
Missing file	WARNING
Save logs to:
logs/application.log


Stage 7 — Main application
Practice: combining modules.

Your main.py should coordinate everything:
1. Load configuration.
2. Fetch API data.
3. Process users.
4. Save JSON.
5. Log the results.
6. Handle unexpected errors.
Keep main.py simple. Business logic belongs in separate modules.
4. Skills coverage
Skill	Where you'll practice
Functions	All modules
Collections	API and processor
Modules	Project architecture
Types	Function signatures
JSON	Storage
pathlib	File management
Reading/writing files	Storage and logging
Environment variables	Config
Exceptions	API and storage
Logging	Application
Git basics	Version control
uv	Environment and dependencies
pytest	Tests