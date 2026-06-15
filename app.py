from flask import Flask, jsonify, Response
from lxml import etree
import os

app = Flask(__name__)

ESTUDIANTES = {
    "EST001": {
        "nombre": "Jossely Aguirre",
        "programa": "Ingeniería de Sistemas",
        "correo_institucional": "jossely.aguirre@cecar.edu.co",
        "estado_academico": "Activo",
        "asignaturas": [
            "Integración de Soluciones Tecnológicas",
            "Arquitectura Empresarial",
            "Base de Datos II"
        ],
        "prioridad_bienestar": "media"
    },
    "EST002": {
        "nombre": "Ana Hoyos",
        "programa": "Administración de Empresas",
        "correo_institucional": "ana.hoyos@cecar.edu.co",
        "estado_academico": "Activo",
        "asignaturas": [
            "Gestión de Proyectos",
            "Analítica de Negocios"
        ],
        "prioridad_bienestar": "baja"
    }
}

TUTORES = {
    "Integración de Soluciones Tecnológicas": {
        "tutor_asignado": "Ing. Guillermo Hernandez",
        "horario_disponible": ["2026-06-18 18:00", "2026-06-19 19:00"],
        "modalidad": "virtual"
    },
    "Arquitectura Empresarial": {
        "tutor_asignado": "Ing. Laura Perez",
        "horario_disponible": ["2026-06-20 16:00"],
        "modalidad": "presencial"
    },
    "Base de Datos II": {
        "tutor_asignado": "Ing. Carlos Ruiz",
        "horario_disponible": ["2026-06-18 15:00"],
        "modalidad": "virtual"
    }
}


def xml_response(root):
    return Response(
        etree.tostring(root, pretty_print=True, xml_declaration=True, encoding="UTF-8"),
        mimetype="application/xml"
    )


@app.get("/")
def home():
    return jsonify({
        "servicio": "Sistemas Institucionales Simulados - CECAR",
        "endpoints": [
            "/academico/estudiante/<codigo>",
            "/gestion-estudiantil/estudiante/<codigo>",
            "/tutorias/asignatura/<asignatura>",
            "/bienestar/estudiante/<codigo>"
        ]
    })


@app.get("/academico/estudiante/<codigo>")
def sistema_academico(codigo):
    estudiante = ESTUDIANTES.get(codigo)
    if not estudiante:
        return jsonify({"mensaje": "Estudiante no encontrado"}), 404

    root = etree.Element("academico")
    etree.SubElement(root, "codigo_estudiante").text = codigo
    etree.SubElement(root, "nombre_estudiante").text = estudiante["nombre"]
    etree.SubElement(root, "programa").text = estudiante["programa"]
    asignaturas = etree.SubElement(root, "asignaturas")
    for materia in estudiante["asignaturas"]:
        etree.SubElement(asignaturas, "asignatura").text = materia
    return xml_response(root)


@app.get("/gestion-estudiantil/estudiante/<codigo>")
def sistema_gestion_estudiantil(codigo):
    estudiante = ESTUDIANTES.get(codigo)
    if not estudiante:
        return jsonify({"mensaje": "Estudiante no encontrado"}), 404

    root = etree.Element("gestion_estudiantil")
    etree.SubElement(root, "codigo_estudiante").text = codigo
    etree.SubElement(root, "correo_institucional").text = estudiante["correo_institucional"]
    etree.SubElement(root, "estado_academico").text = estudiante["estado_academico"]
    return xml_response(root)


@app.get("/tutorias/asignatura/<path:asignatura>")
def sistema_tutorias(asignatura):
    tutor = TUTORES.get(asignatura)
    if not tutor:
        return jsonify({
            "asignatura": asignatura,
            "tutor_asignado": "Coordinación por asignar",
            "horario_disponible": [],
            "modalidad": "virtual"
        })
    return jsonify({"asignatura": asignatura, **tutor})


@app.get("/bienestar/estudiante/<codigo>")
def sistema_bienestar(codigo):
    estudiante = ESTUDIANTES.get(codigo)
    if not estudiante:
        return jsonify({"mensaje": "Estudiante no encontrado"}), 404

    return jsonify({
        "codigo_estudiante": codigo,
        "prioridad": estudiante["prioridad_bienestar"],
        "acompanamiento_psicosocial": estudiante["prioridad_bienestar"] in {"alta", "media"}
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 4000))
    app.run(host="0.0.0.0", port=port, debug=True)
