import sys 
from PyQt5 import QtWidgets

def Window():
    app = QtWidgets.Application(sys.argv)
    pencere = QtWidgets.QWidget()
    pencere.setWindowtitle("PyQt5 Ders 1")

    pencere.show()

    sys.exit(app.exec_()) 