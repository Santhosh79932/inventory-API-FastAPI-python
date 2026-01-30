from fastapi import FastAPI , Depends
from fastapi.middleware.cors import CORSMiddleware
from models import product
from database import SessionLocal , engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:3000"] ,allow_methods=["*"])

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "welcome to max page"

def get_db():
    db = SessionLocal()
    try : 
        yield db
    finally : 
        db.close()

@app.get("/products")
def get_all_products(db : Session = Depends(get_db)):
    products = db.query(database_models.product).all()
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int ,db : Session = Depends(get_db)):
            products = db.query(database_models.product).filter(database_models.product.id == id).first()
            if products:
                 return products
            return "product not found"

@app.post("/products")
def add_product(product : product,db : Session = Depends(get_db)):
     db.add(database_models.product(**product.model_dump()))
     db.commit()
     return product
     
    

@app.put("/products/{id}")
def update_product(id : int,product:product,db : Session = Depends(get_db)):
            products = db.query(database_models.product).filter(database_models.product.id == id).first()
            if products:
                  products.name = product.name
                  products.description = product.description
                  products.price = product.price
                  products.quantity =product.quantity
                  db.commit()
                  return "product added sucessfully"
            else:
                return "product not found"

@app.delete("/products/{id}")
def delete_product(id:int,db : Session = Depends(get_db)):
    products = db.query(database_models.product).filter(database_models.product.id == id).first()
    if products :
          db.delete(products)
          db.commit()
          return "deleted"
    else:
        return "product not found"
    



    