'''
Task 7 — Production-Style Error Handling
Difficulty: Hard

Build a CLI application that processes JSONL files.

Requirements:
- Accept an input file path.
- Process records one by one.
- Skip malformed records.
- Track the number of successful and failed records.
- Log errors with the record number.
- Stop processing if the input file cannot be opened.
- Save valid records to an output file.
- Create a custom exception for invalid records.
'''




from mypy.util import json_dumps
from pydantic import BaseModel, field_validator, Field
from typing import Annotated
import logging
from pathlib import Path
import click
import datetime
import json
from pydantic import ValidationError
import os





LOG_DIR = Path(__file__).resolve().parent / "logs.log"
LOG_DIR.touch(exist_ok=True)

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
    handlers=[
        logging.FileHandler(LOG_DIR, encoding='utf-8'),
        logging.StreamHandler()
    ]
)

def get_logger(name : str):# -> logging.Logger:
    return logging.getLogger(name)


logger=get_logger(Path(__file__).name)



@click.command('file_handling')
@click.option('--file', required = True, help = 'Input file directory')
@click.option('--save_loc', required = True, help = 'Input save path directory')
def read_file(file : Path, 
              save_loc : Path
              ) -> None:
    '''
    The functions reads the file da validates the data if they meet the given requirements

    :param file_dir: reads the given file path which must be jsonl formated
    
    '''

    file = Path(file)
    class InvalidFileTypeError(Exception):
        pass
    class EmptyFileError(Exception):
        pass
    class CorruptedFileError(Exception):
        pass


    class data_validation(BaseModel):
        date : datetime.datetime
        max_temp : Annotated[float, Field(ge=-20, le=40)]
        min_temp : Annotated[float, Field(ge=0, le=100)]
        rain_probability : Annotated[float, Field(ge=0, le=50)]
        wind_10m : Annotated[float, Field(ge=0, le=300)]

    '''File hanlding tools'''

    try:
        if not file.exists():
            raise FileNotFoundError(f'File {Path(file)} not found')

        if not file.suffix.lower() == '.jsonl':
            raise InvalidFileTypeError(f"Invalid file type {file.suffix.lower()}. Function expects JSONL type formated file")

        if file.stat().st_size == 0:
            raise EmptyFileError(f'Empthy file')

    except FileNotFoundError as e:
        logger.error(e) 
    except InvalidFileTypeError as e:
        logger.error(e) 
    except EmptyFileError as e:
        logger.info(e) 

    with open(save_loc, 'a', encoding='utf-8') as valid_data_file:
        with open(file, 'r', encoding='utf-8') as fl:   
            valid_records : list[data_validation] = []
            for line_num, line_data in enumerate(fl):
                try:

                    line_data = json.loads(line_data)

                    try:
                        validated_data = data_validation.model_validate(line_data)
                        valid_data_file.write(validated_data.model_dump_json() + '\n')
                        
                    except ValidationError as e:
                        errors = e.errors(include_url=False)
                        logging.warning({"error" : errors,"line_number": line_num})

        
                except json.JSONDecodeError as e:
                    logging.error(e)

                except Exception as e:
                    logging.error(f"Unclasified type of error: {e}")

    







if __name__=="__main__":
    read_file()






