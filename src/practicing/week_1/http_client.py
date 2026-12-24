# 3. Your tasks
# #	Task	Requirements
# 1	HTTP methods	Implement GET requests
# 2	Status codes	Handle 200, 400, 404 and 500 responses
# 3	Headers	Set appropriate request headers
# 4	API configuration	Store base URL in environment variables
# 5	Timeout	Every request must have a timeout
# 6	Retries	Retry failed requests up to 3 times
# 7	Rate limits	Respect HTTP 429 and Retry-After
# 8	Pagination	Retrieve records page by page using _page and _limit
# 9	Processing	Validate and normalize retrieved posts
# 10	Storage	Save collected data as JSON
# 11	Checkpoint	Remember the last successfully processed page
# 12	Logging	Log requests, failures, retries and collected records



from pathlib import Path
import json
import requests
from practicing.week_1.logg import get_logger
from pydantic import field_validator, BaseModel



logger=get_logger(Path(__file__).name)


data_path = Path(__file__).resolve().parents[1] /  "week_1" / "data" / "http.jsonl"
if not data_path.exists():
    data_path.touch(exist_ok=True)

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    timeout=10,
)

def http_status(response):
    for stat_code in [response.status_code]:
        if str(stat_code).startswith("2"):
            logger.info(f"Connection access, status code: {stat_code}")
            if stat_code in [203, 204]:
                logger.warning(f"Succesfull connection access, but information doesn't reached, status code {stat_code}")
                raise requests.HTTPError(f"Succesfull connection access, but --Non-Authoritative Information-- or --No Content-- ")
        
        else:
            logger.error(f"Invalid http attempt, status code: {stat_code}")
            raise AttributeError(f"Invalid connection, status code: {stat_code}")


class data_validation(BaseModel):
    userId : int
    id : int
    title : str

    @field_validator("userId")
    def user_id_pd(cls, id_data):
        if not id_data.is_integer() or id_data <= 0:
            logger.warning("User_ID is invalid")
            raise ValueError("Given USER_ID is invalid")
        return id_data

    @field_validator("id")
    def id_pd(cls, id_data):
        if not isinstance(id_data, int) or id_data <= 0:
            logger.warning("Data_ID is invalid")
            raise ValueError("Given USER_ID is invalid")
        return id_data



http_status(response=response)

with open(data_path, 'a', encoding='utf-8') as f:
    for line in response.json():
        line = data_validation.model_validate(line)
        line = line.model_dump_json()
        f.write(line + "\n")
