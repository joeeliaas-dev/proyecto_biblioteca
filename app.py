from flask import Flask, jsonify, request

app = Flask(__name__)

# Repositorio temporal de datos
# Esto no representa persistencia de datos

libros = {
    101: {
        "id": 101, "titulo": "Clean Code", "autor": "Robert C.Martin", "disponible":True},
    102: {
        "id": 102, "titulo": "Python Crash", "autor": "Eric Mathius", "disponible":True},
    103: {
        "id": 103, "titulo": "Archicteture Patterns", "autor": "GoF", "disponible":False}
}

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API Rest de Biblioteca Universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros", # Muestra todos los libros
                "GET /libros/<id>", # Información de un libro
                "POST /libros", # Crear un nuevo libro
                "DELETE /libros/<id>" # Borrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)