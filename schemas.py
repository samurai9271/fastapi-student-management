
from pydantic import BaseModel, Field, ConfigDict

class Student(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=16, le=100)
    course: str = Field(min_length=2, max_length=50)
