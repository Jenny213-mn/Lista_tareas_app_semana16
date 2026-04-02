import tkinter as tk
from servicios.tarea_servicio import TareaServicio

class AppTkinter:

    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("400x400")

        self.servicio = TareaServicio()

        # Campo de entrada
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)

        # Botones
        tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea).pack()
        tk.Button(root, text="Completar", command=self.completar_tarea).pack()
        tk.Button(root, text="Eliminar", command=self.eliminar_tarea).pack()

        # Lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=20)
        self.lista.focus_set()  # importante

        self.id_map = {}

        # EVENTOS
        self.entry.bind("<Return>", self.agregar_tarea_event)  # Enter
        self.lista.bind("<Double-1>", self.completar_tarea_event)  # doble clic

        self.root.bind("<c>", self.completar_tarea_event)
        self.root.bind("<C>", self.completar_tarea_event)
        self.root.bind("<Escape>", self.cerrar_app)

        # DELETE SOLO EN LA LISTA (CLAVE)
        self.root.bind_all("<Delete>", self.eliminar_tarea_event)
    
    # ---------------- FUNCIONES ----------------

    def refrescar(self):
        self.lista.delete(0, tk.END)
        self.id_map.clear()

        for i, tarea in enumerate(self.servicio.listar_tareas()):
            texto = tarea.descripcion
            if tarea.completada:
                texto += " [Hecho]"
            self.lista.insert(tk.END, texto)
            self.id_map[i] = tarea.id

        self.lista.focus_set()  # mantiene foco

    def agregar_tarea(self):
        texto = self.entry.get().strip()
        if texto:
            self.servicio.agregar_tarea(texto)
            self.entry.delete(0, tk.END)
            self.refrescar()

    def agregar_tarea_event(self, event):
        self.agregar_tarea()

    def eliminar_tarea(self):
        seleccion = self.lista.curselection()

        if seleccion:
            i = seleccion[0]
            tarea_id = self.id_map[i]
            self.servicio.eliminar_tarea(tarea_id)
            self.refrescar()

    def eliminar_tarea_event(self, event):
        self.eliminar_tarea()

    def completar_tarea(self):
        seleccion = self.lista.curselection()

        if seleccion:
            i = seleccion[0]
            tarea_id = self.id_map[i]
            self.servicio.completar_tarea(tarea_id)
            self.refrescar()

    def completar_tarea_event(self, event):
        self.completar_tarea()

    def cerrar_app(self, event):
        self.root.destroy()