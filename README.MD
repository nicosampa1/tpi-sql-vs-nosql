# Comparación práctica SQL vs NoSQL con una misma app (E-commerce)

Este proyecto es una Prueba de Concepto (PoC) desarrollada para evaluar y comparar el rendimiento, flexibilidad y diseño de arquitectura entre bases de datos relacionales (PostgreSQL) y no relacionales (MongoDB) utilizando el **Patrón Repositorio**.

## 🚀 Requisitos Previos
* Docker y Docker Compose
* Python 3.10+

## ⚙️ Instrucciones de Ejecución

**1. Levantar la Infraestructura (Bases de Datos)**
En la raíz del proyecto, ejecutar:
\`\`\`bash
docker-compose up -d
\`\`\`
*Esto levantará PostgreSQL (puerto 5432) y MongoDB (puerto 27017).*

**2. Iniciar el Backend**
Navegar a la carpeta `backend`, crear el entorno virtual, instalar dependencias y correr la API:
\`\`\`bash
cd backend
python -m venv venv
venv\Scripts\activate  # (En Windows)
pip install -r requirements.txt
python -m uvicorn main:app --reload
\`\`\`

## 🔄 Cómo cambiar entre SQL y NoSQL
La API utiliza PostgreSQL por defecto. Para cambiar la base de datos a MongoDB en tiempo real, apagar el servidor e inyectar la variable de entorno:

**En PowerShell (Windows):**
\`\`\`powershell
$env:DB_TYPE="NOSQL"
python -m uvicorn main:app --reload
\`\`\`

## 📌 Endpoints (Swagger UI)
Una vez iniciada la aplicación, ingresar a la documentación interactiva en:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)