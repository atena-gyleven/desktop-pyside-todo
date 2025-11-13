import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QHBoxLayout, QLineEdit, QPushButton, QListWidget, QMessageBox
)


class TodoApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("To-Do PySide6")
        self.resize(400, 300)

        self.layout = QVBoxLayout(self)

        self.list_widget = QListWidget()
        self.layout.addWidget(self.list_widget)

        input_layout = QHBoxLayout()
        self.input = QLineEdit()
        self.input.setPlaceholderText("Nueva tarea...")
        self.add_button = QPushButton("Añadir")
        self.delete_button = QPushButton("Eliminar seleccionada")

        input_layout.addWidget(self.input)
        input_layout.addWidget(self.add_button)

        self.layout.addLayout(input_layout)
        self.layout.addWidget(self.delete_button)

        self.add_button.clicked.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)

    def add_task(self):
        text = self.input.text().strip()
        if not text:
            QMessageBox.information(self, "Aviso", "Escribe una tarea antes de añadir.")
            return
        self.list_widget.addItem(text)
        self.input.clear()

    def delete_task(self):
        item = self.list_widget.currentItem()
        if item:
            self.list_widget.takeItem(self.list_widget.row(item))
        else:
            QMessageBox.information(self, "Aviso", "Selecciona una tarea para eliminar.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TodoApp()
    window.show()
    sys.exit(app.exec())
