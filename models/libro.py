from models.database import Database
from models.autor import Autor

class Libro:
    
    def __init__(self, id=None, titulo="", anio=0, id_autor=None):
        self.id = id
        self.titulo = titulo
        self.anio = anio
        self.id_autor = id_autor
        self.db = Database()
    
    @staticmethod
    def obtener_todos():
        """traigo todos los libros con el join de autores"""
        db = Database()
        query = """
            SELECT l.ID, l.Titulo, l.Anio, l.ID_Autor,
                   a.Nombre as NombreAutor, a.Pais as PaisAutor
            FROM Libros l
            INNER JOIN Autores a ON l.ID_Autor = a.ID
            ORDER BY l.Titulo
        """
        libros_data = db.fetch_all(query)
        libros = []
        for l in libros_data:
            libro = Libro(l['ID'], l['Titulo'], l['Anio'], l['ID_Autor'])
            libro.nombre_autor = l['NombreAutor']
            libro.pais_autor = l['PaisAutor']
            libros.append(libro)
        return libros
    
    @staticmethod
    def obtener_por_id(id_libro):
        """traigo un libro por su id"""
        db = Database()
        query = """
            SELECT l.ID, l.Titulo, l.Anio, l.ID_Autor,
                   a.Nombre as NombreAutor, a.Pais as PaisAutor
            FROM Libros l
            INNER JOIN Autores a ON l.ID_Autor = a.ID
            WHERE l.ID = %s
        """
        libro_data = db.fetch_one(query, (id_libro,))
        if libro_data:
            libro = Libro(libro_data['ID'], libro_data['Titulo'], 
                         libro_data['Anio'], libro_data['ID_Autor'])
            libro.nombre_autor = libro_data['NombreAutor']
            libro.pais_autor = libro_data['PaisAutor']
            return libro
        return None
    
    def guardar(self):
        """guardo un nuevo libro"""
        query = "INSERT INTO Libros (Titulo, Anio, ID_Autor) VALUES (%s, %s, %s)"
        self.id = self.db.execute_query(query, (self.titulo, self.anio, self.id_autor))
        return self.id is not None
    
    def actualizar(self):
        """actualizo un libro que ya existe"""
        query = "UPDATE Libros SET Titulo = %s, Anio = %s, ID_Autor = %s WHERE ID = %s"
        result = self.db.execute_query(query, (self.titulo, self.anio, self.id_autor, self.id))
        return result is not None
    
    def eliminar(self):
        """borro un libro"""
        query = "DELETE FROM Libros WHERE ID = %s"
        result = self.db.execute_query(query, (self.id,))
        return result is not None
    
    @staticmethod
    def buscar(titulo=None, id_autor=None):
        """busco libros por titulo o autor"""
        db = Database()
        query = """
            SELECT l.ID, l.Titulo, l.Anio, l.ID_Autor,
                   a.Nombre as NombreAutor, a.Pais as PaisAutor
            FROM Libros l
            INNER JOIN Autores a ON l.ID_Autor = a.ID
            WHERE 1=1
        """
        params = []
        
        if titulo:
            query += " AND l.Titulo LIKE %s"
            params.append(f"%{titulo}%")
        
        if id_autor:
            query += " AND l.ID_Autor = %s"
            params.append(id_autor)
        
        query += " ORDER BY l.Titulo"
        
        libros_data = db.fetch_all(query, tuple(params) if params else None)
        libros = []
        for l in libros_data:
            libro = Libro(l['ID'], l['Titulo'], l['Anio'], l['ID_Autor'])
            libro.nombre_autor = l['NombreAutor']
            libro.pais_autor = l['PaisAutor']
            libros.append(libro)
        return libros
    
    def __str__(self):
        return f"{self.titulo} ({self.anio})"
    
    def __repr__(self):
        return f"Libro(id={self.id}, titulo='{self.titulo}', anio={self.anio}, id_autor={self.id_autor})"
