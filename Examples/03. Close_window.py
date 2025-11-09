# 창 닫기
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton
from PyQt5.QtCore import QCoreApplication


class MyApp(QWidget): # QWidget 상속(UI)

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        btn = QPushButton('Quit 닫기', self) # (Text, 버튼이 위치할 부모 위젯)
        btn.move(50, 50) # 위치 조절
        btn.resize(btn.sizeHint()) # 적절한 크기로 설정
        btn.clicked.connect(QCoreApplication.instance().quit)
        '''이벤트 처리 : 시그널과 슬롯 메커니즘
        btn 클릭 시 : clicked '시그널'이 만들어짐
        instance() - 현재 인스턴스를 반환
        'clicked' 시그널은 어플리케이션 종료하는 quit()에 연결
        - 발신자(Sender), 수신자(Receiver) 두 객체 간 커뮤니케이션
        - 발신자 : 푸시(btn), 수신자 : 어플리케이션 객체(app)
        '''

        self.setWindowTitle('Quit Button Example') # 타이틀바
        self.setGeometry(300, 300, 300, 200) # move + resize
        self.show() # 위젯 보여주기

if __name__ == '__main__': # 모듈 별 테스트를 위함
    app = QApplication(sys.argv) # App객체 생성
    ex = MyApp() # WIdget
    sys.exit(app.exec_())