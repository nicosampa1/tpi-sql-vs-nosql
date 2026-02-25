import os
from fastapi import FastAPI, Depends
from models import ProductCreate, ProductResponse
from repository import ProductRepository, PostgresRepository, MongoRepository
from database import engine, Base

# Esto crea la tabla en PostgreSQL automáticamente al iniciar
Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-commerce API - Comparativa SQL vs NoSQL")

# Esta función es el "switch" mágico. 
# Lee la variable de entorno y devuelve el repositorio correspondiente.
def get_repository() -> ProductRepository:
    db_type = os.getenv("DB_TYPE", "SQL")  # Por defecto arranca en SQL
    if db_type == "NOSQL":
        print("🟢 Usando MongoDB (NoSQL)")
        return MongoRepository()
    
    print("🔵 Usando PostgreSQL (SQL)")
    return PostgresRepository()

@app.post("/products/", response_model=ProductResponse)
def create_product(product: ProductCreate, repo: ProductRepository = Depends(get_repository)):
    return repo.create(product)

@app.get("/products/", response_model=list[ProductResponse])
def get_products(repo: ProductRepository = Depends(get_repository)):
    return repo.get_all()