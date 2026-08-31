from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column

class Base(DeclarativeBase):
    pass

class Expences(Base):
    __tablename__="expences"
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[String]=mapped_column(String(100))
    amount:Mapped[int]
    category:Mapped[String]=mapped_column(String(100))
    
    