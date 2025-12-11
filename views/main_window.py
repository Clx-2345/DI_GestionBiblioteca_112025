import sys
from PySide6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem
from PySide6.QtCore import Qt
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from controllers.autor_controller import AutorController
from controllers.libro_controller import LibroController

class MainWindow(QMainWindow):
    
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setup_connections()
        self.autor_en_edicion = None
        self.libro_en_edicion = None
        
    def load_ui(self):
        """cargo el archivo ui con el diseño"""
        ui_file = QFile("biblioteca.ui")
        if not ui_file.open(QFile.ReadOnly):
            print("No se pudo abrir el archivo biblioteca.ui")
            sys.exit(-1)
        
        loader = QUiLoader()
        self.ui = loader.load(ui_file)
        ui_file.close()
        
        if not self.ui:
            print("Error al cargar la interfaz")
            sys.exit(-1)
        
        # copio las propiedades de la ventana cargada
        self.setCentralWidget(self.ui.centralwidget)
        self.setMenuBar(self.ui.menubar)
        self.setStatusBar(self.ui.statusbar)
        self.setWindowTitle(self.ui.windowTitle())
        self.resize(self.ui.size())
    
    def setup_connections(self):
        """configuro todas las conexiones de los botones"""
        # PÁGINA 0: MENÚ PRINCIPAL
        self.ui.btnConsultaLibros.clicked.connect(self.ir_a_consulta_libros)
        self.ui.btnGestionAutores.clicked.connect(self.ir_a_gestion_autores)
        self.ui.btnAgregarLibro.clicked.connect(self.ir_a_form_libro_nuevo)
        self.ui.btnSalir.clicked.connect(self.salir_aplicacion)
        
        # PÁGINA 1: CONSULTA DE LIBROS
        self.ui.btnVolverDesdeConsulta.clicked.connect(self.volver_al_menu)
        self.ui.btnBuscar.clicked.connect(self.buscar_libros)
        self.ui.btnLimpiar.clicked.connect(self.limpiar_filtros_libros)
        self.ui.btnEditarLibro.clicked.connect(self.editar_libro_seleccionado)
        self.ui.btnEliminarLibro.clicked.connect(self.eliminar_libro_seleccionado)
        
        # PÁGINA 2: GESTIÓN DE AUTORES
        self.ui.btnVolverDesdeAutores.clicked.connect(self.volver_al_menu)
        self.ui.btnNuevoAutor.clicked.connect(self.nuevo_autor)
        self.ui.btnGuardarAutor.clicked.connect(self.guardar_autor)
        self.ui.btnCancelarAutor.clicked.connect(self.cancelar_autor)
        self.ui.btnEditarAutor.clicked.connect(self.editar_autor_seleccionado)
        self.ui.btnEliminarAutor.clicked.connect(self.eliminar_autor_seleccionado)
        self.ui.tableAutores.itemSelectionChanged.connect(self.seleccion_autor_cambiada)
        
        # PÁGINA 3: FORMULARIO DE LIBRO
        self.ui.btnVolverDesdeFormLibro.clicked.connect(self.volver_al_menu)
        self.ui.btnGuardarLibro.clicked.connect(self.guardar_libro)
        self.ui.btnCancelarLibro.clicked.connect(self.cancelar_libro)
        
        # Menú
        self.ui.actionSalir.triggered.connect(self.salir_aplicacion)
        self.ui.actionConsultaLibros.triggered.connect(self.ir_a_consulta_libros)
        self.ui.actionGestionAutores.triggered.connect(self.ir_a_gestion_autores)
        self.ui.actionAgregarLibro.triggered.connect(self.ir_a_form_libro_nuevo)
        self.ui.actionAcercaDe.triggered.connect(self.mostrar_acerca_de)
    
    # ========== NAVEGACIÓN ==========
    
    def volver_al_menu(self):
        """Vuelve al menú principal"""
        self.ui.stackedWidget.setCurrentIndex(0)
    
    def ir_a_consulta_libros(self):
        """Cambia a la página de consulta de libros"""
        self.ui.stackedWidget.setCurrentIndex(1)
        self.cargar_libros()
        self.cargar_autores_filtro()
    
    def ir_a_gestion_autores(self):
        """Cambia a la página de gestión de autores"""
        self.ui.stackedWidget.setCurrentIndex(2)
        self.cargar_autores()
        self.limpiar_formulario_autor()
    
    def ir_a_form_libro_nuevo(self):
        """Cambia al formulario de libro (nuevo)"""
        self.libro_en_edicion = None
        self.ui.stackedWidget.setCurrentIndex(3)
        self.limpiar_formulario_libro()
        self.cargar_autores_combo()
    
    def ir_a_form_libro_editar(self, libro):
        """Cambia al formulario de libro (edición)"""
        self.libro_en_edicion = libro
        self.ui.stackedWidget.setCurrentIndex(3)
        self.cargar_autores_combo()
        self.cargar_datos_libro(libro)
    
    # ========== CONSULTA DE LIBROS ==========
    
    def cargar_libros(self, libros=None):
        """Carga libros en la tabla"""
        if libros is None:
            libros = LibroController.obtener_todos()
        
        self.ui.tableLibros.setRowCount(0)
        for libro in libros:
            row = self.ui.tableLibros.rowCount()
            self.ui.tableLibros.insertRow(row)
            self.ui.tableLibros.setItem(row, 0, QTableWidgetItem(str(libro.id)))
            self.ui.tableLibros.setItem(row, 1, QTableWidgetItem(libro.titulo))
            self.ui.tableLibros.setItem(row, 2, QTableWidgetItem(str(libro.anio)))
            self.ui.tableLibros.setItem(row, 3, QTableWidgetItem(libro.nombre_autor))
            self.ui.tableLibros.setItem(row, 4, QTableWidgetItem(libro.pais_autor))
        
        self.ui.tableLibros.resizeColumnsToContents()
    
    def cargar_autores_filtro(self):
        """Carga autores en el ComboBox de filtro"""
        self.ui.cmbFiltroAutor.clear()
        self.ui.cmbFiltroAutor.addItem("Todos los autores", None)
        
        autores = AutorController.obtener_todos()
        for autor in autores:
            self.ui.cmbFiltroAutor.addItem(str(autor), autor.id)
    
    def buscar_libros(self):
        """Busca libros según los filtros"""
        titulo = self.ui.txtFiltroTitulo.text().strip()
        id_autor = self.ui.cmbFiltroAutor.currentData()
        
        libros = LibroController.buscar(
            titulo if titulo else None,
            id_autor
        )
        self.cargar_libros(libros)
    
    def limpiar_filtros_libros(self):
        """Limpia los filtros y muestra todos los libros"""
        self.ui.txtFiltroTitulo.clear()
        self.ui.cmbFiltroAutor.setCurrentIndex(0)
        self.cargar_libros()
    
    def editar_libro_seleccionado(self):
        """Edita el libro seleccionado en la tabla"""
        fila_actual = self.ui.tableLibros.currentRow()
        if fila_actual < 0:
            QMessageBox.warning(self, "Advertencia", 
                              "⚠️ Seleccione un libro de la tabla")
            return
        
        id_libro = int(self.ui.tableLibros.item(fila_actual, 0).text())
        libro = LibroController.obtener_por_id(id_libro)
        if libro:
            self.ir_a_form_libro_editar(libro)
    
    def eliminar_libro_seleccionado(self):
        """Elimina el libro seleccionado"""
        fila_actual = self.ui.tableLibros.currentRow()
        if fila_actual < 0:
            QMessageBox.warning(self, "Advertencia", 
                              "Seleccione un libro de la tabla")
            return
        
        id_libro = int(self.ui.tableLibros.item(fila_actual, 0).text())
        if LibroController.eliminar_libro(id_libro, self):
            self.cargar_libros()
    
    # ========== GESTIÓN DE AUTORES ==========
    
    def cargar_autores(self):
        """Carga autores en la tabla"""
        autores = AutorController.obtener_todos()
        self.ui.tableAutores.setRowCount(0)
        for autor in autores:
            row = self.ui.tableAutores.rowCount()
            self.ui.tableAutores.insertRow(row)
            self.ui.tableAutores.setItem(row, 0, QTableWidgetItem(str(autor.id)))
            self.ui.tableAutores.setItem(row, 1, QTableWidgetItem(autor.nombre))
            self.ui.tableAutores.setItem(row, 2, QTableWidgetItem(autor.pais))
        
        self.ui.tableAutores.resizeColumnsToContents()
    
    def nuevo_autor(self):
        """Prepara el formulario para un nuevo autor"""
        self.autor_en_edicion = None
        self.limpiar_formulario_autor()
        self.ui.txtAutorNombre.setFocus()
    
    def limpiar_formulario_autor(self):
        """Limpia el formulario de autor"""
        self.ui.txtAutorID.clear()
        self.ui.txtAutorNombre.clear()
        self.ui.txtAutorPais.clear()
        self.autor_en_edicion = None
    
    def guardar_autor(self):
        """Guarda o actualiza un autor"""
        nombre = self.ui.txtAutorNombre.text().strip()
        pais = self.ui.txtAutorPais.text().strip()
        
        if self.autor_en_edicion:
            # Actualizar
            if AutorController.actualizar_autor(self.autor_en_edicion, nombre, pais, self):
                self.cargar_autores()
                self.limpiar_formulario_autor()
        else:
            # Crear nuevo
            if AutorController.crear_autor(nombre, pais, self):
                self.cargar_autores()
                self.limpiar_formulario_autor()
    
    def cancelar_autor(self):
        """Cancela la edición del autor"""
        self.limpiar_formulario_autor()
    
    def editar_autor_seleccionado(self):
        """Carga el autor seleccionado en el formulario"""
        fila_actual = self.ui.tableAutores.currentRow()
        if fila_actual < 0:
            QMessageBox.warning(self, "Advertencia", 
                              "⚠️ Seleccione un autor de la tabla")
            return
        
        id_autor = int(self.ui.tableAutores.item(fila_actual, 0).text())
        nombre = self.ui.tableAutores.item(fila_actual, 1).text()
        pais = self.ui.tableAutores.item(fila_actual, 2).text()
        
        self.autor_en_edicion = id_autor
        self.ui.txtAutorID.setText(str(id_autor))
        self.ui.txtAutorNombre.setText(nombre)
        self.ui.txtAutorPais.setText(pais)
    
    def eliminar_autor_seleccionado(self):
        """Elimina el autor seleccionado"""
        fila_actual = self.ui.tableAutores.currentRow()
        if fila_actual < 0:
            QMessageBox.warning(self, "Advertencia", 
                              "Seleccione un autor de la tabla")
            return
        
        id_autor = int(self.ui.tableAutores.item(fila_actual, 0).text())
        if AutorController.eliminar_autor(id_autor, self):
            self.cargar_autores()
            self.limpiar_formulario_autor()
    
    def seleccion_autor_cambiada(self):
        """Se ejecuta cuando cambia la selección en la tabla de autores"""
        pass  # Puedes agregar lógica adicional si es necesario
    
    # ========== FORMULARIO DE LIBRO ==========
    
    def cargar_autores_combo(self):
        """Carga autores en el ComboBox del formulario de libro"""
        self.ui.cmbLibroAutor.clear()
        autores = AutorController.obtener_todos()
        for autor in autores:
            self.ui.cmbLibroAutor.addItem(str(autor), autor.id)
    
    def limpiar_formulario_libro(self):
        """Limpia el formulario de libro"""
        self.ui.txtLibroID.clear()
        self.ui.txtLibroTitulo.clear()
        self.ui.spinLibroAnio.setValue(2025)
        self.ui.cmbLibroAutor.setCurrentIndex(0)
        self.libro_en_edicion = None
        self.ui.lblTituloFormLibro.setText("Añadir Libro")
    
    def cargar_datos_libro(self, libro):
        """Carga los datos de un libro en el formulario"""
        self.ui.txtLibroID.setText(str(libro.id))
        self.ui.txtLibroTitulo.setText(libro.titulo)
        self.ui.spinLibroAnio.setValue(libro.anio)
        
        # Seleccionar el autor en el combo
        index = self.ui.cmbLibroAutor.findData(libro.id_autor)
        if index >= 0:
            self.ui.cmbLibroAutor.setCurrentIndex(index)
        
        self.ui.lblTituloFormLibro.setText("Editar Libro")
    
    def guardar_libro(self):
        """Guarda o actualiza un libro"""
        titulo = self.ui.txtLibroTitulo.text().strip()
        anio = self.ui.spinLibroAnio.value()
        id_autor = self.ui.cmbLibroAutor.currentData()
        
        if self.libro_en_edicion:
            # Actualizar
            if LibroController.actualizar_libro(self.libro_en_edicion.id, titulo, anio, id_autor, self):
                self.ir_a_consulta_libros()
        else:
            # Crear nuevo
            if LibroController.crear_libro(titulo, anio, id_autor, self):
                self.ir_a_consulta_libros()
    
    def cancelar_libro(self):
        """Cancela la edición del libro"""
        self.volver_al_menu()
    
    # ========== OTRAS FUNCIONES ==========
    
    def salir_aplicacion(self):
        """Cierra la aplicación"""
        msg = QMessageBox(self)
        msg.setWindowTitle("Salir")
        msg.setText("¿Está seguro de salir de la aplicación?")
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        
        # cambiar texto de los botones a español
        btn_si = msg.button(QMessageBox.Yes)
        btn_si.setText("Sí")
        btn_no = msg.button(QMessageBox.No)
        btn_no.setText("No")
        
        respuesta = msg.exec()
        if respuesta == QMessageBox.Yes:
            self.close()
    
    def mostrar_acerca_de(self):
        """Muestra información sobre la aplicación"""
        QMessageBox.about(
            self, "Acerca de",
            "Gestor de Inventario de Biblioteca\n\n"
            "Versión 1.0\n\n"
            "Sistema de gestión de libros y autores\n"
            "con base de datos MySQL.\n\n"
            "Patrón MVC con PySide6"
        )
