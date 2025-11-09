# 창 띄우기
import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QIcon


class MyApp(QWidget): # QWidget 상속(UI)

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Icon') # 타이틀바
        self.setWindowIcon(QIcon('res/web.png'))
        self.setGeometry(300, 300, 300, 200) # move + resize
        self.show() # 위젯 보여주기

if __name__ == '__main__': # 모듈 별 테스트를 위함
    app = QApplication(sys.argv) # App객체 생성
    ex = MyApp() # WIdget
    sys.exit(app.exec_())