class Persona:
    def __init__(self, Nombre, Edad, Documento):
        self.Nombre = Nombre
        self.Edad = Edad
        self.Documento = Documento
    @property  # Property para el Nombre
    def Nombre(self):
        return self.__Nombre
    @Nombre.setter
    def Nombre(self, Nuevo_Nombre):
        self.__Nombre = Nuevo_Nombre
    @property  # Property para la Edad
    def Edad(self):
        return self.__Edad
    @Edad.setter
    def Edad(self, Nueva_Edad):
        if Nueva_Edad > 0:
            self.__Edad = Nueva_Edad
        else:
            print("Error: La edad debe ser mayor que 0.")
    @property  # Property de el Documento
    def Documento(self):
        return self.__Documento
    @Documento.setter
    def Documento(self, Nuevo_Documento):
        self.__Documento = Nuevo_Documento
class Paciente(Persona):
    def __init__(self, Nombre, Edad, Documento, Diagnostico):
        super().__init__(Nombre, Edad, Documento)
        self.__Diagnostico = Diagnostico
        self.__Historial = []
    def Agregar_Historial(self, Entrada):  # Metodo para agregar historial
        self.__Historial.append(Entrada)
    def Ver_Historial(self):  # Metodo para ver historial
        return self.__Historial
    def Ver_Diagnostico(self):  # Metodo para ver el diagnostico
        return self.__Diagnostico
    def _Modificar_Diagnostico(self, Nuevo_Diagnostico):  # Metodo interno para modificar diagnostico
        self.__Diagnostico = Nuevo_Diagnostico
class Doctor(Persona):
    def __init__(self, Nombre, Edad, Documento, Especialidad):
        super().__init__(Nombre, Edad, Documento)
        self.__Especialidad = Especialidad
    def Ver_Especialidad(self):  # Metodo para ver especialidad
        return self.__Especialidad
    def Modificar_Diagnostico(self, Paciente_Objeto, Nuevo_Diagnostico):  # Metodo para modificar diagnostico
        if isinstance(Paciente_Objeto, Paciente):
            Paciente_Objeto._Modificar_Diagnostico(Nuevo_Diagnostico)
            print("Diagnostico modificado correctamente.")
        else:
            print("Error: El objeto no es un paciente.")



# Test de uso
Paciente1 = Paciente("Carlos", 25, "12345", "Gripe")
Paciente1.Agregar_Historial("Consulta general")
Paciente1.Agregar_Historial("Medicacion recetada")
Doctor1 = Doctor("Ana", 40, "67890", "Medicina General")
print("Diagnostico actual:", Paciente1.Ver_Diagnostico())
Doctor1.Modificar_Diagnostico(Paciente1, "Recuperado")
print("Nuevo diagnostico:", Paciente1.Ver_Diagnostico())
print("Historial:", Paciente1.Ver_Historial())