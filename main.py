from flask import Flask, render_template, request

app = Flask(__name__)

# ----------- RUTA MENÚ PRINCIPAL ----------- #
@app.route("/")
def index():
    return render_template("index.html")


# ----------- EJERCICIO 1 (PINTURAS) ----------- #
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        tarros = int(request.form["tarros"])

        precio_tarro = 9000
        total_sin_descuento = tarros * precio_tarro

        # Lógica de descuentos
        if 18 <= edad <= 30:
            porcentaje_descuento = 15
        elif edad > 30:
            porcentaje_descuento = 25
        else:
            porcentaje_descuento = 0

        descuento = total_sin_descuento * (porcentaje_descuento / 100)
        total_con_descuento = total_sin_descuento - descuento

        return render_template(
            "resultado_ej1.html",
            nombre=nombre,
            edad=edad,
            tarros=tarros,
            total_sin_descuento=total_sin_descuento,
            porcentaje_descuento=porcentaje_descuento,
            total_con_descuento=total_con_descuento
        )

    return render_template("ejercicio1.html")


# ----------- EJERCICIO 2 (LOGIN) ----------- #
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        usuario = request.form["usuario"].strip().lower()
        contrasena = request.form["contrasena"].strip()

        if usuario == "juan" and contrasena == "admin":
            mensaje = "Bienvenido administrador juan"
        elif usuario == "pepe" and contrasena == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

        return render_template("resultado_ej2.html", mensaje=mensaje)

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)