class Usuarios:
    
    def __init__(self, nombre, edad, ID, telefono):
        self.nombre = nombre
        self.edad = edad
        self.ID = ID
        self.telefono = telefono
        self.historial_prestamo = []
       
    
    def actualizar_informacion (self, telefono = None):
        if telefono:
            self.telefono = telefono

    def registrar_prestamo (self, prestamo):
        self.historial_prestamo.append(prestamo)
    
    def mostrar_informacion(self):
        return f"Cliente: {self.nombre}, ID: {self.ID}, Historial prestamos: {self.historial_prestamo}"
    