import json
import os

RUTA_JSON = "data/proyectos.json"


def inicializar_json():

    os.makedirs("data", exist_ok=True)

    if not os.path.exists(RUTA_JSON):

        with open(RUTA_JSON, "w", encoding="utf-8") as archivo:

            json.dump([], archivo, indent=4)


def cargar_proyectos():

    with open(RUTA_JSON, "r", encoding="utf-8") as archivo:

        return json.load(archivo)


def guardar_proyectos(proyectos):

    with open(RUTA_JSON, "w", encoding="utf-8") as archivo:

        json.dump(
            proyectos,
            archivo,
            indent=4,
            ensure_ascii=False
        )