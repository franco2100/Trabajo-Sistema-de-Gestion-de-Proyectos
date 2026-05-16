from database import (
    cargar_proyectos,
    guardar_proyectos
)


def agregar_proyecto(nombre, inicio, fin, estado):

    proyectos = cargar_proyectos()

    nuevo_proyecto = {
        "nombre": nombre,
        "inicio": inicio,
        "fin": fin,
        "estado": estado
    }

    proyectos.append(nuevo_proyecto)

    guardar_proyectos(proyectos)


def eliminar_proyecto(nombre):

    proyectos = cargar_proyectos()

    proyectos_actualizados = [
        proyecto
        for proyecto in proyectos
        if proyecto["nombre"].lower() != nombre.lower()
    ]

    guardar_proyectos(proyectos_actualizados)


def modificar_proyecto(
    nombre,
    nuevo_inicio,
    nuevo_fin,
    nuevo_estado
):

    proyectos = cargar_proyectos()

    for proyecto in proyectos:

        if proyecto["nombre"].lower() == nombre.lower():

            proyecto["inicio"] = nuevo_inicio
            proyecto["fin"] = nuevo_fin
            proyecto["estado"] = nuevo_estado

    guardar_proyectos(proyectos)


def obtener_proyectos():

    return cargar_proyectos()