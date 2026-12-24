from ast import List
from pathlib import Path
import json
import logging
from unittest.mock import Base
import click
from idna import decode
from mypy.util import json_loads
from pydantic.v1 import EmailStr


data_path = Path(__file__).resolve().parents[3] / "data" / "week_1.json"
log_path = Path(__file__).resolve().parents[3] / "data" / "logs.log"




#	Task	Requirements
# 1	File handling	Read JSON using pathlib
# 2	Validation	Require id, name, email, age
# 3	Type checking	ID and age must be integers; reject booleans
# 4	Normalization	Strip whitespace, lowercase names and emails
# 5	Validation rules	Email must contain @; age must be positive
# 6	Export	Save valid records as JSONL
# 7	Logging	Log accepted and skipped records
# 8	Configuration	Read input/output paths from environment variables
# 9	Exceptions	Handle missing files, invalid JSON and permission errors
# 10	CLI	Accept input and output paths through command-line arguments


from pydantic import BaseModel, Field, field_validator
from typing import Annotated, Literal
from uuid import UUID, uuid4
import json


class Address_pd(BaseModel):
    city : str
    street : str | None = None
    zip : int | str | None = None


class Profile_pd(BaseModel):
    name : str
    surname : str | None = None
    user_name : None | str = None
    email : Annotated[str, Field(min_length=3, max_length=30)]
    age : Annotated[int, Field(gt=17, le=100)]
    
    @field_validator("email")
    def validate_mail(cls, email : str) -> str:
        email=email.strip().lower()
        email=("".join(email.split()))
        if not email.count('@') == 1:
            raise ValueError("Email not valid")
        return email

    @field_validator("user_name")
    def validate_user_name(cls, usr : str) -> str:
        if not usr.isalnum():
            raise ValueError("Invalid Useer name")
        return usr.lower()

class Orders_pd(BaseModel):
    order_id : str #UUID = Field(default_factory=uuid4)
    order_total : float
    currency : Literal["USD", "GBP", "GEL", "EUR" ]


class data_creation(BaseModel):
    id : int #UUID = Field(default_factory=uuid4)
    profile : Profile_pd
    address : Address_pd | None
    roles : list
    orders : list[Orders_pd] = Field(default_factory=list)

    @field_validator("roles")
    def validate_role(cls, roles : list) -> list:
        roles_list=[]
        for rl in roles:
            rl=rl.strip().lower()
            if not rl.isalpha() or not rl.isascii():
                raise ValueError("Invalid role name, Please enter valid value")
            roles_list.append(rl)
        return roles_list

def file_handeler(
    data_to_check : Path
        ):


    if not data_to_check.exists():
        raise FileNotFoundError("File not exists")

    with open(data_to_check, 'r', encoding='utf-8') as f:
        file = json.load(f)
        for line in file:


            data = data_creation.model_validate(line)

            print(data.model_dump_json(indent=4))


if __name__=="__main__":
    file_handeler(data_path)