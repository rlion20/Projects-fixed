
##from PythonProject1GUI import *
from PythonProject1GUI2 import *
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
import sys
import docstrings

"""Main file"""
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(dialog)
    dialog.show()
    sys.exit(app.exec())
            

    
        
        
        
        
        
        
        
        
    
