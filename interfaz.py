import tkinter as tk

from tkinter import ttk
from tkinter import messagebox

from database import inicializar_json

from proyectos import (
    agregar_proyecto,
    eliminar_proyecto,
    modificar_proyecto,
    obtener_proyectos
)

from excel import exportar_excel

from gantt import mostrar_gantt


def actualizar_tabla(tree):

    for item in tree.get_children():

        tree.delete(item)

    proyectos = obtener_proyectos()

    for proyecto in proyectos:

        tree.insert(
            "",
            tk.END,
            values=(
                proyecto["nombre"],
                proyecto["inicio"],
                proyecto["fin"],
                proyecto["estado"]
            )
        )


def iniciar_app():

    inicializar_json()

    ventana = tk.Tk()

    ventana.title("Gestor de Proyectos")
    ventana.geometry("950x550")

    # =========================
    # FORMULARIO
    # =========================

    frame_formulario = tk.Frame(ventana)

    frame_formulario.pack(pady=15)

    tk.Label(
        frame_formulario,
        text="Nombre"
    ).grid(row=0, column=0, padx=10, pady=5)

    tk.Label(
        frame_formulario,
        text="Fecha Inicio"
    ).grid(row=1, column=0, padx=10, pady=5)

    tk.Label(
        frame_formulario,
        text="Fecha Fin"
    ).grid(row=2, column=0, padx=10, pady=5)

    tk.Label(
        frame_formulario,
        text="Estado"
    ).grid(row=3, column=0, padx=10, pady=5)

    entry_nombre = tk.Entry(
        frame_formulario,
        width=35
    )

    entry_inicio = tk.Entry(
        frame_formulario,
        width=35
    )

    entry_fin = tk.Entry(
        frame_formulario,
        width=35
    )

    combo_estado = ttk.Combobox(
        frame_formulario,
        values=["Activo", "Inactivo"],
        state="readonly",
        width=32
    )

    combo_estado.current(0)

    entry_nombre.grid(row=0, column=1)
    entry_inicio.grid(row=1, column=1)
    entry_fin.grid(row=2, column=1)
    combo_estado.grid(row=3, column=1)

    # =========================
    # FUNCIONES
    # =========================

    def alta():

        nombre = entry_nombre.get()
        inicio = entry_inicio.get()
        fin = entry_fin.get()
        estado = combo_estado.get()

        if not nombre or not inicio or not fin:

            messagebox.showerror(
                "Error",
                "Complete todos los campos"
            )

            return

        agregar_proyecto(
            nombre,
            inicio,
            fin,
            estado
        )

        actualizar_tabla(tree)

        messagebox.showinfo(
            "Correcto",
            "Proyecto agregado correctamente"
        )

    def baja():

        nombre = entry_nombre.get()

        if not nombre:

            messagebox.showerror(
                "Error",
                "Ingrese un nombre"
            )

            return

        eliminar_proyecto(nombre)

        actualizar_tabla(tree)

        messagebox.showinfo(
            "Correcto",
            "Proyecto eliminado"
        )

    def modificar():

        nombre = entry_nombre.get()
        inicio = entry_inicio.get()
        fin = entry_fin.get()
        estado = combo_estado.get()

        modificar_proyecto(
            nombre,
            inicio,
            fin,
            estado
        )

        actualizar_tabla(tree)

        messagebox.showinfo(
            "Correcto",
            "Proyecto modificado"
        )

    def exportar():

        resultado = exportar_excel()

        if resultado:

            messagebox.showinfo(
                "Excel",
                "Archivo Excel exportado"
            )

        else:

            messagebox.showwarning(
                "Excel",
                "No hay proyectos cargados"
            )

    # =========================
    # BOTONES
    # =========================

    frame_botones = tk.Frame(ventana)

    frame_botones.pack(pady=15)

    tk.Button(
        frame_botones,
        text="Alta",
        width=15,
        command=alta
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        frame_botones,
        text="Baja",
        width=15,
        command=baja
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        frame_botones,
        text="Modificar",
        width=15,
        command=modificar
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        frame_botones,
        text="Exportar Excel",
        width=15,
        command=exportar
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        frame_botones,
        text="Mostrar Gantt",
        width=15,
        command=mostrar_gantt
    ).grid(row=0, column=4, padx=5)

    # =========================
    # TABLA
    # =========================

    columnas = (
        "Nombre",
        "Inicio",
        "Fin",
        "Estado"
    )

    tree = ttk.Treeview(
        ventana,
        columns=columnas,
        show="headings",
        height=15
    )

    for columna in columnas:

        tree.heading(
            columna,
            text=columna
        )

        tree.column(
            columna,
            width=220
        )

    tree.pack(pady=10)

    actualizar_tabla(tree)

    ventana.mainloop()