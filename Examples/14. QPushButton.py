# 12. PushButton
'''
QPushButton
setCheckable() : 누른 상태와 그렇지 않은 상태를 구분
toggle() : 상태를 바꿉니다.
setIcon() : 버튼의 아이콘을 설정합니다.
setEnabled() : False 시 버튼 사용 불가
isChecked() : 버튼의 선택여부를 반환
setText() : 버튼에 표시되는 텍스트를 설정
text() : 버튼에 표시된 텍스트를 반환

clicked() : 버튼 클릭할 때 발생
pressed() : 버튼이 눌렸을 때
released() : 버튼을 눌렀다 뗄 때
toggled() : 버튼의 상태가 바뀔 때
'''

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout

class MyApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # &의 경우 단축키를 지정 가능하게 함.
        btn1 = QPushButton('&Button1', self)
        btn1.setCheckable(True) # 선택/선택해제 상태를 유지
        btn1.toggle() # 선택되어있게.. 초기에 ? (안됨)

        btn2 = QPushButton(self)
        btn2.setText('Button&2')

        btn3 = QPushButton('Button3', self)
        btn3.setEnabled(False)

        vbox = QVBoxLayout()
        vbox.addWidget(btn1)
        vbox.addWidget(btn2)
        vbox.addWidget(btn3)

        self.setLayout(vbox)
        self.setWindowTitle('QPushButton')
        self.setGeometry(300, 300, 300, 200)
        self.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())