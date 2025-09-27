# Arquitectura del Sistema

## Diagrama de Arquitectura

```mermaid
graph TB
    subgraph "Cliente"
        A[Usuario/Cliente HTTP]
    end
    
    subgraph "API Layer"
        B[FastAPI Application]
        C[Routes/Endpoints]
        D[Pydantic Schemas]
    end
    
    subgraph "Business Logic"
        E[CRUD Operations]
        F[Validations]
    end
    
    subgraph "Data Layer"
        G[SQLAlchemy ORM]
        H[PostgreSQL Database]
    end
    
    subgraph "Infrastructure"
        I[Docker Container]
        J[Alembic Migrations]
        K[Tests]
    end
    
    A --> B
    B --> C
    C --> D
    C --> E
    E --> F
    E --> G
    G --> H
    B --> I
    J --> H
    K --> B
```

## Flujo de Datos

1. **Cliente** envía request HTTP
2. **FastAPI** recibe y valida con **Pydantic Schemas**
3. **Routes** procesan el endpoint
4. **CRUD Operations** ejecutan lógica de negocio
5. **SQLAlchemy ORM** interactúa con **PostgreSQL**
6. **Response** se devuelve al cliente

## Componentes

- **main.py**: Aplicación principal FastAPI
- **models.py**: Modelos de base de datos SQLAlchemy
- **schemas.py**: Esquemas de validación Pydantic
- **crud.py**: Operaciones CRUD
- **routes.py**: Endpoints de la API
- **database.py**: Configuración de base de datos
- **config.py**: Configuración de la aplicación
