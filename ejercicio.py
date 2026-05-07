import os
os.system("cls")

class Alumno:
    def __init__(self, nombre, apellido, edad, curso):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.curso = curso
    
    def programar(self):
        return f"El alumno {self.nombre} esta programando"

input_nombre = str(input("Ingrese el nombre del alumno: "))
input_apellido = str(input("Ingrese el apellido del alumno: "))
input_edad = int(input("Ingrese la edad del alumno: "))
input_curso = str(input("Ingrese el curso del alumno: "))

alumno1 = Alumno(input_nombre.lower(), input_apellido.lower(), input_edad, input_curso.lower())
print(alumno1.programar())