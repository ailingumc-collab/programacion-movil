from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "programacion_movil"

# Preguntas
preguntas = {
    "normas": [
        {
            "pregunta": "¿Cuántas faltas máximo puedes tener?",
            "respuesta": "3"
        },
        {
            "pregunta": "¿Es obligatorio respetar los horarios?",
            "respuesta": "si"
        }
    ],
    "notas": [
        {
            "pregunta": "¿Qué porcentaje vale el Proyecto Integrador en el 3er parcial?",
            "respuesta": "50"
        },
        {
            "pregunta": "¿La evidencia de conocimiento vale 40% en los dos primeros parciales?",
            "respuesta": "si"
        }
    ],
    "skills": [
        {
            "pregunta": "¿La materia busca desarrollar aplicaciones móviles?",
            "respuesta": "si"
        },
        {
            "pregunta": "¿Se diseñan interfaces de usuario en esta materia?",
            "respuesta": "si"
        }
    ],
    "lineaTiempo": [
        {
            "pregunta": "¿En qué mes es el examen final?",
            "respuesta": "agosto"
        },
        {
            "pregunta": "¿El segundo parcial es en julio?",
            "respuesta": "si"
        }
    ]
}


# Página principal
@app.route("/")
def inicio():

    progreso = session.get("progreso", [])

    return render_template(
        "index.html",
        progreso=progreso
    )

# Ruta general para manejar todas las secciones
@app.route("/seccion/<nombre>", methods=["GET", "POST"])
def seccion(nombre):
    progreso = session.get("progreso", [])
    # Validar desbloqueo
    # lista para controlar el orden de desbloqueo
    orden = ["normas", "notas", "skills", "lineaTiempo"]
    indice = orden.index(nombre)

    if indice > 0:
        anterior = orden[indice - 1]

        if anterior not in progreso:
            return redirect(url_for("inicio"))

    mensaje = ""

    if request.method == "POST":
        r1 = request.form.get("r1", "").lower()
        r2 = request.form.get("r2", "").lower()
        check = request.form.get("check")

        correcta1 = r1 == preguntas[nombre][0]["respuesta"]
        correcta2 = r2 == preguntas[nombre][1]["respuesta"]

        # Validar respuestas y checkbox
        if correcta1 and correcta2 and check:
            if nombre not in progreso:
                progreso.append(nombre)

            session["progreso"] = progreso

            # mensaje de éxito para mostrar en la página principal
            session["mensaje_exito"] = "respuestas registradas correctamente"
            return redirect(url_for("inicio"))
        else:
            mensaje = "revisa tus respuestas y marca el Check de Compromiso"


    # carga la plantilla de la seccion correspondiente
    return render_template(
        f"{nombre}.html",
        preguntas=preguntas[nombre],
        mensaje=mensaje,
        progreso=progreso
    )

if __name__ == "__main__":
    app.run(debug=True)