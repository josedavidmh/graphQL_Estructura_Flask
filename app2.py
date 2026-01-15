# Importación de Flask para crear el servidor web
# request permite acceder a los datos enviados por el cliente
# jsonify convierte la respuesta a formato JSON
from flask import Flask, request, jsonify

# Importaciones de Ariadne para trabajar con GraphQL
# QueryType y MutationType permiten definir resolvers para consultas y mutaciones
# make_executable_schema crea el esquema ejecutable de GraphQL
from ariadne import QueryType, MutationType, make_executable_schema

# ExplorerGraphiQL proporciona la interfaz visual para probar consultas GraphQL
from ariadne.explorer import ExplorerGraphiQL

# graphql_sync ejecuta las consultas GraphQL de forma síncrona
from ariadne.graphql import graphql_sync


# Data de ejemplo
productos = [
    {"id": 1, "nombre": "Manzana", "precio": 1500},
    {"id": 2, "nombre": "Banano", "precio": 1200},
    {"id": 3, "nombre": "Tomate", "precio": 1800},
]

# Definición del esquema GraphQL (typeDefs)
# Se definen los tipos, consultas (Query) y mutaciones (Mutation)
type_defs = """
    # Tipo Producto con sus atributos
    type Producto {
        id: Int!
        nombre: String!
        precio: Float!
    }

    # Consultas disponibles en la API GraphQL
    type Query {
        listarProductos: [Producto!]!
        productoPorId(id: Int!): Producto
    }

    # Mutaciones disponibles para modificar datos
    type Mutation {
        crearProducto(nombre: String!, precio: Float!): Producto
    }
"""

# Resolvers de las consultas (Query)
query = QueryType()

# Resolver para listar todos los productos
@query.field("listarProductos")
def resolve_listar_productos(_, info):
    return productos

# Resolver para consultar un producto por su ID
@query.field("productoPorId")
def resolve_producto_por_id(_, info, id):
    return next((p for p in productos if p["id"] == id), None)

# Resolvers de las mutaciones (Mutation)
mutation = MutationType()

# Resolver para crear un nuevo producto
@mutation.field("crearProducto")
def resolve_crear_producto(_, info, nombre, precio):
    # Se crea un nuevo producto con un ID incremental
    nuevo = {
        "id": len(productos) + 1,
        "nombre": nombre,
        "precio": precio
    }
    # Se agrega el producto a la lista
    productos.append(nuevo)
    return nuevo

# Creación del esquema ejecutable de GraphQL
schema = make_executable_schema(type_defs, query, mutation)

# Configuración de la aplicación Flask
app = Flask(__name__)

# Endpoint único de GraphQL
# Maneja tanto consultas (GET) como ejecuciones (POST)
@app.route("/graphql", methods=["GET", "POST"])
def graphql_server():
    # Si se accede por GET, se muestra la interfaz GraphiQL
    if request.method == "GET":
        return ExplorerGraphiQL().html(None)

    # Si se accede por POST, se ejecuta la consulta GraphQL
    data = request.get_json()
    success, result = graphql_sync(
        schema,
        data,
        context_value=request,
        debug=True
    )
    # Se retorna la respuesta en formato JSON
    return jsonify(result), 200 if success else 400

@app.route("/")
def index():
    return 'Ve a <a href="/graphql">/graphql</a> para acceder a GraphiQL y probar la API GraphQL.'

if __name__ == "__main__":
    # Se ejecuta la aplicación en modo depuración
    app.run('0.0.0.0',port=5000,debug=True)
