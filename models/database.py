import os
from dotenv import load_dotenv
import pymysql
from pymysql import Error

# cargo el archivo de configuracion
load_dotenv('instrucciones.env')

class Database:
    
    def __init__(self):
        self.host = os.getenv('DB_HOST', 'localhost')
        self.port = os.getenv('DB_PORT', '3306')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASS', 'root')
        self.database = os.getenv('DB_NAME', 'biblioteca')
        self.connection = None
    
    def connect(self):
        """intento conectar a mysql"""
        try:
            self.connection = pymysql.connect(
                host=self.host,
                port=int(self.port),
                user=self.user,
                password=self.password,
                database=self.database,
                charset='utf8mb4'
            )
            print(f"Conectado a MySQL: {self.database}")
            # creo las tablas si no existen
            self.crear_tablas_si_no_existen()
            return True
        except Error as e:
            print(f"Error al conectar: {e}")
            return False
    
    def disconnect(self):
        """cierro la conexion cuando termino"""
        if self.connection:
            self.connection.close()
            print("Conexion cerrada")
    
    def get_connection(self):
        """me aseguro de que la conexion este activa"""
        if not self.connection or not self.connection.open:
            self.connect()
        return self.connection
    
    def execute_query(self, query, params=None):
        """ejecuto inserts, updates o deletes"""
        try:
            cursor = self.get_connection().cursor()
            cursor.execute(query, params or ())
            self.connection.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error ejecutando query: {e}")
            self.connection.rollback()
            return None
        finally:
            cursor.close()
    
    def fetch_all(self, query, params=None):
        """traigo todos los resultados de un select"""
        try:
            cursor = self.get_connection().cursor(pymysql.cursors.DictCursor)
            cursor.execute(query, params or ())
            result = cursor.fetchall()
            return result
        except Error as e:
            print(f"Error consultando: {e}")
            return []
        finally:
            cursor.close()
    
    def fetch_one(self, query, params=None):
        """traigo solo un resultado"""
        try:
            cursor = self.get_connection().cursor(pymysql.cursors.DictCursor)
            cursor.execute(query, params or ())
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"Error consultando: {e}")
            return None
        finally:
            cursor.close()
    
    def crear_tablas_si_no_existen(self):
        """creo las tablas autores y libros si no estan"""
        try:
            cursor = self.get_connection().cursor()
            
            # tabla autores
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Autores (
                    ID INT AUTO_INCREMENT PRIMARY KEY,
                    Nombre VARCHAR(200) NOT NULL,
                    Pais VARCHAR(100) NOT NULL,
                    INDEX idx_nombre (Nombre)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
            """)
            
            # tabla libros
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Libros (
                    ID INT AUTO_INCREMENT PRIMARY KEY,
                    Titulo VARCHAR(300) NOT NULL,
                    Anio INT NOT NULL,
                    ID_Autor INT NOT NULL,
                    FOREIGN KEY (ID_Autor) REFERENCES Autores(ID)
                        ON DELETE RESTRICT
                        ON UPDATE CASCADE,
                    INDEX idx_titulo (Titulo),
                    INDEX idx_autor (ID_Autor)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
            """)
            
            self.connection.commit()
            print("Tablas verificadas")
            return True
        except Error as e:
            print(f"Error creando tablas: {e}")
            return False
        finally:
            cursor.close()
