# 창 띄우기
import sys
from PyQt5.QtWidgets import QApplication, QWidget


class MyApp(QWidget): # QWidget 상속(UI)

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('My First Application') # 타이틀바
        self.move(300, 300) # 시작 위치 이동
        self.resize(400, 200) # 위젯의 크기
        self.show() # 위젯 보여주기

if __name__ == '__main__': # 모듈 별 테스트를 위함
    app = QApplication(sys.argv) # App객체 생성
    ex = MyApp() # WIdget
    sys.exit(app.exec_())