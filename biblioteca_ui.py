# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'biblioteca.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QFormLayout,
    QGridLayout, QGroupBox, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QSpacerItem,
    QSpinBox, QStackedWidget, QStatusBar, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(950, 700)
        self.actionSalir = QAction(MainWindow)
        self.actionSalir.setObjectName(u"actionSalir")
        self.actionConsultaLibros = QAction(MainWindow)
        self.actionConsultaLibros.setObjectName(u"actionConsultaLibros")
        self.actionGestionAutores = QAction(MainWindow)
        self.actionGestionAutores.setObjectName(u"actionGestionAutores")
        self.actionAgregarLibro = QAction(MainWindow)
        self.actionAgregarLibro.setObjectName(u"actionAgregarLibro")
        self.actionAcercaDe = QAction(MainWindow)
        self.actionAcercaDe.setObjectName(u"actionAcercaDe")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.pageMenu = QWidget()
        self.pageMenu.setObjectName(u"pageMenu")
        self.verticalLayout_menu = QVBoxLayout(self.pageMenu)
        self.verticalLayout_menu.setObjectName(u"verticalLayout_menu")
        self.lblTitulo = QLabel(self.pageMenu)
        self.lblTitulo.setObjectName(u"lblTitulo")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.lblTitulo.setFont(font)
        self.lblTitulo.setAlignment(Qt.AlignCenter)

        self.verticalLayout_menu.addWidget(self.lblTitulo)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_menu.addItem(self.verticalSpacer)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.btnConsultaLibros = QPushButton(self.pageMenu)
        self.btnConsultaLibros.setObjectName(u"btnConsultaLibros")
        self.btnConsultaLibros.setMinimumSize(QSize(200, 80))
        font1 = QFont()
        font1.setPointSize(12)
        self.btnConsultaLibros.setFont(font1)

        self.gridLayout.addWidget(self.btnConsultaLibros, 0, 0, 1, 1)

        self.btnGestionAutores = QPushButton(self.pageMenu)
        self.btnGestionAutores.setObjectName(u"btnGestionAutores")
        self.btnGestionAutores.setMinimumSize(QSize(200, 80))
        self.btnGestionAutores.setFont(font1)

        self.gridLayout.addWidget(self.btnGestionAutores, 0, 1, 1, 1)

        self.btnAgregarLibro = QPushButton(self.pageMenu)
        self.btnAgregarLibro.setObjectName(u"btnAgregarLibro")
        self.btnAgregarLibro.setMinimumSize(QSize(200, 80))
        self.btnAgregarLibro.setFont(font1)

        self.gridLayout.addWidget(self.btnAgregarLibro, 1, 0, 1, 1)

        self.btnSalir = QPushButton(self.pageMenu)
        self.btnSalir.setObjectName(u"btnSalir")
        self.btnSalir.setMinimumSize(QSize(200, 80))
        self.btnSalir.setFont(font1)

        self.gridLayout.addWidget(self.btnSalir, 1, 1, 1, 1)


        self.verticalLayout_menu.addLayout(self.gridLayout)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_menu.addItem(self.verticalSpacer_2)

        self.stackedWidget.addWidget(self.pageMenu)
        self.pageConsultaLibros = QWidget()
        self.pageConsultaLibros.setObjectName(u"pageConsultaLibros")
        self.verticalLayout_consulta = QVBoxLayout(self.pageConsultaLibros)
        self.verticalLayout_consulta.setObjectName(u"verticalLayout_consulta")
        self.lblTituloConsulta = QLabel(self.pageConsultaLibros)
        self.lblTituloConsulta.setObjectName(u"lblTituloConsulta")
        font2 = QFont()
        font2.setPointSize(14)
        font2.setBold(True)
        self.lblTituloConsulta.setFont(font2)
        self.lblTituloConsulta.setAlignment(Qt.AlignCenter)

        self.verticalLayout_consulta.addWidget(self.lblTituloConsulta)

        self.groupBoxFiltros = QGroupBox(self.pageConsultaLibros)
        self.groupBoxFiltros.setObjectName(u"groupBoxFiltros")
        self.horizontalLayout_filtros = QHBoxLayout(self.groupBoxFiltros)
        self.horizontalLayout_filtros.setObjectName(u"horizontalLayout_filtros")
        self.lblFiltroTitulo = QLabel(self.groupBoxFiltros)
        self.lblFiltroTitulo.setObjectName(u"lblFiltroTitulo")

        self.horizontalLayout_filtros.addWidget(self.lblFiltroTitulo)

        self.txtFiltroTitulo = QLineEdit(self.groupBoxFiltros)
        self.txtFiltroTitulo.setObjectName(u"txtFiltroTitulo")

        self.horizontalLayout_filtros.addWidget(self.txtFiltroTitulo)

        self.lblFiltroAutor = QLabel(self.groupBoxFiltros)
        self.lblFiltroAutor.setObjectName(u"lblFiltroAutor")

        self.horizontalLayout_filtros.addWidget(self.lblFiltroAutor)

        self.cmbFiltroAutor = QComboBox(self.groupBoxFiltros)
        self.cmbFiltroAutor.addItem("")
        self.cmbFiltroAutor.setObjectName(u"cmbFiltroAutor")

        self.horizontalLayout_filtros.addWidget(self.cmbFiltroAutor)

        self.btnBuscar = QPushButton(self.groupBoxFiltros)
        self.btnBuscar.setObjectName(u"btnBuscar")

        self.horizontalLayout_filtros.addWidget(self.btnBuscar)

        self.btnLimpiar = QPushButton(self.groupBoxFiltros)
        self.btnLimpiar.setObjectName(u"btnLimpiar")

        self.horizontalLayout_filtros.addWidget(self.btnLimpiar)


        self.verticalLayout_consulta.addWidget(self.groupBoxFiltros)

        self.tableLibros = QTableWidget(self.pageConsultaLibros)
        if (self.tableLibros.columnCount() < 5):
            self.tableLibros.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableLibros.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableLibros.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableLibros.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableLibros.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableLibros.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableLibros.setObjectName(u"tableLibros")
        self.tableLibros.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableLibros.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tableLibros.setSortingEnabled(True)

        self.verticalLayout_consulta.addWidget(self.tableLibros)

        self.horizontalLayout_btns_consulta = QHBoxLayout()
        self.horizontalLayout_btns_consulta.setObjectName(u"horizontalLayout_btns_consulta")
        self.btnVolverDesdeConsulta = QPushButton(self.pageConsultaLibros)
        self.btnVolverDesdeConsulta.setObjectName(u"btnVolverDesdeConsulta")
        self.btnVolverDesdeConsulta.setMinimumSize(QSize(120, 35))

        self.horizontalLayout_btns_consulta.addWidget(self.btnVolverDesdeConsulta)

        self.horizontalSpacer_consulta = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_btns_consulta.addItem(self.horizontalSpacer_consulta)

        self.btnEditarLibro = QPushButton(self.pageConsultaLibros)
        self.btnEditarLibro.setObjectName(u"btnEditarLibro")
        self.btnEditarLibro.setMinimumSize(QSize(120, 35))

        self.horizontalLayout_btns_consulta.addWidget(self.btnEditarLibro)

        self.btnEliminarLibro = QPushButton(self.pageConsultaLibros)
        self.btnEliminarLibro.setObjectName(u"btnEliminarLibro")
        self.btnEliminarLibro.setMinimumSize(QSize(120, 35))

        self.horizontalLayout_btns_consulta.addWidget(self.btnEliminarLibro)


        self.verticalLayout_consulta.addLayout(self.horizontalLayout_btns_consulta)

        self.stackedWidget.addWidget(self.pageConsultaLibros)
        self.pageGestionAutores = QWidget()
        self.pageGestionAutores.setObjectName(u"pageGestionAutores")
        self.verticalLayout_autores = QVBoxLayout(self.pageGestionAutores)
        self.verticalLayout_autores.setObjectName(u"verticalLayout_autores")
        self.lblTituloAutores = QLabel(self.pageGestionAutores)
        self.lblTituloAutores.setObjectName(u"lblTituloAutores")
        self.lblTituloAutores.setFont(font2)
        self.lblTituloAutores.setAlignment(Qt.AlignCenter)

        self.verticalLayout_autores.addWidget(self.lblTituloAutores)

        self.groupBoxFormularioAutor = QGroupBox(self.pageGestionAutores)
        self.groupBoxFormularioAutor.setObjectName(u"groupBoxFormularioAutor")
        self.formLayout_autor = QFormLayout(self.groupBoxFormularioAutor)
        self.formLayout_autor.setObjectName(u"formLayout_autor")
        self.lblAutorID = QLabel(self.groupBoxFormularioAutor)
        self.lblAutorID.setObjectName(u"lblAutorID")

        self.formLayout_autor.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblAutorID)

        self.txtAutorID = QLineEdit(self.groupBoxFormularioAutor)
        self.txtAutorID.setObjectName(u"txtAutorID")
        self.txtAutorID.setEnabled(False)

        self.formLayout_autor.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txtAutorID)

        self.lblAutorNombre = QLabel(self.groupBoxFormularioAutor)
        self.lblAutorNombre.setObjectName(u"lblAutorNombre")

        self.formLayout_autor.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblAutorNombre)

        self.txtAutorNombre = QLineEdit(self.groupBoxFormularioAutor)
        self.txtAutorNombre.setObjectName(u"txtAutorNombre")

        self.formLayout_autor.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtAutorNombre)

        self.lblAutorPais = QLabel(self.groupBoxFormularioAutor)
        self.lblAutorPais.setObjectName(u"lblAutorPais")

        self.formLayout_autor.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lblAutorPais)

        self.txtAutorPais = QLineEdit(self.groupBoxFormularioAutor)
        self.txtAutorPais.setObjectName(u"txtAutorPais")

        self.formLayout_autor.setWidget(2, QFormLayout.ItemRole.FieldRole, self.txtAutorPais)


        self.verticalLayout_autores.addWidget(self.groupBoxFormularioAutor)

        self.horizontalLayout_form_autores = QHBoxLayout()
        self.horizontalLayout_form_autores.setObjectName(u"horizontalLayout_form_autores")
        self.btnNuevoAutor = QPushButton(self.pageGestionAutores)
        self.btnNuevoAutor.setObjectName(u"btnNuevoAutor")
        self.btnNuevoAutor.setMinimumSize(QSize(100, 35))

        self.horizontalLayout_form_autores.addWidget(self.btnNuevoAutor)

        self.btnGuardarAutor = QPushButton(self.pageGestionAutores)
        self.btnGuardarAutor.setObjectName(u"btnGuardarAutor")
        self.btnGuardarAutor.setMinimumSize(QSize(100, 35))

        self.horizontalLayout_form_autores.addWidget(self.btnGuardarAutor)

        self.btnCancelarAutor = QPushButton(self.pageGestionAutores)
        self.btnCancelarAutor.setObjectName(u"btnCancelarAutor")
        self.btnCancelarAutor.setMinimumSize(QSize(100, 35))

        self.horizontalLayout_form_autores.addWidget(self.btnCancelarAutor)

        self.horizontalSpacer_form_autores = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_form_autores.addItem(self.horizontalSpacer_form_autores)


        self.verticalLayout_autores.addLayout(self.horizontalLayout_form_autores)

        self.tableAutores = QTableWidget(self.pageGestionAutores)
        if (self.tableAutores.columnCount() < 3):
            self.tableAutores.setColumnCount(3)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableAutores.setHorizontalHeaderItem(0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableAutores.setHorizontalHeaderItem(1, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableAutores.setHorizontalHeaderItem(2, __qtablewidgetitem7)
        self.tableAutores.setObjectName(u"tableAutores")
        self.tableAutores.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableAutores.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tableAutores.setSortingEnabled(True)

        self.verticalLayout_autores.addWidget(self.tableAutores)

        self.horizontalLayout_btns_autores = QHBoxLayout()
        self.horizontalLayout_btns_autores.setObjectName(u"horizontalLayout_btns_autores")
        self.btnVolverDesdeAutores = QPushButton(self.pageGestionAutores)
        self.btnVolverDesdeAutores.setObjectName(u"btnVolverDesdeAutores")
        self.btnVolverDesdeAutores.setMinimumSize(QSize(120, 35))

        self.horizontalLayout_btns_autores.addWidget(self.btnVolverDesdeAutores)

        self.horizontalSpacer_btns_autores = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_btns_autores.addItem(self.horizontalSpacer_btns_autores)

        self.btnEditarAutor = QPushButton(self.pageGestionAutores)
        self.btnEditarAutor.setObjectName(u"btnEditarAutor")
        self.btnEditarAutor.setMinimumSize(QSize(120, 35))

        self.horizontalLayout_btns_autores.addWidget(self.btnEditarAutor)

        self.btnEliminarAutor = QPushButton(self.pageGestionAutores)
        self.btnEliminarAutor.setObjectName(u"btnEliminarAutor")
        self.btnEliminarAutor.setMinimumSize(QSize(120, 35))

        self.horizontalLayout_btns_autores.addWidget(self.btnEliminarAutor)


        self.verticalLayout_autores.addLayout(self.horizontalLayout_btns_autores)

        self.stackedWidget.addWidget(self.pageGestionAutores)
        self.pageFormLibro = QWidget()
        self.pageFormLibro.setObjectName(u"pageFormLibro")
        self.verticalLayout_form_libro = QVBoxLayout(self.pageFormLibro)
        self.verticalLayout_form_libro.setObjectName(u"verticalLayout_form_libro")
        self.lblTituloFormLibro = QLabel(self.pageFormLibro)
        self.lblTituloFormLibro.setObjectName(u"lblTituloFormLibro")
        self.lblTituloFormLibro.setFont(font2)
        self.lblTituloFormLibro.setAlignment(Qt.AlignCenter)

        self.verticalLayout_form_libro.addWidget(self.lblTituloFormLibro)

        self.verticalSpacer_form_libro_top = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_form_libro.addItem(self.verticalSpacer_form_libro_top)

        self.groupBoxDatosLibro = QGroupBox(self.pageFormLibro)
        self.groupBoxDatosLibro.setObjectName(u"groupBoxDatosLibro")
        self.groupBoxDatosLibro.setAlignment(Qt.AlignCenter)
        self.formLayout_libro = QFormLayout(self.groupBoxDatosLibro)
        self.formLayout_libro.setObjectName(u"formLayout_libro")
        self.lblLibroID = QLabel(self.groupBoxDatosLibro)
        self.lblLibroID.setObjectName(u"lblLibroID")

        self.formLayout_libro.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblLibroID)

        self.txtLibroID = QLineEdit(self.groupBoxDatosLibro)
        self.txtLibroID.setObjectName(u"txtLibroID")
        self.txtLibroID.setEnabled(False)

        self.formLayout_libro.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txtLibroID)

        self.lblLibroTitulo = QLabel(self.groupBoxDatosLibro)
        self.lblLibroTitulo.setObjectName(u"lblLibroTitulo")

        self.formLayout_libro.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblLibroTitulo)

        self.txtLibroTitulo = QLineEdit(self.groupBoxDatosLibro)
        self.txtLibroTitulo.setObjectName(u"txtLibroTitulo")

        self.formLayout_libro.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtLibroTitulo)

        self.lblLibroAnio = QLabel(self.groupBoxDatosLibro)
        self.lblLibroAnio.setObjectName(u"lblLibroAnio")

        self.formLayout_libro.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lblLibroAnio)

        self.spinLibroAnio = QSpinBox(self.groupBoxDatosLibro)
        self.spinLibroAnio.setObjectName(u"spinLibroAnio")
        self.spinLibroAnio.setMinimum(1000)
        self.spinLibroAnio.setMaximum(2100)
        self.spinLibroAnio.setValue(2025)

        self.formLayout_libro.setWidget(2, QFormLayout.ItemRole.FieldRole, self.spinLibroAnio)

        self.lblLibroAutor = QLabel(self.groupBoxDatosLibro)
        self.lblLibroAutor.setObjectName(u"lblLibroAutor")

        self.formLayout_libro.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lblLibroAutor)

        self.cmbLibroAutor = QComboBox(self.groupBoxDatosLibro)
        self.cmbLibroAutor.setObjectName(u"cmbLibroAutor")
        self.cmbLibroAutor.setEditable(False)

        self.formLayout_libro.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cmbLibroAutor)


        self.verticalLayout_form_libro.addWidget(self.groupBoxDatosLibro)

        self.verticalSpacer_form_libro_bottom = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_form_libro.addItem(self.verticalSpacer_form_libro_bottom)

        self.horizontalLayout_btns_libro = QHBoxLayout()
        self.horizontalLayout_btns_libro.setObjectName(u"horizontalLayout_btns_libro")
        self.btnVolverDesdeFormLibro = QPushButton(self.pageFormLibro)
        self.btnVolverDesdeFormLibro.setObjectName(u"btnVolverDesdeFormLibro")
        self.btnVolverDesdeFormLibro.setMinimumSize(QSize(120, 40))
        font3 = QFont()
        font3.setPointSize(10)
        self.btnVolverDesdeFormLibro.setFont(font3)

        self.horizontalLayout_btns_libro.addWidget(self.btnVolverDesdeFormLibro)

        self.horizontalSpacer_btns_libro = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_btns_libro.addItem(self.horizontalSpacer_btns_libro)

        self.btnGuardarLibro = QPushButton(self.pageFormLibro)
        self.btnGuardarLibro.setObjectName(u"btnGuardarLibro")
        self.btnGuardarLibro.setMinimumSize(QSize(120, 40))
        self.btnGuardarLibro.setFont(font3)

        self.horizontalLayout_btns_libro.addWidget(self.btnGuardarLibro)

        self.btnCancelarLibro = QPushButton(self.pageFormLibro)
        self.btnCancelarLibro.setObjectName(u"btnCancelarLibro")
        self.btnCancelarLibro.setMinimumSize(QSize(120, 40))
        self.btnCancelarLibro.setFont(font3)

        self.horizontalLayout_btns_libro.addWidget(self.btnCancelarLibro)


        self.verticalLayout_form_libro.addLayout(self.horizontalLayout_btns_libro)

        self.stackedWidget.addWidget(self.pageFormLibro)

        self.verticalLayout.addWidget(self.stackedWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 950, 33))
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        self.menuGestion = QMenu(self.menubar)
        self.menuGestion.setObjectName(u"menuGestion")
        self.menuAyuda = QMenu(self.menubar)
        self.menuAyuda.setObjectName(u"menuAyuda")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menubar.addAction(self.menuGestion.menuAction())
        self.menubar.addAction(self.menuAyuda.menuAction())
        self.menuArchivo.addAction(self.actionSalir)
        self.menuGestion.addAction(self.actionConsultaLibros)
        self.menuGestion.addAction(self.actionGestionAutores)
        self.menuGestion.addAction(self.actionAgregarLibro)
        self.menuAyuda.addAction(self.actionAcercaDe)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Gestor de Inventario de Biblioteca", None))
        self.actionSalir.setText(QCoreApplication.translate("MainWindow", u"Salir", None))
        self.actionConsultaLibros.setText(QCoreApplication.translate("MainWindow", u"Consulta de Libros", None))
        self.actionGestionAutores.setText(QCoreApplication.translate("MainWindow", u"Gesti\u00f3n de Autores", None))
        self.actionAgregarLibro.setText(QCoreApplication.translate("MainWindow", u"A\u00f1adir Libro", None))
        self.actionAcercaDe.setText(QCoreApplication.translate("MainWindow", u"Acerca de", None))
        self.lblTitulo.setText(QCoreApplication.translate("MainWindow", u"Gestor de Biblioteca", None))
        self.btnConsultaLibros.setText(QCoreApplication.translate("MainWindow", u"Consulta de Libros", None))
        self.btnGestionAutores.setText(QCoreApplication.translate("MainWindow", u"Gesti\u00f3n de Autores", None))
        self.btnAgregarLibro.setText(QCoreApplication.translate("MainWindow", u"A\u00f1adir Libro", None))
        self.btnSalir.setText(QCoreApplication.translate("MainWindow", u"Salir", None))
        self.lblTituloConsulta.setText(QCoreApplication.translate("MainWindow", u"\ud83d\udcd6 Consulta y B\u00fasqueda de Libros", None))
        self.groupBoxFiltros.setTitle(QCoreApplication.translate("MainWindow", u"Filtros de B\u00fasqueda", None))
        self.lblFiltroTitulo.setText(QCoreApplication.translate("MainWindow", u"T\u00edtulo:", None))
        self.txtFiltroTitulo.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Buscar por t\u00edtulo...", None))
        self.lblFiltroAutor.setText(QCoreApplication.translate("MainWindow", u"Autor:", None))
        self.cmbFiltroAutor.setItemText(0, QCoreApplication.translate("MainWindow", u"Todos los autores", None))

        self.btnBuscar.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.btnLimpiar.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        ___qtablewidgetitem = self.tableLibros.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tableLibros.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"T\u00edtulo", None));
        ___qtablewidgetitem2 = self.tableLibros.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"A\u00f1o", None));
        ___qtablewidgetitem3 = self.tableLibros.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Autor", None));
        ___qtablewidgetitem4 = self.tableLibros.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Pa\u00eds del Autor", None));
        self.btnVolverDesdeConsulta.setText(QCoreApplication.translate("MainWindow", u"Volver", None))
        self.btnEditarLibro.setText(QCoreApplication.translate("MainWindow", u"Editar", None))
        self.btnEliminarLibro.setText(QCoreApplication.translate("MainWindow", u"Eliminar", None))
        self.lblTituloAutores.setText(QCoreApplication.translate("MainWindow", u"\u270d\ufe0f Gesti\u00f3n de Autores (CRUD)", None))
        self.groupBoxFormularioAutor.setTitle(QCoreApplication.translate("MainWindow", u"Datos del Autor", None))
        self.lblAutorID.setText(QCoreApplication.translate("MainWindow", u"ID:", None))
        self.txtAutorID.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Autoincremental", None))
        self.lblAutorNombre.setText(QCoreApplication.translate("MainWindow", u"Nombre:", None))
        self.txtAutorNombre.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Nombre del autor", None))
        self.lblAutorPais.setText(QCoreApplication.translate("MainWindow", u"Pa\u00eds:", None))
        self.txtAutorPais.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Pa\u00eds de origen", None))
        self.btnNuevoAutor.setText(QCoreApplication.translate("MainWindow", u"Nuevo", None))
        self.btnGuardarAutor.setText(QCoreApplication.translate("MainWindow", u"Guardar", None))
        self.btnCancelarAutor.setText(QCoreApplication.translate("MainWindow", u"Cancelar", None))
        ___qtablewidgetitem5 = self.tableAutores.horizontalHeaderItem(0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem6 = self.tableAutores.horizontalHeaderItem(1)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Nombre", None));
        ___qtablewidgetitem7 = self.tableAutores.horizontalHeaderItem(2)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Pa\u00eds", None));
        self.btnVolverDesdeAutores.setText(QCoreApplication.translate("MainWindow", u"Volver", None))
        self.btnEditarAutor.setText(QCoreApplication.translate("MainWindow", u"Editar", None))
        self.btnEliminarAutor.setText(QCoreApplication.translate("MainWindow", u"Eliminar", None))
        self.lblTituloFormLibro.setText(QCoreApplication.translate("MainWindow", u"A\u00f1adir/Editar Libro", None))
        self.groupBoxDatosLibro.setTitle(QCoreApplication.translate("MainWindow", u"Datos del Libro", None))
        self.lblLibroID.setText(QCoreApplication.translate("MainWindow", u"ID:", None))
        self.txtLibroID.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Autoincremental", None))
        self.lblLibroTitulo.setText(QCoreApplication.translate("MainWindow", u"T\u00edtulo:", None))
        self.txtLibroTitulo.setPlaceholderText(QCoreApplication.translate("MainWindow", u"T\u00edtulo del libro", None))
        self.lblLibroAnio.setText(QCoreApplication.translate("MainWindow", u"A\u00f1o:", None))
        self.lblLibroAutor.setText(QCoreApplication.translate("MainWindow", u"Autor:", None))
        self.btnVolverDesdeFormLibro.setText(QCoreApplication.translate("MainWindow", u"Volver", None))
        self.btnGuardarLibro.setText(QCoreApplication.translate("MainWindow", u"Guardar", None))
        self.btnCancelarLibro.setText(QCoreApplication.translate("MainWindow", u"Cancelar", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
        self.menuGestion.setTitle(QCoreApplication.translate("MainWindow", u"Gesti\u00f3n", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("MainWindow", u"Ayuda", None))
    # retranslateUi

