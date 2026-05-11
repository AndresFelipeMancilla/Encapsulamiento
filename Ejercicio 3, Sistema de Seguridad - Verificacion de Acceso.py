class Empleado:
    def __init__(self, Nombre, Rol, Clave_Acceso):
        self.__Nombre = Nombre
        self.__Rol = Rol
        self.__Clave_Acceso = Clave_Acceso[::-1]
    @property  # Property para el Nombre
    def Nombre(self):
        return self.__Nombre
    @property  # Property para su Rol
    def Rol(self):
        return self.__Rol
    # Metodo para verificar clave
    def Verificar_Clave(self, Clave_Ingresada):
        Clave_Cifrada = Clave_Ingresada[::-1]
        if Clave_Cifrada == self.__Clave_Acceso:
            return True
        else:
            return False
    # Metodo para cambiar clave
    def Cambiar_Clave(self, Clave_Antigua, Nueva_Clave):
        if self.Verificar_Clave(Clave_Antigua):
            self.__Clave_Acceso = Nueva_Clave[::-1]
            print("Clave cambiada correctamente.")
        else:
            print("Error: La clave antigua es incorrecta.")



# Testing
Empleado1 = Empleado("Carlos", "Administrador", "clave123")
print("Nombre:", Empleado1.Nombre)
print("Rol:", Empleado1.Rol)
print("Clave correcta:", Empleado1.Verificar_Clave("clave123"))
Empleado1.Cambiar_Clave("clave123", "nueva456")
print("Nueva clave correcta:", Empleado1.Verificar_Clave("nueva456"))