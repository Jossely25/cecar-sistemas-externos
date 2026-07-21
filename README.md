# CECAR Sistemas Externos API

## Descripción

**CECAR Sistemas Externos API** es un proyecto desarrollado en **Python** utilizando **Flask** para exponer servicios REST que permiten la integración de sistemas externos con aplicaciones institucionales de la **Corporación Universitaria del Caribe (CECAR)**.

La aplicación ofrece una base ligera y escalable para la comunicación entre aplicaciones mediante servicios HTTP y el intercambio de información en formato JSON.

---

## Objetivos

- Desarrollar una API REST utilizando Flask.
- Facilitar la integración entre aplicaciones externas.
- Implementar servicios accesibles mediante HTTP.
- Proporcionar una base para proyectos de interoperabilidad.

---

## Tecnologías utilizadas

- Python 3
- Flask
- REST API
- JSON
- Gunicorn
- Render

---

## Estructura del proyecto

```
cecar-sistemas-externos/
│
├── app.py              # Aplicación principal Flask
├── requirements.txt    # Dependencias del proyecto
├── Procfile            # Configuración para despliegue
└── README.md
```

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/USUARIO/cecar-sistemas-externos.git

cd cecar-sistemas-externos
```

### 2. Crear un entorno virtual (opcional)

```bash
python -m venv venv
```

Activar el entorno:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

---

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Ejecutar la aplicación

```bash
python app.py
```

La API estará disponible en:

```
http://localhost:5000
```

---

## Endpoints

La aplicación expone servicios REST definidos en `app.py`.

Ejemplo de consumo:

```
GET /
```

Respuesta:

```json
{
    "mensaje": "API funcionando correctamente"
}
```

> Los endpoints pueden ampliarse fácilmente agregando nuevas rutas mediante Flask.

---

## Despliegue

El proyecto está preparado para desplegarse en plataformas como **Render** gracias al archivo `Procfile`.

Para ejecutar en producción con Gunicorn:

```bash
gunicorn app:app
```

---

## Características

- Arquitectura ligera basada en Flask.
- Servicios REST.
- Respuestas en formato JSON.
- Fácil integración con aplicaciones web y móviles.
- Preparado para despliegue en la nube.

---

## Casos de uso

- Integración entre sistemas académicos.
- Consumo de servicios REST.
- Desarrollo de APIs institucionales.
- Prácticas de interoperabilidad entre aplicaciones.

---

## Requisitos

- Python 3.10 o superior.
- pip
- Conexión a Internet (para despliegue en la nube).

---

## Autor

Proyecto académico desarrollado para la **Corporación Universitaria del Caribe (CECAR)** como ejemplo de integración mediante servicios REST.

---

## Licencia

Proyecto desarrollado con fines educativos y académicos.
