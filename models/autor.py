from models.database import Database

class Autor:
    
    def __init__(self, id=None, nombre="", pais=""):
        self.id = id
        self.nombre = nombre
        self.pais = pais
        self.db = Database()
    
    @staticmethod
    def obtener_todos():
        """traigo todos los autores"""
        db = Database()
        query = "SELECT * FROM Autores ORDER BY nombre"
        autores = db.fetch_all(query)
        return [Autor(a['ID'], a['Nombre'], a['Pais']) for a in autores]
    
    @staticmethod
    def obtener_por_id(id_autor):
        """traigo un autor por su id"""
        db = Database()
        query = "SELECT * FROM Autores WHERE ID = %s"
        autor_data = db.fetch_one(query, (id_autor,))
        if autor_data:
            return Autor(autor_data['ID'], autor_data['Nombre'], autor_data['Pais'])
        return None
    
    def guardar(self):
        """guardo un nuevo autor"""
        query = "INSERT INTO Autores (Nombre, Pais) VALUES (%s, %s)"
        self.id = self.db.execute_query(query, (self.nombre, self.pais))
        return self.id is not None
    
    def actualizar(self):
        """actualizo un autor que ya existe"""
        query = "UPDATE Autores SET Nombre = %s, Pais = %s WHERE ID = %s"
        result = self.db.execute_query(query, (self.nombre, self.pais, self.id))
        return result is not None
    
    def eliminar(self):
        """borro un autor"""
        query = "DELETE FROM Autores WHERE ID = %s"
        result = self.db.execute_query(query, (self.id,))
        return result is not None
    
    @staticmethod
    def buscar_por_nombre(nombre):
        """busco autores por nombre"""
        db = Database()
        query = "SELECT * FROM Autores WHERE Nombre LIKE %s ORDER BY nombre"
        autores = db.fetch_all(query, (f"%{nombre}%",))
        return [Autor(a['ID'], a['Nombre'], a['Pais']) for a in autores]
    
    def __str__(self):
        return f"{self.nombre} ({self.pais})"
    
    def __repr__(self):
        return f"Autor(id={self.id}, nombre='{self.nombre}', pais='{self.pais}')"
