# 6. Menu bar
# @ Mac : menubar.setNativeMenuBar(False) 추가 필요

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction, qApp
from PyQt5.QtGui import QIcon


class MyApp(QMainWindow):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        exitAction = QAction(QIcon('res/exit.png'), 'Exit', self)
        exitAction.setShortcut('Ctrl+Q') # 단축키 정의
        exitAction.setStatusTip('Exit application') # 상태바 표시
        exitAction.triggered.connect(qApp.quit) # 생성된 trigger 시그널이 QApplication위젯의 quit()에 연결

        self.statusBar()

        menubar = self.menuBar()
        menubar.setNativeMenuBar(False)
        filemenu = menubar.addMenu('&File') # 엠퍼센드 - 간편하게 단축키 설정
        filemenu.addAction(exitAction)

        self.setWindowTitle('Menubar')
        self.setGeometry(300, 300, 300, 200)
        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())