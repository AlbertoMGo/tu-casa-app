from flask import Flask, render_template, request
import csv, os
from datetime import datetime

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/servicios")
def servicios():
    return render_template("servicios.html")

@app.route("/enviar", methods=["POST"])
def enviar():
    servicio = request.form["servicio"]
    descripcion = request.form["descripcion"]
    direccion = request.form["direccion"]
    telefono = request.form["telefono"]
    foto = request.files["foto"]

    foto_filename = ""
    if foto and foto.filename:
        foto_filename = datetime.now().strftime("%Y%m%d%H%M%S_") + foto.filename
        foto.save(os.path.join(UPLOAD_FOLDER, foto_filename))

    with open("cotizaciones.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), servicio, descripcion, direccion, telefono, foto_filename])

    return render_template("gracias.html", telefono=telefono)

if __name__ == "__main__":
    app.run(debug=True)
