from flask import Flask, request, jsonify
from ariadne import QueryType, make_executable_schema
from ariadne.explorer import ExplorerGraphiQL
from ariadne.graphql import graphql_sync

# Definición del esquema GraphQL (typeDefs)
# Se definen los tipos, consultas (Query)
type_defs = """
    type Query {
        hello(name: String = "Mundo"): String!
    }
"""

# Resolvers de las consultas (Query)
query = QueryType()

@query.field("hello")
def resolve_hello(_, info, name="Mundo"):
    """
    Retorna un saludo personalizado.
    """
    return f"¡Hola, {name}!"

# Creación del esquema ejecutable de GraphQL
schema = make_executable_schema(type_defs, query)

app = Flask(__name__)

# Endpoint único de GraphQL
# Maneja tanto consultas (GET) como ejecuciones (POST)
@app.route("/graphql", methods=["GET", "POST"])
def graphql_server():
    # Muestra la interfaz GraphiQL en el navegador
    if request.method == "GET":
        return ExplorerGraphiQL().html(None)

    # Ejecuta la consulta GraphQL enviada por el cliente
    data = request.get_json()
    success, result = graphql_sync(
        schema,
        data,
        context_value=request,
        debug=True
    )

    return jsonify(result), 200 if success else 400

@app.route("/")
def index():
    return 'Ve a <a href="/graphql">/graphql</a> para acceder a GraphiQL y probar la API GraphQL.'

if __name__ == "__main__":
    app.run(debug=True)
