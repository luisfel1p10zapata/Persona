from Estudiante import Estudiante
from Curso import Curso

print('\n')
curso = Curso("Programación en Python")
adrian = Estudiante("adrian", 28, "Universidad")
luis = Estudiante("Luis", 20, "Universidad")

curso.inscribir(adrian)
curso.inscribir(luis)

curso.mostrar_estudiantes()
print('\n')
