""" ユーザ切替・登録画面 """
from PySide6.QtWidgets import (QDialog,
                               QFormLayout,
                               QVBoxLayout,
                               QGridLayout,
                               )
from PySide6.QtCore import Signal

from create_widgets import (sub_create_window, sub_create_layout,
                            create_label_1,
                            create_line_edit_1, create_line_edit_2,
                            create_push_button_1,
                            msg_box_error,
                            )


class ViewUser(QDialog):
    # Signals
    signal_change_user = Signal(dict)
    signal_create_user = Signal(dict)
    #

    def __init__(self):
        super().__init__()
        self.l_edit_width = 150
        #
        self.cur_name = None
        self.change_user = None
        self.change_passwd = None
        self.create_user = None
        self.create_passwd1 = None
        self.create_passwd2 = None

    def create_view(self, control, game_title):
        """ ビュー表示 メイン

        Args:
            control (class): 制御クラス
            game_title (str): ゲームタイトル
        """
        # print(f"ViewUser create_view in")
        # Signal
        self.signal_change_user.connect(control.change_user)
        self.signal_create_user.connect(control.create_user)
        #
        self.create_window(game_title)
        # 構成レイアウト群定義
        layout_arr = self.create_layout()
        # 「現在のユーザ」表示部
        self.create_cur_user_widgets(layout_arr["CurUser"])
        #
        self.create_change_user_widgets(layout_arr["Change"])
        #
        self.create_register_user_widgets(layout_arr["Register"])
        #
        self.create_button_cancel_widgets(layout_arr["Button_Cancel"])

    def create_window(self, game_title):
        """  ゲーム ウインド 作成
        """
        # ウィンドウサイズを指定（px単位）
        window_width = 350  # ウィンドウの横幅
        window_height = 400  # ウィンドウの高さ
        b_color = 'lime'
        # ウィンドウ表示
        sub_create_window(self, game_title,
                          window_width, window_height, b_color)

    def create_layout(self):
        """ 構成レイアウト群定義

        Returns:
            (dict[Layout]): 構成レイアウト群
         """
        layout_arr = {'CurUser': QFormLayout(),
                      'Change': QGridLayout(),
                      'Register': QGridLayout(),
                      'Button_Cancel': QVBoxLayout(),
                      }
        # left, top, right, bottom
        l_margin = {'CurUser': [10, 0, 10, 10],
                    'Change': [10, 0, 10, 10],
                    'Register': [20, 0, 20, 0],
                    'Button_Cancel': [50, 10, 50, 0],
                    }
        #
        layout_all = QVBoxLayout()
        sub_create_layout(layout_all, layout_arr, l_margin)
        self.setLayout(layout_all)
        return layout_arr

    def create_cur_user_widgets(self, layout):
        """ 「現在のユーザ」表示部

        Args:
            layout (QFormLayout): 表示レイアウト
        """
        # print(f"create_cur_user_widgets in")
        lbl_user_name = create_label_1(self, "現在のユーザ：")
        # LineEdit
        self.cur_name = create_line_edit_2(self, self.l_edit_width, "", "left")
        layout.addRow(lbl_user_name, self.cur_name)

    def create_change_user_widgets(self, layout):
        """ 「ユーザの切替」表示部

                Args:
                    layout (QFormLayout): 表示レイアウト
                """
        lbl_block_title = create_label_1(self, "ユーザ切替")
        layout.addWidget(lbl_block_title, 0, 0, 1, 2)
        #
        self.change_user = self.create_lbl_edit(layout, "ユーザ名", False, 1)
        #
        self.change_passwd = self.create_lbl_edit(layout, "パスワード", True, 2)
        #
        change_button = create_push_button_1(self, '切替', self.callback_button_change_user)
        layout.addWidget(change_button, 3, 1)

    def create_register_user_widgets(self, layout):
        lbl_block_title = create_label_1(self, "ユーザ名登録")
        layout.addWidget(lbl_block_title, 0, 0, 1, 2)
        #
        self.create_user = self.create_lbl_edit(layout, "ユーザ名", False, 1)
        #
        self.create_passwd1 = self.create_lbl_edit(layout, "パスワード", True,2)
        #
        self.create_passwd2 = self.create_lbl_edit(layout, "同じ指定をもう一度", True, 3)
        #
        reg_button = create_push_button_1(self, '登録', self.callback_button_reg_user)
        layout.addWidget(reg_button, 4, 1)

    def create_button_cancel_widgets(self, layout):
        """ 「戻る」ボタン表示

        Args:
            layout (layout): 配置元レイアウト
        """
        c_btn = create_push_button_1(self, '戻る', self.callback_button_cancel)
        layout.addWidget(c_btn)

    def disp_cur_user(self, cur_user):
        """ 現在のゲームユーザ名表示

        Args:
            cur_user (str):  現在のゲームユーザ名
        """
        self.cur_name.setText(cur_user)

    # ===========[[ Call Backs ]]==============================================
    def callback_button_change_user(self):
        """　ボタン「ユーザ切替」押下時の処理 : 現在のゲームユーザを切り替える
        """
        # print(f"ViewUser callback_button_change_user in")
        text_user = self.change_user.text()
        text_passwd = self.change_passwd.text()
        # Check
        if not self.check_un_set(text_user, "ユーザ名が未指定です。"):
            return
        if not self.check_un_set(text_passwd, "パスワードが未指定です。"):
            return
        # 切替処理 依頼
        dict_check_user = {"name": text_user, "passwd": text_passwd}
        self.signal_change_user.emit(dict_check_user)

    def callback_button_reg_user(self):
        """ ボタン「登録」押下時の処理 :  新規にゲームユーザを登録する
        """
        # print(f"ViewUser callback_button_reg_user in")
        text_user = self.create_user.text()
        text_passwd1 = self.create_passwd1.text()
        text_passwd2 = self.create_passwd2.text()
        # Check
        if not self.check_un_set(text_user, "ユーザ名が未指定です。"):
            return
        if not self.check_un_set(text_passwd1, "上のパスワードが未指定です。"):
            return
        if not self.check_un_set(text_passwd2, "下のパスワードが未指定です。"):
            return
        if text_passwd1 != text_passwd2:
            msg_box_error("パスワードが一致しません。")
            return
        # 登録処理 依頼
        dict_create_user = {"name": text_user, "passwd": text_passwd1}
        self.signal_create_user.emit(dict_create_user)

    def callback_button_cancel(self):
        """ ボタン「戻る」押下時の処理 : 画面を閉じる
        """
        self.close()

    # ===========[[ Functions ]]===============================================
    def create_lbl_edit(self, layout, l_title, is_pw, r_no):
        lbl = create_label_1(self, l_title)
        layout.addWidget(lbl, r_no, 0)
        l_edit = create_line_edit_1(self, self.l_edit_width, "", is_pw, "left")
        layout.addWidget(l_edit, r_no, 1)
        return l_edit

    @staticmethod
    def check_un_set(val, err_msg):
        if val == "":
            msg_box_error(err_msg)
            return False
        return True
