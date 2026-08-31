from fastapi import FastAPI
from Router.expense import router
from database import engine
import model 
from database import engine

app=FastAPI()

model.Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def expense():
    return {"message":"my expenses"}