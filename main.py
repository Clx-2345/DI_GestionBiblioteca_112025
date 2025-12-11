"""
este es el punto de entrada de la aplicacion
"""
import sys
from PySide6.QtWidgets import QApplication, QMessageBox
from views.main_window import MainWindow
from models.database import Database

def verificar_conexion_db():
    """verifico que la base de datos funcione"""
    db = Database()
    if not db.connect():
        QMessageBox.critical(
            None, "Error de Conexion",
            "No se pudo conectar a la base de datos.\n\n"
            "Verifica q:\n"
            "1. MySQL esta corriendo\n"
            "2. Las credenciales en instrucciones.env son correctas\n"
            "3. La base de datos 'biblioteca' existe en tu schema de MySQL"
        )
        return False
    db.disconnect()
    return True

def main():
    """funcion principal"""
    app = QApplication(sys.argv)
    
    # verifico conexion a la base de datos
    if not verificar_conexion_db():
        sys.exit(1)
    
    # creo y muestro la ventana principal
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
