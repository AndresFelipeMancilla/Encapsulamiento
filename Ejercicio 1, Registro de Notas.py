class Estudiante:
    def __init__(self, Nombre, Codigo):
        self.__Notas = []
        self.Nombre = Nombre
        self.Codigo = Codigo
    @property   # Getter y Setter para el Nombre
    def Nombre(self):
        return self.__Nombre
    @Nombre.setter
    def Nombre(self, Nuevo_Nombre):
        if Nuevo_Nombre.strip() != "":
            self.__Nombre = Nuevo_Nombre
        else:
            print("Error: El nombre no puede estar vacio.")
    @property  # Getter y Setter para el Codigo
    def Codigo(self):
        return self.__Codigo
    @Codigo.setter
    def Codigo(self, Nuevo_Codigo):
        if Nuevo_Codigo.isalnum():
            self.__Codigo = Nuevo_Codigo
        else:
            print("Error: El codigo debe ser alfanumerico.")
    def Agregar_Nota(self, Nota):  # Metodo para agregar notas
        if Nota >= 0.0 and Nota <= 5.0:
            self.__Notas.append(Nota)
        else:
            print("Error: La nota debe estar entre 0.0 y 5.0.")
    def Calcular_Promedio(self):  # Metodo para calcular el promedio
        if len(self.__Notas) > 0:
            Promedio = sum(self.__Notas) / len(self.__Notas)
            return Promedio
        else:
            return 0
    def Es_Aprobado(self):  # Metodo para verificar aprobacion
        return self.Calcular_Promedio() >= 3.0
    


#  Test
Estudiante1 = Estudiante("Carlos", "A123")
Estudiante1.Agregar_Nota(4.5)
Estudiante1.Agregar_Nota(3.8)
Estudiante1.Agregar_Nota(2.9)
print("Promedio:", Estudiante1.Calcular_Promedio())
print("Aprobado:", Estudiante1.Es_Aprobado())