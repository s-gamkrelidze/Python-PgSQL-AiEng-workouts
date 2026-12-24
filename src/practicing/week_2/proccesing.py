from pathlib import Path
import requests
import time
from practicing.week_2.cleint import validator, response_request, get_logger


logger = get_logger(Path(__file__).name)


data_path = Path(__file__).resolve().parent / "json_data.jsonl"
if not data_path.exists():
    data_path.touch(exist_ok=True)




def responce_procesing(MAX_ATTEMPT=10):
   
    for attempt in range(MAX_ATTEMPT):

        try: 

            respon = response_request()

            respon.raise_for_status()

            try:
                validated_data = [
                    validator.model_validate(line) for line in
                    respon.json()
                    ]
            except AttributeError as e:
                logger.error(f"Validaitons errror occured, {e}")
                raise

            with open(data_path, 'a', encoding='utf-8') as file:
                for line in validated_data:
                    file.write(line.model_dump_json() + "\n")
            print("Data was appended succesfully")
            logger.info("Data was parsed succesfully")
            break

        
        except requests.HTTPError as e:
            print(f"Link respon failed, {e}")
            stat_code = respon.status_code #type: ignore
            if stat_code not in (500, 502, 503, 504):
                
                logger.warning(f"Connections had an issue {e}")
                raise

            if attempt == MAX_ATTEMPT -1:
                logger.warning(f'Connections had issue, {e}, it attempted {attempt} times')
                raise

            time.sleep(2)


