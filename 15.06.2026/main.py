from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlmodel import Field, Session, SQLModel, create_engine, select

engine = create_engine("sqlite:///university.db")


class University(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    city: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)


def get_session():
    with Session(engine) as session:
        yield session


@app.get("/")
def root():
    return "Hello"


@app.post("/university")
def create_university(uni: University, session: Session = Depends(get_session)):
    session.add(uni)
    session.commit()
    session.refresh(uni)
    print(uni)


@app.get("/universities")
def list_universities(session: Session = Depends(get_session)):
    return session.exec(select(University)).first()
