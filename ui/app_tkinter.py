import tkinter as tk
from tkinter import ttk
from servicios.tarea_servicio import TareaServicio

class AppTkinter:
    """Interfaz gráfica de la aplicación To-Do List"""
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("400x400")

        # Servicio de tareas
        self.servicio = TareaServicio()

        # Campo de entrada
        self.entry_descripcion = tk.Entry(root, width=30)
        self.entry_descripcion.pack(pady=10)
        self.entry_descripcion.bind("<Return>", self.agregar_tarea_event)  # Evento Enter

        # Botones
        self.btn_agregar = tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea)
        self.btn_agregar.pack(pady=5)

        self.btn_completar = tk.Button(root, text="Marcar Completada", command=self.marcar_completada)
        self.btn_completar.pack(pady=5)

        self.btn_eliminar = tk.Button(root, text="Eliminar", command=self.eliminar_tarea)
        self.btn_eliminar.pack(pady=5)

        # Listbox para mostrar tareas
        self.listbox = tk.Listbox(root, width=50)
        self.listbox.pack(pady=20)
        self.listbox.bind("<Double-1>", self.marcar_completada_event)  # Doble clic opcional

        # Diccionario para mapear índice de listbox con id de tarea
        self.id_map = {}

    # ---------- Métodos ----------
    def refrescar_lista(self):
        """Actualiza el listbox con las tareas actuales"""
        self.listbox.delete(0, tk.END)
        self.id_map.clear()
        for index, tarea in enumerate(self.servicio.listar_tareas()):
            display = tarea.descripcion
            if tarea.completada:
                display += " [Hecho]"
            self.listbox.insert(tk.END, display)
            self.id_map[index] = tarea.id

    def agregar_tarea(self):
        descripcion = self.entry_descripcion.get().strip()
        if descripcion:
            self.servicio.agregar_tarea(descripcion)
            self.entry_descripcion.delete(0, tk.END)
            self.refrescar_lista()

    def agregar_tarea_event(self, event):
        self.agregar_tarea()

    def eliminar_tarea(self):
        try:
            index = self.listbox.curselection()[0]
            tarea_id = self.id_map[index]
            self.servicio.eliminar_tarea(tarea_id)
            self.refrescar_lista()
        except IndexError:
            pass

    def marcar_completada(self):
        try:
            index = self.listbox.curselection()[0]
            tarea_id = self.id_map[index]
            self.servicio.completar_tarea(tarea_id)
            self.refrescar_lista()
        except IndexError:
            pass

    def marcar_completada_event(self, event):
        self.marcar_completada()