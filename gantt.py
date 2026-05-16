import matplotlib.pyplot as plt

from datetime import datetime

from proyectos import obtener_proyectos


def mostrar_gantt():

    proyectos = obtener_proyectos()

    if not proyectos:
        return

    nombres = []
    fechas_inicio = []
    duraciones = []

    for proyecto in proyectos:

        inicio = datetime.strptime(
            proyecto["inicio"],
            "%d-%m-%Y"
        )

        fin = datetime.strptime(
            proyecto["fin"],
            "%d-%m-%Y"
        )

        duracion = (fin - inicio).days

        nombres.append(proyecto["nombre"])
        fechas_inicio.append(inicio)
        duraciones.append(duracion)

    fig, ax = plt.subplots()

    ax.barh(
        nombres,
        duraciones,
        left=fechas_inicio
    )

    ax.set_title("Cronograma de Proyectos")
    ax.set_xlabel("Fecha")
    ax.set_ylabel("Proyectos")

    plt.tight_layout()

    plt.show()