
"""
Facebook Auto Scroller - Main Application
"""
import sys
import os
from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow

def main():
    
    os.makedirs("src", exist_ok=True)
    os.makedirs("ui", exist_ok=True)
    os.makedirs("assets", exist_ok=True)
    
    app = QApplication(sys.argv)
    
    
    stylesheet_path = os.path.join("assets", "styles.css")
    if os.path.exists(stylesheet_path):
        with open(stylesheet_path, "r") as f:
            app.setStyleSheet(f.read())
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()