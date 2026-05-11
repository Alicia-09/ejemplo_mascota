from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

# Conexion MongoDB
cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["mascota_virtual"]
mascotas = db["mascotas"]

# Pantalla inicio
@app.route("/")
def inicio():
    return render_template("index.html")


# Crear mascota
@app.route("/crear", methods=["POST"])
def crear():

    nombre = request.form["nombre"]

    nueva_mascota = {
        "nombre": nombre,
        "hambre": 50
    }

    mascotas.insert_one(nueva_mascota)

    return redirect("/mascota")


# Mostrar mascota
@app.route("/mascota")
def mascota():

    mascota = mascotas.find_one()

    nuevo_hambre = mascota["hambre"] - 5

    if nuevo_hambre < 0:
        nuevo_hambre = 0

    mascotas.update_one(
        {"_id": mascota["_id"]},
        {"$set": {"hambre": nuevo_hambre}}
    )

    mascota["hambre"] = nuevo_hambre

    return render_template(
        "mascota.html",
        mascota=mascota
    )


# Darle de comer
@app.route("/comer")
def comer():

    mascota = mascotas.find_one()

    nuevo_hambre = mascota["hambre"] + 10

    if nuevo_hambre > 100:
        nuevo_hambre = 100

    mascotas.update_one(
        {"_id": mascota["_id"]},
        {"$set": {"hambre": nuevo_hambre}}
    )

    return redirect("/mascota")


if __name__ == "__main__":
    app.run(debug=True)