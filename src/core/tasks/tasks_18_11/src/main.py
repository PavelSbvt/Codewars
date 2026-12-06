import sys

from PyQt6.QtWidgets import QApplication

from core.tasks.tasks_18_11.src.gui.task_7 import Window


if __name__ == "__main__":
    App = QApplication(sys.argv)

    Win = Window()
    Win.show()

    sys.exit(App.exec())