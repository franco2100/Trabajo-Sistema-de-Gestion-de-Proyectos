import pandas as pd

from proyectos import obtener_proyectos


def exportar_excel():

    proyectos = obtener_proyectos()

    if not proyectos:
        return False

    df = pd.DataFrame(proyectos)

    df.to_excel(
        "cronograma_proyectos.xlsx",
        index=False
    )

    return True