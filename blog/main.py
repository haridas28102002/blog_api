from fastapi import FastAPI
from . import schemas
from .database import sessionLocal, engine
from . import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def index():
    db = sessionLocal()
    if db:
        return {"database": "connected"}
    else:
        return {"database": "not connected"}


def init_db():
    db = sessionLocal()

    count = db.query(database_models.Product).count

    if count == 0:
        db.add(
            database_models.Product(
                name="Sample Product",
                description="This is a sample product",
                price=9.99,
                quantity=100,
            )
        )
        db.commit()


init_db()


@app.post("/blog")
def create(request: schemas.Blog):
    # return {"title": request.title, "body": request.body}
    return request
