Descripción del proyecto

Programa realizado bajo el framework Flask con la librería Ariadne para 
la implementación dela estructura básica de GraphQL.

Creación del entorno virtual

# Crear entorno
python -m venv venv

# Activar entorno en Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Habilitar ejecución de scripts en windows
Set-ExecutionPolicy RemoteSigned
# Si se quieres cambiar la política del sistema completo
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

