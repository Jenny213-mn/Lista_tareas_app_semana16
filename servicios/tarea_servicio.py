from modelos.tarea import Tarea

class TareaServicio:
    """Lógica para agregar, eliminar y listar tareas"""
    def __init__(self):
        self.tareas = []
        self.contador_id = 1

    def agregar_tarea(self, descripcion):
        tarea = Tarea(self.contador_id, descripcion)
        self.tareas.append(tarea)
        self.contador_id += 1
        return tarea

    def eliminar_tarea(self, tarea_id):
        self.tareas = [t for t in self.tareas if t.id != tarea_id]

    def completar_tarea(self, tarea_id):
        for t in self.tareas:
            if t.id == tarea_id:
                t.marcar_completada()

    def listar_tareas(self):
        return self.tareas