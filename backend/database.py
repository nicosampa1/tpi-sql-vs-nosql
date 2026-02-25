from sqlalchemy import create_engine, Column, Integer, String, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pymongo import MongoClient

# --- Configuración PostgreSQL ---
# La URL de conexión coincide con los datos de tu docker-compose.yml
SQLALCHEMY_DATABASE_URL = "postgresql://root:rootpassword@localhost:5432/ecommerce_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Definimos cómo se va a ver la tabla en SQL. 
# Nota para la defensa: Tuvimos que usar una columna JSON para poder 
# simular el comportamiento dinámico que NoSQL trae por defecto.
class ProductSQL(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    category = Column(String)
    attributes = Column(JSON, default={})

# --- Configuración MongoDB ---
MONGO_URL = "mongodb://root:rootpassword@localhost:27017/"
mongo_client = MongoClient(MONGO_URL)
mongo_db = mongo_client["ecommerce_db"]
mongo_collection = mongo_db["products"]