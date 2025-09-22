import tkinter as tk

# importacion de modulos tkinter

from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from clientes import *
from conexion import *


class FormularioCliente:

    global base, textBoxCi, textBoxNombre, textBoxApellido, combo, groupBox, tree, idSeleccionado

    base = None
    textBoxCi = None
    textBoxNombre = None
    textBoxApellido = None
    combo = None
    groupBox = None
    tree = None
    idSeleccionado = None

    @staticmethod
    def formulario():

        global base
        global textBoxCi
        global textBoxNombre
        global textBoxApellido
        global combo
        global groupBox
        global tree

        try:
            base = Tk()
            base.geometry("1200x300")
            base.title("Formulario Python")

            groupBox = LabelFrame(
                base, text="Datos del Cliente", padx=5, pady=5)
            groupBox.grid(row=0, column=0, padx=10, pady=10)

            labelCi = Label(groupBox, text="Ci", width=13,
                            font=("arial", 12)).grid(row=0, column=0)
            textBoxCi = Entry(groupBox)
            textBoxCi.grid(row=0, column=1)

            labelNombre = Label(groupBox, text="Nombre", width=13,
                                font=("arial", 12)).grid(row=1, column=0)
            textBoxNombre = Entry(groupBox)
            textBoxNombre.grid(row=1, column=1)

            labelApellido = Label(groupBox, text="Apellido", width=13,
                                  font=("arial", 12)).grid(row=2, column=0)
            textBoxApellido = Entry(groupBox)
            textBoxApellido.grid(row=2, column=1)

            labelGenero = Label(groupBox, text="Genero", width=13,
                                font=("arial", 12)).grid(row=3, column=0)
            select = tk.StringVar()
            combo = ttk.Combobox(
                groupBox, values=["Hombre", "Mujer", "Otro"], textvariable=select)
            combo.grid(row=3, column=1)
            select.set("Seleccionar")

            Button(groupBox, text="Guardar", width=10,
                   command=FormularioCliente.guardarRegistro).grid(row=4, column=0)
            Button(groupBox, text="Modificar", width=10,
                   command=FormularioCliente.modificarRegistro).grid(row=4, column=1)
            Button(groupBox, text="Eliminar", width=10,
                   command=FormularioCliente.eliminarRegistro).grid(row=4, column=2)

            groupBox = LabelFrame(
                base, text="Lista de Clientes", padx=5, pady=5,)
            groupBox.grid(row=0, column=1, padx=5, pady=5)

            # treeview

            tree = ttk.Treeview(groupBox, columns=(
                "CI", "Nombres", "Apellidos", "Genero"), show='headings', height=5)
            tree.column("# 1", anchor=CENTER)
            tree.heading("# 1", text="CI")
            tree.column("# 2", anchor=CENTER)
            tree.heading("# 2", text="Nombre")
            tree.column("# 3", anchor=CENTER)
            tree.heading("# 3", text="Apellido")
            tree.column("# 4", anchor=CENTER)
            tree.heading("# 4", text="Genero")

            for row in cClientes.mostrarClientes():
                tree.insert("", END, text=row[0], value=row[1:])

            tree.bind("<<TreeviewSelect>>",
                      FormularioCliente.seleccionarRegistro)

            tree.pack()

            base.mainloop()

        except ValueError as error:
            print("Error al mostrar la interfaz, error {}".format(error))

    @staticmethod
    def guardarRegistro():

        global textBoxCi, textBoxNombre, textBoxApellido, combo, groupBox

        try:
            if textBoxCi is None or textBoxNombre is None or textBoxApellido is None or combo is None:
                print("Los widgets no estan inicializados")
                return

            ci = textBoxCi.get()
            nombre = textBoxNombre.get()
            apellido = textBoxApellido.get()
            genero = combo.get()

            cClientes.insertarCliente(ci, nombre, apellido, genero)
            messagebox.showinfo(
                "Informacion", "Registro insertado correctamente")

            FormularioCliente.actualizarTreeView()

            textBoxCi.delete(0, END)
            textBoxNombre.delete(0, END)
            textBoxApellido.delete(0, END)

        except ValueError as error:
            print("Error al insertar los datos {}".format(error))

    @staticmethod
    def actualizarTreeView():
        global tree

        try:
            tree.delete(*tree.get_children())

            datos = cClientes.mostrarClientes()

            for row in datos:
                tree.insert("", END, text=row[0], values=row[1:])
        except ValueError as error:
            print("Error al actualizar tabla{}".format(error))

    @staticmethod
    def seleccionarRegistro(event):

        global idSeleccionado

        try:
            itemSeleccionado = tree.focus()

            if itemSeleccionado:
                idSeleccionado = tree.item(itemSeleccionado)['text']
                values = tree.item(itemSeleccionado)['values']

                textBoxCi.delete(0, END)
                textBoxCi.insert(0, values[0])

                textBoxNombre.delete(0, END)
                textBoxNombre.insert(0, values[1])

                textBoxApellido.delete(0, END)
                textBoxApellido.insert(0, values[2])

                combo.set(values[3])

        except ValueError as error:
            print("Error al seleccionar el registro {}".format(error))

    @staticmethod
    def modificarRegistro():
        global idSeleccionado, textBoxCi, textBoxNombre, textBoxApellido, combo

        try:
            if idSeleccionado is None:
                messagebox.showwarning(
                    "Advertencia", "Debe seleccionar un cliente para modificar")
                return

            ci = textBoxCi.get()
            nombre = textBoxNombre.get()
            apellido = textBoxApellido.get()
            genero = combo.get()

            if not ci or not nombre or not apellido or genero == "Seleccionar":
                messagebox.showwarning(
                    "Campos vacíos", "Todos los campos deben estar completos")
                return

            cClientes.actualizarCliente(
                idSeleccionado, ci, nombre, apellido, genero)
            messagebox.showinfo(
                "Información", "Cliente modificado correctamente")

            FormularioCliente.actualizarTreeView()

            textBoxCi.delete(0, END)
            textBoxNombre.delete(0, END)
            textBoxApellido.delete(0, END)
            combo.set("Seleccionar")
            idSeleccionado = None

        except Exception as error:
            print("Error al modificar el cliente: {}".format(error))

    @staticmethod
    def eliminarRegistro():
        global idSeleccionado

        try:
            if idSeleccionado is None:
                messagebox.showwarning(
                    "Advertencia", "Debe seleccionar un cliente para eliminar")
                return

            confirmacion = messagebox.askyesno(
                "Confirmar", "¿Estás seguro de que deseas eliminar este cliente?")
            if confirmacion:
                cClientes.eliminarCliente(idSeleccionado)
                messagebox.showinfo(
                    "Información", "Cliente eliminado correctamente")
                FormularioCliente.actualizarTreeView()

                textBoxCi.delete(0, END)
                textBoxNombre.delete(0, END)
                textBoxApellido.delete(0, END)
                combo.set("Seleccionar")
                idSeleccionado = None

        except Exception as error:
            print("Error al eliminar el cliente: {}".format(error))


FormularioCliente.formulario()
