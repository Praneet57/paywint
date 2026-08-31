from pydantic import BaseModel,EmailStr

class Expense(BaseModel):
    name:str
    amount:int
    category:str