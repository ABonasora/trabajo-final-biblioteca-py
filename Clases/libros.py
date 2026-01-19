class Libros:
    def __init__(self, titulo, autor, genero, ano):
        self.titulo = titulo 
        self.autor = autor
        self.genero = genero
        self.ano = ano
    
    def mostrar_informacion(self):
        return f"Titulo: {self.titulo}, Autor: {self.autor}, Genero: {self.genero}, Año: {self.ano}"
    
    