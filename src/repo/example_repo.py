# ORM repository stub for examples

from sqlmodel import Session
from src.models.example_model import ExampleModel

class ExampleOrmRepo:
    def __init__(self, session: Session | None = None):
        self.session = session

    def create_example(self, example: ExampleModel):
        with self.session as session:
            session.add(example)
            session.commit()
            return example

    def get_example(self, example_id: int):
        with self.session as session:
            return session.get(ExampleModel, example_id)