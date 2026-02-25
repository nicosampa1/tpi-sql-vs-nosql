from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

# Modelo base para crear un producto (lo que recibe la API desde el cliente)
class ProductCreate(BaseModel):
    name: str
    price: float
    category: str
    # ACÁ ESTÁ LA TRAMPA PARA LA DEMO: 
    # Un diccionario libre. En MongoDB esto entra nativamente como un sub-documento.
    # En PostgreSQL nos va a obligar a usar un campo tipo JSON o armar tablas relacionales complejas.
    attributes: Optional[Dict[str, Any]] = Field(default_factory=dict)

# Modelo para devolver el producto (lo que responde la API hacia el cliente)
class ProductResponse(ProductCreate):
    id: str