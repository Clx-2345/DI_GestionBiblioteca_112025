from models.autor import Autor
from PySide6.QtWidgets import QMessageBox

class AutorController:
    
    @staticmethod
    def obtener_todos():
        """traigo todos los autores"""
        try:
            return Autor.obtener_todos()
        except Exception as e:
            print(f"Error al obtener autores: {e}")
            return []
    
    @staticmethod
    def obtener_por_id(id_autor):
        """traigo un autor por id"""
        try:
            return Autor.obtener_por_id(id_autor)
        except Exception as e:
            print(f"Error al obtener autor: {e}")
            return None
    
    @staticmethod
    def crear_autor(nombre, pais, parent=None):
        """creo un nuevo autor"""
        if not nombre or not pais:
            QMessageBox.warning(parent, "Advertencia", 
                              "Debe completar todos los campos")
            return False
        
        try:
            autor = Autor(nombre=nombre, pais=pais)
            if autor.guardar():
                QMessageBox.information(parent, "Exito", 
                                      f"Autor '{nombre}' creado correctamente")
                return True
            else:
                QMessageBox.critical(parent, "Error", 
                                   "Error al guardar el autor")
                return False
        except Exception as e:
            QMessageBox.critical(parent, "Error", f"Error: {e}")
            return False
    
    @staticmethod
    def actualizar_autor(id_autor, nombre, pais, parent=None):
        """actualizo un autor que ya existe"""
        if not nombre or not pais:
            QMessageBox.warning(parent, "Advertencia", 
                              "Debe completar todos los campos")
            return False
        
        try:
            autor = Autor(id=id_autor, nombre=nombre, pais=pais)
            if autor.actualizar():
                QMessageBox.information(parent, "Exito", 
                                      f"Autor actualizado correctamente")
                return True
            else:
                QMessageBox.critical(parent, "Error", 
                                   "Error al actualizar el autor")
                return False
        except Exception as e:
            QMessageBox.critical(parent, "Error", f"Error: {e}")
            return False
    
    @staticmethod
    def eliminar_autor(id_autor, parent=None):
        """borro un autor"""
        respuesta = QMessageBox.question(
            parent, "Confirmar eliminacion",
            "Esta seguro de eliminar este autor?\n\n"
            "ADVERTENCIA: Si el autor tiene libros asociados, "
            "primero debe eliminarlos o reasignarlos.",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if respuesta == QMessageBox.Yes:
            try:
                autor = Autor(id=id_autor)
                if autor.eliminar():
                    QMessageBox.information(parent, "Exito", 
                                          "Autor eliminado correctamente")
                    return True
                else:
                    QMessageBox.critical(parent, "Error", 
                                       "No se pudo eliminar el autor.\n"
                                       "Verifique que no tenga libros asociados.")
                    return False
            except Exception as e:
                QMessageBox.critical(parent, "Error", 
                                   f"Error al eliminar: {e}")
                return False
        return False
    
    @staticmethod
    def buscar_por_nombre(nombre):
        """busco autores por nombre"""
        try:
            return Autor.buscar_por_nombre(nombre)
        except Exception as e:
            print(f"Error al buscar autores: {e}")
            return []
