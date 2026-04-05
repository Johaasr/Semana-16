from modelos.tarea import Tarea

class TareaServicio:

    def __init__(self):
        self.tareas = []
        self.contador = 1

    def agregar_tarea(self, descripcion):
        if descripcion.strip() == "":
            return

        tarea = Tarea(self.contador, descripcion)
        self.tareas.append(tarea)
        self.contador += 1

    def completar_tarea(self, id):
        for tarea in self.tareas:
            if tarea.id == id:
                tarea.marcar_completada()

    def eliminar_tarea(self, id):
        self.tareas = [t for t in self.tareas if t.id != id]

    def obtener_todos(self):
        return self.tareas