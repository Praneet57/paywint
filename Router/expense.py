from fastapi import APIRouter,Depends
from schemas import Expense as schema_expense
from model import Expences as expense_model
from sqlalchemy.orm import Session
from database import get_db



router=APIRouter(prefix="/expense")

@router.post("/")
def create_Expences(expences:schema_expense,db :Session=Depends(get_db)):
    create_expense = expense_model(name=expences.name,amount=expences.amount,category=expences.category)
    db.add(create_expense)
    db.commit()
    return expences
    