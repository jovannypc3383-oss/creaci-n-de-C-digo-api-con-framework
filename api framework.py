from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de datos temporal
productos = [
    {"id": 1, "nombre": "Celular", "precio": 300},
    {"id": 2, "nombre": "Audífonos", "precio": 50}
]

# Obtener productos
@app.route('/api/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

# Obtener un producto por ID
@app.route('/api/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    for producto in productos:
        if producto["id"] == id:
            return jsonify(producto)
    return jsonify({"mensaje": "Producto no encontrado"}), 404

# Agregar producto
@app.route('/api/productos', methods=['POST'])
def agregar_producto():
    nuevo = request.get_json()

    nuevo_producto = {
        "id": len(productos) + 1,
        "nombre": nuevo["nombre"],
        "precio": nuevo["precio"]
    }

    productos.append(nuevo_producto)

    return jsonify(nuevo_producto), 201

# Actualizar producto
@app.route('/api/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):

    datos = request.get_json()

    for producto in productos:
        if producto["id"] == id:
            producto["nombre"] = datos["nombre"]
            producto["precio"] = datos["precio"]
            return jsonify(producto)

    return jsonify({"mensaje": "Producto no encontrado"}), 404

# Eliminar producto
@app.route('/api/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):

    for producto in productos:
        if producto["id"] == id:
            productos.remove(producto)
            return jsonify({"mensaje": "Producto eliminado"})

    return jsonify({"mensaje": "Producto no encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)