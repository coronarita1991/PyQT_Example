# 12. Box Layout

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout


class MyApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # 버튼 만들기
        okButton = QPushButton('OK')
        cancelButton = QPushButton('Cancel')

        hbox = QHBoxLayout() # 수평 박스를 하나 만들기
        hbox.addStretch(2) # 신축성 있는 빈 공간
        hbox.addWidget(okButton)
        hbox.addStretch(1)  # 신축성 있는 빈 공간
        hbox.addWidget(cancelButton)
        hbox.addStretch(2) # 신축성 있는 빈 공간

        vbox = QVBoxLayout()
        vbox.addStretch(3)
        vbox.addLayout(hbox)
        vbox.addStretch(1)

        self.setLayout(vbox)

        self.setWindowTitle('Box Layout')
        self.setGeometry(300, 300, 300, 200)
        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())