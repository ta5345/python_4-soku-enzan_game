""" 四則演算トレーニング V1 """
import sys
from PySide6.QtWidgets import QApplication
#
from view_main import ViewMain
from game_control import ControlGame


if __name__ == '__main__':
    print("Start Main")
    # App Start
    app = QApplication(sys.argv)  # PySide6の実行
    v_main = ViewMain()           # ユーザがコーディングしたクラス
    v_main.show()                 # PySide6のウィンドウを表示
    #
    ControlGame(v_main)
    sys.exit(app.exec())           # PySide6の終了
