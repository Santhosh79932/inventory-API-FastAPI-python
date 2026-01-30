from sqlalchemy import Column , String , Integer ,Float 
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class product(Base):

    __tablename__ = "Products"

    id = Column(Integer,primary_key = True ,index=True)
    name = Column(String(100))
    description = Column(String(255))
    price = Column(Float)
    quantity = Column(Integer)
