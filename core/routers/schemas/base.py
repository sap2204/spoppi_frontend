from pydantic import BaseModel


class BaseSchemaIn(BaseModel):
    limit: int = 100
    offset: int = 0
