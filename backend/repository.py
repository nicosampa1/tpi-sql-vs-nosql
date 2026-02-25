from abc import ABC, abstractmethod
from typing import List
from models import ProductCreate, ProductResponse
from database import SessionLocal, ProductSQL, mongo_collection

# El "molde" que ambas bases de datos deben respetar
class ProductRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[ProductResponse]:
        pass

    @abstractmethod
    def create(self, product: ProductCreate) -> ProductResponse:
        pass

# Implementación para SQL (PostgreSQL)
class PostgresRepository(ProductRepository):
    def __init__(self):
        self.db = SessionLocal()

    def get_all(self) -> List[ProductResponse]:
        products = self.db.query(ProductSQL).all()
        return [ProductResponse(
            id=str(p.id), 
            name=p.name, 
            price=p.price, 
            category=p.category, 
            attributes=p.attributes
        ) for p in products]

    def create(self, product: ProductCreate) -> ProductResponse:
        db_product = ProductSQL(
            name=product.name,
            price=product.price,
            category=product.category,
            attributes=product.attributes
        )
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return ProductResponse(
            id=str(db_product.id),
            name=db_product.name,
            price=db_product.price,
            category=db_product.category,
            attributes=db_product.attributes
        )

# Implementación para NoSQL (MongoDB)
class MongoRepository(ProductRepository):
    def get_all(self) -> List[ProductResponse]:
        products = mongo_collection.find()
        return [ProductResponse(
            id=str(p["_id"]),
            name=p["name"],
            price=p["price"],
            category=p["category"],
            attributes=p.get("attributes", {})
        ) for p in products]

    def create(self, product: ProductCreate) -> ProductResponse:
        # Convertimos el modelo Pydantic a un diccionario de Python
        product_dict = product.model_dump()
        result = mongo_collection.insert_one(product_dict)
        return ProductResponse(
            id=str(result.inserted_id),
            name=product.name,
            price=product.price,
            category=product.category,
            attributes=product.attributes
        )