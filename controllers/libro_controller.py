from models.libro import Libro
from PySide6.QtWidgets import QMessageBox

class LibroController:
    
    @staticmethod
    def obtener_todos():
        """traigo todos los libros"""
        try:
            return Libro.obtener_todos()
        except Exception as e:
            print(f"Error al obtener libros: {e}")
            return []
    
    @staticmethod
    def obtener_por_id(id_libro):
        """traigo un libro por id"""
        try:
            return Libro.obtener_por_id(id_libro)
        except Exception as e:
            print(f"Error al obtener libro: {e}")
            return None
    
    @staticmethod
    def crear_libro(titulo, anio, id_autor, parent=None):
        """creo un nuevo libro"""
        if not titulo or not id_autor:
            QMessageBox.warning(parent, "Advertencia", 
                              "Debe completar todos los campos")
            return False
        
        try:
            libro = Libro(titulo=titulo, anio=anio, id_autor=id_autor)
            if libro.guardar():
                QMessageBox.information(parent, "Exito", 
                                      f"Libro '{titulo}' creado correctamente")
                return True
            else:
                QMessageBox.critical(parent, "Error", 
                                   "Error al guardar el libro")
                return False
        except Exception as e:
            QMessageBox.critical(parent, "Error", f"Error: {e}")
            return False
    
    @staticmethod
    def actualizar_libro(id_libro, titulo, anio, id_autor, parent=None):
        """actualizo un libro que ya existe"""
        if not titulo or not id_autor:
            QMessageBox.warning(parent, "Advertencia", 
                              "Debe completar todos los campos")
            return False
        
        try:
            libro = Libro(id=id_libro, titulo=titulo, anio=anio, id_autor=id_autor)
            if libro.actualizar():
                QMessageBox.information(parent, "Exito", 
                                      f"Libro actualizado correctamente")
                return True
            else:
                QMessageBox.critical(parent, "Error", 
                                   "Error al actualizar el libro")
                return False
        except Exception as e:
            QMessageBox.critical(parent, "Error", f"Error: {e}")
            return False
    
    @staticmethod
    def eliminar_libro(id_libro, parent=None):
        """borro un libro"""
        respuesta = QMessageBox.question(
            parent, "Confirmar eliminacion",
            "Esta seguro de eliminar este libro?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if respuesta == QMessageBox.Yes:
            try:
                libro = Libro(id=id_libro)
                if libro.eliminar():
                    QMessageBox.information(parent, "Exito", 
                                          "Libro eliminado correctamente")
                    return True
                else:
                    QMessageBox.critical(parent, "Error", 
                                       "No se pudo eliminar el libro")
                    return False
            except Exception as e:
                QMessageBox.critical(parent, "Error", 
                                   f"Error al eliminar: {e}")
                return False
        return False
    
    @staticmethod
    def buscar(titulo=None, id_autor=None):
        """busco libros por titulo o autor"""
        try:
            return Libro.buscar(titulo, id_autor)
        except Exception as e:
            print(f"Error al buscar libros: {e}")
            return []
