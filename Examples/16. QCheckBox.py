# 16. QCheckBox
'''
체크됨/체크안됨의 두 상태를 갖는 체크박스
stateChanged() 선택/해제 시 시그널을 발생시킴.
isChecked() 선택 여부를 Boolean으로 반환
setTristate() 변경없음(-) 상태 또한 가질 수 있음
- checkState()를 사용해서 반환 : 2/1/0

QButtonGroup 을 통해, 여러 개의 버튼을 묶어서 exclusive/non-exclusive 그룹 만들 수 있음.
- exclusive : 여러개 중 하나만 선택

'''
## Ex 5-3. QCheckBox.

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QCheckBox
from PyQt5.QtCore import Qt


class MyApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        cb = QCheckBox('Show title', self)
        cb.move(20, 20)
        cb.toggle() # 선택 되어진 채로
        cb.stateChanged.connect(self.changeTitle) # 버튼의 이벤트가 changeTitle과 연결

        self.setWindowTitle('QCheckBox')
        self.setGeometry(300, 300, 300, 200)
        self.show()

    def changeTitle(self, state):
        if state == Qt.Checked:
            self.setWindowTitle('QCheckBox')
        else:
            self.setWindowTitle(' ')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())
