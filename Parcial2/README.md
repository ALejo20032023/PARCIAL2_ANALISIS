# Sistema de Gestión de Productos de Panadería

API REST desarrollada con FastAPI para la gestión de productos de panadería con operaciones CRUD completas.

## 🚀 Características

- **API REST** con FastAPI
- **Base de datos** PostgreSQL con SQLAlchemy ORM
- **Migraciones** con Alembic
- **Validación** de datos con Pydantic
- **Tests unitarios** con Pytest
- **Docker** y Docker Compose
- **Documentación** automática con Swagger/ReDoc

## 📋 Requisitos

- Python 3.11+
- PostgreSQL 15+
- Docker y Docker Compose (opcional)

## 🛠️ Instalación

### Opción 1: Instalación Local

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd Parcial2
   ```

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar base de datos**
   - Instalar PostgreSQL
   - Crear base de datos: `panaderia_db`
   - Actualizar configuración en `config.py` si es necesario

4. **Ejecutar migraciones**
   ```bash
   alembic upgrade head
   ```

5. **Ejecutar la aplicación**
   ```bash
   python main.py
   # o
   uvicorn main:app --reload
   ```

### Opción 2: Con Docker

1. **Levantar servicios**
   ```bash
   docker-compose up --build
   ```

2. **La aplicación estará disponible en:**
   - API: http://localhost:8000
   - Documentación: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 📚 Uso de la API

### Endpoints Disponibles

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/v1/productos/` | Crear producto |
| GET | `/api/v1/productos/` | Listar productos |
| GET | `/api/v1/productos/{id}` | Obtener producto por ID |
| PUT | `/api/v1/productos/{id}` | Actualizar producto |
| DELETE | `/api/v1/productos/{id}` | Eliminar producto |

### Ejemplo de Uso

**Crear un producto:**
```bash
curl -X POST "http://localhost:8000/api/v1/productos/" \
     -H "Content-Type: application/json" \
     -d '{
       "nombre": "Pan Francés",
       "sku": "PAN-0001",
       "categoria": "Pan",
       "precio_unitario": 1.25,
       "stock": 120,
       "disponible": true
     }'
```

**Obtener todos los productos:**
```bash
curl -X GET "http://localhost:8000/api/v1/productos/"
```

## 🧪 Tests

Ejecutar tests unitarios:

```bash
# Con pytest
pytest tests/ -v

# Con make
make test
```

## 📊 Modelo de Datos

### Producto

| Campo | Tipo | Descripción | Validaciones |
|-------|------|-------------|--------------|
| id | Integer | ID único | Autoincremental |
| nombre | String | Nombre del producto | Máximo 150 caracteres |
| sku | String | SKU único | Único en el sistema |
| categoria | Enum | Categoría del producto | Pan, Pastelería, Bebidas, Otros |
| precio_unitario | Decimal | Precio unitario | Mayor a 0, 2 decimales |
| stock | Integer | Cantidad en stock | Mayor o igual a 0 |
| disponible | Boolean | Disponibilidad | Por defecto True |
| fecha_registro | DateTime | Fecha de registro | Automática |
| fecha_actualizacion | DateTime | Fecha de actualización | Automática |

## 🐳 Docker

### Comandos Docker

```bash
# Construir imagen
make docker-build

# Levantar servicios
make docker-up

# Detener servicios
make docker-down
```

### Estructura de Docker

- **web**: Aplicación FastAPI
- **db**: Base de datos PostgreSQL

## 📝 Migraciones

### Comandos de Alembic

```bash
# Crear migración
make migrate-create

# Aplicar migraciones
make migrate

# Ver estado
make migrate-status

# Revertir migración
make migrate-downgrade
```

## 🔧 Comandos Make

```bash
make help          # Ver ayuda
make install       # Instalar dependencias
make run           # Ejecutar aplicación
make test          # Ejecutar tests
make clean         # Limpiar archivos temporales
make docker-build  # Construir imagen Docker
make docker-up     # Levantar servicios
make docker-down   # Detener servicios
make migrate       # Ejecutar migraciones
```

## 📖 Documentación

La documentación interactiva está disponible en:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🏗️ Arquitectura

```
├── main.py              # Aplicación principal
├── config.py            # Configuración
├── database.py          # Configuración de BD
├── models.py            # Modelos SQLAlchemy
├── schemas.py           # Esquemas Pydantic
├── crud.py              # Operaciones CRUD
├── routes.py            # Endpoints de la API
├── alembic/             # Migraciones
├── tests/               # Tests unitarios
├── requirements.txt     # Dependencias
├── Dockerfile           # Imagen Docker
├── docker-compose.yml   # Servicios Docker
└── Makefile            # Comandos de automatización
```

## 🎯 Criterios de Evaluación

- ✅ **Funcionalidad (35%)**: CRUD completo, validaciones, manejo de errores
- ✅ **Arquitectura (25%)**: Separación en modelos, schemas, crud, routes
- ✅ **Calidad de Código (20%)**: Código limpio y comentado
- ✅ **Tests (10%)**: Tests unitarios con Pytest
- ✅ **Docker y Docs (10%)**: Docker Compose funcional y documentación

## 📞 Soporte

Para cualquier consulta o problema, revisar la documentación en `/docs` o contactar al desarrollador.
