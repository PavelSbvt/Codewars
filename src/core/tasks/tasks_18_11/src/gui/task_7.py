from PyQt6.QtWidgets import QWidget

from core.tasks.tasks_18_11.src.gui.ui.ui_window import Ui_Form
from utils.output_rich import Rich


class Window(QWidget):
    """Класс окна"""

    def __init__(self):
        super().__init__()

        self.counter: int = 0

        self.setObjectName("client_window")

        self.close_window_animation = None

        Rich.enter_log("Показ окна клиента.")

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Перенос всех атрибутов из self.ui в self
        self.__dict__.update(self.ui.__dict__)

        self.button.clicked.connect(self.button_clicked)
        self.label_click_count.setText(str(self.counter))
        self.reset.clicked.connect(self.reset_f)

    def button_clicked(self):
        self.counter += 1
        self.label_click_count.setText(str(self.counter))

    def reset_f(self):
        self.counter = 0
        self.label_click_count.setText(str(self.counter))
