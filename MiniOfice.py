import sys
from typing import Optional

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTextEdit,
    QAction,
    QToolBar,
    QStatusBar,
    QLabel,
    QColorDialog,
    QFontDialog,
    QFileDialog,
    QInputDialog,
    QMessageBox,
)
from PyQt5.QtGui import QIcon, QKeySequence, QColor, QFont, QPalette
from PyQt5.QtCore import Qt, QSize


class MiniWord(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Mini Word")
        self.resize(800, 600)

        
        self.text_edit: QTextEdit = QTextEdit(self)
        self.setCentralWidget(self.text_edit)
        self.text_edit.textChanged.connect(self.update_word_count)

        
        self.current_file: Optional[str] = None

        
        self._create_actions()
        self._create_menu_bar()
        self._create_tool_bar()
        self._create_status_bar()

 
    def _create_actions(self) -> None:
        
        self.new_action = QAction(QIcon.fromTheme("document-new"), "Nuevo", self)
        self.new_action.setShortcut(QKeySequence.New)
        self.new_action.setStatusTip("Crear un nuevo documento")
        self.new_action.triggered.connect(self.new_file)

        self.open_action = QAction(QIcon.fromTheme("document-open"), "Abrir", self)
        self.open_action.setShortcut(QKeySequence.Open)
        self.open_action.setStatusTip("Abrir un documento existente")
        self.open_action.triggered.connect(self.open_file)

        self.save_action = QAction(QIcon.fromTheme("document-save"), "Guardar", self)
        self.save_action.setShortcut(QKeySequence.Save)
        self.save_action.setStatusTip("Guardar el documento actual")
        self.save_action.triggered.connect(self.save_file)

        self.exit_action = QAction(QIcon.fromTheme("application-exit"), "Salir", self)
        self.exit_action.setShortcut(QKeySequence.Quit)
        self.exit_action.setStatusTip("Salir de la aplicación")
        self.exit_action.triggered.connect(self.close)

        
        self.undo_action = QAction(QIcon.fromTheme("edit-undo"), "Deshacer", self)
        self.undo_action.setShortcut(QKeySequence.Undo)
        self.undo_action.setStatusTip("Deshacer la última acción")
        self.undo_action.triggered.connect(self.text_edit.undo)

        self.redo_action = QAction(QIcon.fromTheme("edit-redo"), "Rehacer", self)
        self.redo_action.setShortcut(QKeySequence.Redo)
        self.redo_action.setStatusTip("Rehacer la última acción deshecha")
        self.redo_action.triggered.connect(self.text_edit.redo)

        self.cut_action = QAction(QIcon.fromTheme("edit-cut"), "Cortar", self)
        self.cut_action.setShortcut(QKeySequence.Cut)
        self.cut_action.setStatusTip("Cortar la selección al portapapeles")
        self.cut_action.triggered.connect(self.text_edit.cut)

        self.copy_action = QAction(QIcon.fromTheme("edit-copy"), "Copiar", self)
        self.copy_action.setShortcut(QKeySequence.Copy)
        self.copy_action.setStatusTip("Copiar la selección al portapapeles")
        self.copy_action.triggered.connect(self.text_edit.copy)

        self.paste_action = QAction(QIcon.fromTheme("edit-paste"), "Pegar", self)
        self.paste_action.setShortcut(QKeySequence.Paste)
        self.paste_action.setStatusTip("Pegar el contenido del portapapeles")
        self.paste_action.triggered.connect(self.text_edit.paste)

        
        self.search_action = QAction(QIcon.fromTheme("edit-find"), "Buscar", self)
        self.search_action.setShortcut(QKeySequence.Find)
        self.search_action.setStatusTip("Buscar texto dentro del documento")
        self.search_action.triggered.connect(self.search_text)

        self.replace_action = QAction(QIcon.fromTheme("edit-find-replace"), "Reemplazar", self)
        self.replace_action.setShortcut(QKeySequence.Replace)
        self.replace_action.setStatusTip("Buscar y reemplazar texto en el documento")
        self.replace_action.triggered.connect(self.replace_text)

        
        self.background_action = QAction(QIcon.fromTheme("preferences-desktop-color"), "Color de fondo…", self)
        self.background_action.setStatusTip("Cambiar el color de fondo del área de texto")
        self.background_action.triggered.connect(self.set_background_color)

        self.font_action = QAction(QIcon.fromTheme("preferences-desktop-font"), "Tipo de letra…", self)
        self.font_action.setStatusTip("Cambiar el tipo de letra del área de texto")
        self.font_action.triggered.connect(self.set_font_type)

    def _create_menu_bar(self) -> None:
        menu_bar = self.menuBar()

        
        file_menu = menu_bar.addMenu("Archivo")
        file_menu.addAction(self.new_action)
        file_menu.addAction(self.open_action)
        file_menu.addAction(self.save_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        
        edit_menu = menu_bar.addMenu("Editar")
        edit_menu.addAction(self.undo_action)
        edit_menu.addAction(self.redo_action)
        edit_menu.addSeparator()
        edit_menu.addAction(self.cut_action)
        edit_menu.addAction(self.copy_action)
        edit_menu.addAction(self.paste_action)

        
        edit_menu.addSeparator()
        edit_menu.addAction(self.search_action)
        edit_menu.addAction(self.replace_action)

       
        format_menu = menu_bar.addMenu("Formato")
        format_menu.addAction(self.background_action)
        format_menu.addAction(self.font_action)

    def _create_tool_bar(self) -> None:
        toolbar = QToolBar("Barra de herramientas", self)
        toolbar.setIconSize(QSize(16, 16))  
        self.addToolBar(toolbar)

        for action in [
            self.new_action,
            self.open_action,
            self.save_action,
            self.undo_action,
            self.redo_action,
            self.cut_action,
            self.copy_action,
            self.paste_action,
            self.search_action,
            self.replace_action,
        ]:
            toolbar.addAction(action)

    def _create_status_bar(self) -> None:
        status = QStatusBar(self)
        self.setStatusBar(status)
        self.word_count_label = QLabel("0 palabras")
        # Add word count to the right side of the status bar
        status.addPermanentWidget(self.word_count_label)

    def new_file(self) -> None:
        if not self._confirm_discard_changes():
            return
        self.text_edit.clear()
        self.current_file = None
        self.statusBar().showMessage("Nuevo documento creado", 3000)

    def open_file(self) -> None:
        if not self._confirm_discard_changes():
            return
        path, _ = QFileDialog.getOpenFileName(
            self,
        )
        if path:
            try:
                with open(path, "r", encoding="utf-8") as file:
                    content = file.read()
                self.text_edit.setPlainText(content)
                self.current_file = path
                self.statusBar().showMessage(f"Archivo '{path}' abierto", 3000)
            except Exception as ex:
                QMessageBox.warning(self, "Error", f"No se pudo abrir el archivo:\n{ex}")

    def save_file(self) -> None:
        if self.current_file is None:
            path, _ = QFileDialog.getSaveFileName(
                self,
            )
            if not path:
                # User cancelled
                return
            self.current_file = path
        try:
            with open(self.current_file, "w", encoding="utf-8") as file:
                file.write(self.text_edit.toPlainText())
            self.statusBar().showMessage("Archivo guardado con éxito", 3000)
        except Exception as ex:
            QMessageBox.warning(self, "Error", f"No se pudo guardar el archivo:\n{ex}")

    def search_text(self) -> None:
        term, ok = QInputDialog.getText(
            self, "Buscar", "Texto a buscar:", text=""
        )
        if ok and term:
            # Move the cursor to the beginning for a new search
            cursor = self.text_edit.textCursor()
            cursor.movePosition(cursor.Start)
            self.text_edit.setTextCursor(cursor)
            if not self.text_edit.find(term):
                QMessageBox.information(
                    self, "Buscar", f"No se encontró el texto '{term}'."
                )

    def replace_text(self) -> None:
        search_term, ok1 = QInputDialog.getText(
            self, "Reemplazar", "Texto a buscar:", text=""
        )
        if not ok1 or not search_term:
            return
        replacement, ok2 = QInputDialog.getText(
            self, "Reemplazar", "Reemplazar con:", text=""
        )
        if not ok2:
            return
        text = self.text_edit.toPlainText()
        if search_term not in text:
            QMessageBox.information(
                self, "Reemplazar", f"El texto '{search_term}' no se encuentra."
            )
            return
        new_text = text.replace(search_term, replacement)
        self.text_edit.setPlainText(new_text)
        self.statusBar().showMessage(
            f"Se reemplazó '{search_term}' por '{replacement}'", 3000
        )

    def set_background_color(self) -> None:
        colour: QColor = QColorDialog.getColor(
            self.text_edit.palette().color(QPalette.Base), self, "Seleccione un color de fondo"
        )
        if colour.isValid():
            palette = self.text_edit.palette()
            palette.setColor(self.text_edit.viewport().backgroundRole(), colour)
            self.text_edit.setPalette(palette)
            self.statusBar().showMessage("Color de fondo actualizado", 3000)

    def set_font_type(self) -> None:
        current_font: QFont = self.text_edit.currentFont()
        font, ok = QFontDialog.getFont(current_font, self, "Seleccione un tipo de letra")
        if ok:
            self.text_edit.setFont(font)
            self.statusBar().showMessage("Fuente actualizada", 3000)

    def update_word_count(self) -> None:
        text = self.text_edit.toPlainText().strip()
        if not text:
            count = 0
        else:
            count = len(text.split())
        self.word_count_label.setText(f"{count} palabras")

    def _confirm_discard_changes(self) -> bool:

        if not self.text_edit.document().isModified():
            return True
        reply = QMessageBox.question(
            self,
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        return reply == QMessageBox.Yes


def main() -> None:
    app = QApplication(sys.argv)
    editor = MiniWord()
    editor.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
