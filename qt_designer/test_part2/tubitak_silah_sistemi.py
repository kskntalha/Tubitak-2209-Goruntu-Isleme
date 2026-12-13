# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget


class Tubitak_Silah_Sistemi(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)


if __name__ == "__main__":
    app = QApplication([])
    window = Tubitak_Silah_Sistemi()
    window.show()
    sys.exit(app.exec())
