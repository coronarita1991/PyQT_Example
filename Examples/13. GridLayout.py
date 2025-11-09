# 13. Grid Layout

import sys
from PyQt5.QtWidgets import (QApplication,
                             QWidget,
                            QGridLayout,
                             QLabel,
                             QLineEdit,
                             QTextEdit
                             )

class MyApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # QGridLayout만들고, 앱 창의 레이아웃으로 설정
        grid = QGridLayout()
        self.setLayout(grid)
        # 첫 열은 정보
        grid.addWidget(QLabel('Title:'), 0, 0)
        grid.addWidget(QLabel('Author:'), 1, 0)
        grid.addWidget(QLabel('Review:'), 2, 0)
        # 두번째 열은 입력 칸
        grid.addWidget(QLineEdit(), 0, 1)
        grid.addWidget(QLineEdit(), 1, 1)
        grid.addWidget(QTextEdit(), 2, 1)

        self.setWindowTitle('QGridLayout')
        self.setGeometry(300, 300, 300, 200)
        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())