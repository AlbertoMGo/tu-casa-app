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


@app.route("/admin/cotizaciones")
def ver_cotizaciones():
    cotizaciones = []
    import csv
    try:
        with open("cotizaciones.csv", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                cotizaciones.append(row)
    except FileNotFoundError:
        cotizaciones = []
    return render_template("admin_cotizaciones.html", cotizaciones=cotizaciones)

from flask import send_file

@app.route("/admin/descargar_csv")
def descargar_csv():
    return send_file("cotizaciones.csv", as_attachment=True)
import zipfile
import io

@app.route("/admin/descargar_zip")
def descargar_zip():
    import zipfile, io

    memoria = io.BytesIO()
    with zipfile.ZipFile(memoria, "w") as z:
        # Agregar el CSV en la raíz
        if os.path.exists("cotizaciones.csv"):
            z.write("cotizaciones.csv", arcname="cotizaciones.csv")

        # Agregar fotos en la carpeta "fotos/"
        uploads_folder = os.path.join("static", "uploads")
        if os.path.exists(uploads_folder):
            for archivo in os.listdir(uploads_folder):
                ruta = os.path.join(uploads_folder, archivo)
                if os.path.isfile(ruta):
                    z.write(ruta, arcname=f"fotos/{archivo}")

    memoria.seek(0)
    return send_file(memoria, as_attachment=True, download_name="cotizaciones_y_fotos.zip")



if __name__ == "__main__":
    app.run(debug=True)
