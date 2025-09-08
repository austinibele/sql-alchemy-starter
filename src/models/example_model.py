from typing import Optional
from sqlmodel import SQLModel, Field

class ExampleModel(SQLModel, table=True):
    __tablename__ = 'examples'
    
    id: Optional[int] = Field(default=None, primary_key=True)
    example: str = Field(index=True)


