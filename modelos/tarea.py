class Tarea:
    """Modelo que representa una tarea individual"""
    def __init__(self, id, descripcion):
        self.id = id
        self.descripcion = descripcion
        self.completada = False

    def marcar_completada(self):
        self.completada = True

    def __str__(self):
        estado = "[Hecho]" if self.completada else "[Pendiente]"
        return f"{self.descripcion} {estado}"