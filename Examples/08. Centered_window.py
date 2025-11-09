import sys

from PyQt5.QtWidgets import QApplication, QWidget, QDesktopWidget

class MyApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Centering')
        self.resize(500, 350)
        self.center()
        self.show()

    def center(self):
        qr = self.frameGeometry() # 창의 위치, 크기 정보 가져옴 : PyQt5.QtCore.QRect(0, 0, 500, 350)
        cp = QDesktopWidget().availableGeometry().center() # 사용하려는 모니터 화면의 가운데 위치 파악 : PyQt5.QtCore.QPoint(839, 519)
        qr.moveCenter(cp) # 창의 직사각형 위치를 이동
        self.move(qr.topLeft()) # 현재 창을, 화면의 중심으로 이동했던 직사각형(qr)로 이동




if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())