# 5. Status Bar
'''
메인 창의 레이아웃 - 메뉴바, 툴바, 상태바, 그리고 Dock Widget이 있음
Dock Widget 내 Central Widget에는 어떠한 위젯도 들어올 수 있음.
QStatusBar - 어플리케이션 상태를 알려주기 위해 하단에 위치
    - showMessage() : 상태바에 텍스트를 표시
    - clearMessage() : 텍스트를 사라지게
    - currentMessage() : 현재 상태바에 표시되는 텍스트를 갖고오고 싶을 때
    - 상태바 표시 메시지 바뀔 때 마다, 'messageChanged()' 시그널 발생
'''

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow

class MyApp(QMainWindow):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.statusBar().showMessage('Ready')

        self.setWindowTitle('StatusBar')
        self.setGeometry(300, 300, 300, 200)
        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())