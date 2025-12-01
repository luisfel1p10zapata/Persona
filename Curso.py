class Curso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []

    def inscribir(self, estudiante):
        self.estudiantes.append(estudiante)
        print(f"{estudiante.nombre} ha sido inscrita en el curso {self.nombre}.")

    def mostrar_estudiantes(self):
        print(f"Estudiantes inscritos en {self.nombre}:")
        for est in self.estudiantes:
            print(est.mostrar_info())
