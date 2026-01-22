from PySide6.QtWidgets import (QWidget,
                               QVBoxLayout,
                               QHBoxLayout,
                               QFormLayout,
                               )
from PySide6.QtCore import Signal

from game_model import EnumCalc
from create_widgets import (sub_create_window, sub_create_layout,
                            create_label_1,
                            create_line_edit_2,
                            create_spin_box,
                            create_combo_box,
                            create_push_button, create_push_button_1,
                            set_style_sheet, set_style_base, set_style_border,
                            )


class ViewMain(QWidget):
    """ メイン画面表示 ＆ 制御 """
    # Signals
    signal_disp_user_view = Signal()
    signal_disp_game_view = Signal()
    signal_disp_grades_view = Signal()
    signal_button_finish = Signal(int)

    def __init__(self):
        super().__init__()

        self.g_model = None
        self.control = None
        #
        self.game_title = None
        # QSpinBox [min, max]
        self.QUEST_NUM = None  # ゲーム問題数
        self.DIGITS_1 = None  # 問題の桁数 最初
        self.DIGITS_2 = None  # 問題の桁数 次
        # ユーザ名
        self.u_name = None
        # ゲーム条件
        self.cur_conditions = None
        #
        self.spin_quest_num = None      # ゲーム問題数
        self.combo_calc_type = None     # 演算種類
        self.spin_digits_1 = None       # 問題の桁数 最初
        self.spin_digits_2 = None       # 問題の桁数 次

    def connect_model(self, control):
        self.control = control
        self.g_model = self.control.g_model
        self.game_title = self.g_model.game_title
        self.QUEST_NUM = self.g_model.min_max_q_num  # ゲーム問題数
        self.DIGITS_1 = self.g_model.min_max_digit  # 問題の桁数 最初
        self.DIGITS_2 = self.g_model.min_max_digit  # 問題の桁数 次
        self.cur_conditions = self.g_model.current_conditions

    def create_view(self):
        """ メイン画面作成
        """
        # Define Signals
        self.signal_disp_user_view.connect(self.control.disp_user_view)
        self.signal_disp_game_view.connect(self.control.disp_game_view)
        self.signal_disp_grades_view.connect(self.control.disp_grades_view)
        self.signal_button_finish.connect(self.control.push_finish_button)

        self.create_window(self.game_title)
        # 構成レイアウト群定義
        layout_arr = self.create_layout()
        # 「ユーザ名称」表示部
        self.create_user_name_widgets(layout_arr["User"])
        # 「ユーザ名称」変更ボタン
        self.create_change_user_buttons_widgets(layout_arr["UserChange"])
        #
        self.create_game_conditions_widgets(layout_arr["Conditions"])
        #
        self.create_game_buttons_widgets(layout_arr['Button_Game'])
        #
        self.create_button_finish(layout_arr['Button_Finish'])

    def create_window(self, game_title):
        """ ゲーム ウインド 作成 """
        # ウィンドウサイズを指定（px単位）
        window_width = 320  # ウィンドウの横幅
        window_height = 400  # ウィンドウの高さ
        b_color = 'lime'
        sub_create_window(self, game_title, window_width, window_height, b_color)

    def create_layout(self):
        """ 構成レイアウト群定義

        Returns:
            (dict[Layout]): 構成レイアウト群
         """
        layout_arr = {'User': QFormLayout(),
                      'UserChange': QHBoxLayout(),
                      'Conditions': QFormLayout(),
                      'Button_Game': QVBoxLayout(),
                      'Button_Finish': QVBoxLayout(),
                      }
        # left, top, right, bottom
        l_margin = {'User': [60, 10, 20, 0],
                    'UserChange': [160, 0, 10, 20],
                    'Conditions': [20, 0, 20, 20],
                    'Button_Game': [50, 10, 50, 0],
                    'Button_Finish': [50, 10, 50, 0]
                    }
        #
        layout_all = QVBoxLayout()
        sub_create_layout(layout_all, layout_arr, l_margin)
        self.setLayout(layout_all)
        return layout_arr

    def create_user_name_widgets(self, layout):
        """ 「ユーザ名称」作成

        Args:
            layout (Layout): 配置元レイアウト
        """
        # print(f"ViewMain create_user_name_widgets in")
        # Label
        lbl_user_name = create_label_1(self, "ゲームユーザ：")
        # LineEdit (表示用)
        self.u_name = create_line_edit_2(self, 100, "", "left")
        layout.addRow(lbl_user_name, self.u_name)

    def create_change_user_buttons_widgets(self, layout):
        """ 「ユーザ名変更」ボタン作成

        Args:
            layout (Layout): 配置元レイアウト
        """
        btn_change_user = create_push_button_1(self, 'ユーザ名変更', self.callback_button_change_user)
        layout.addWidget(btn_change_user)

    def create_game_conditions_widgets(self, layout):
        """ 「ゲーム条件」指定部内作成

        Args:
            layout (Layout): 配置元レイアウト
        """
        spin_style_bs = set_style_base(20, 90, 'white', 'black', 16)
        spin_style_br = set_style_border(s='solid', w=2, bc='orange')
        spin_style = set_style_sheet('QSpinBox', spin_style_bs + spin_style_br)
        combo_style_bs = set_style_base(20, 90, 'white', 'black', 16)
        combo_style_br = set_style_border(s='solid', w=2, bc='orange')
        combo_style = set_style_sheet('QComboBox', combo_style_bs + combo_style_br)
        #
        (q_num, c_type, dig_1, dig_2) = self.cur_conditions
        # ゲーム問題数
        lbl_quest_num = create_label_1(self, "　　　ゲーム問題数：")
        self.spin_quest_num = create_spin_box(self, 30, self.QUEST_NUM, q_num)
        self.spin_quest_num.setStyleSheet(spin_style)
        layout.addRow(lbl_quest_num, self.spin_quest_num)
        # 演算種類
        lbl_calc_type = create_label_1(self, "　　　　演算種類：")
        add_items = [elm.value['calc'] for elm in EnumCalc]
        self.combo_calc_type = create_combo_box(self, 160, add_items, c_type)
        self.combo_calc_type.setStyleSheet(combo_style)
        layout.addRow(lbl_calc_type, self.combo_calc_type)
        # 問題の桁数 最初
        lbl_q_digits_1 = create_label_1(self, "問題の桁数　最初：")
        self.spin_digits_1 = create_spin_box(self, 30, self.DIGITS_1, dig_1)
        self.spin_digits_1.setStyleSheet(spin_style)
        layout.addRow(lbl_q_digits_1, self.spin_digits_1)
        # 問題の桁数 次
        lbl_q_digits_2 = create_label_1(self, "　問題の桁数　次：")
        self.spin_digits_2 = create_spin_box(self, 30, self.DIGITS_2, dig_2)
        self.spin_digits_2.setStyleSheet(spin_style)
        layout.addRow(lbl_q_digits_2, self.spin_digits_2)

    def create_game_buttons_widgets(self, layout):
        """ 「ゲーム画面表示」、「成績画面表示」ボタン表示部内作成

        Args:
            layout (Layout): 配置元レイアウト
        """
        # set style sheet
        style_b = set_style_base(20, 300, '#4169e1', 'yellow', 16)
        style_h = set_style_border('solid', 3, 6, bc='orange')
        s_sheet_b = set_style_sheet('QPushButton', style_b)
        s_sheet_h = set_style_sheet('QPushButton:hover', style_h)
        btn_s_sheet = s_sheet_b + s_sheet_h
        #
        btn_start_game = create_push_button(self, 'ゲーム画面表示', self.callback_button_start_game)
        btn_start_game.setStyleSheet(btn_s_sheet)
        layout.addWidget(btn_start_game)
        #
        btn_disp_grades = create_push_button(self, '成績画面表示', self.callback_button_disp_grades)
        btn_disp_grades.setStyleSheet(btn_s_sheet)
        layout.addWidget(btn_disp_grades)

    def create_button_finish(self, layout):
        """ 「終了」ボタン表示部内作成

        Args:
            layout (Layout): 配置元レイアウト
        """
        btn_finish = create_push_button(self, '終了', self.callback_button_finish)
        # set style sheet
        style_b = set_style_base(15, 300, '#4169ef', 'yellow', 12)
        style_h = set_style_border('solid', 3, 6, bc='black')
        s_sheet_b = set_style_sheet('QPushButton', style_b)
        s_sheet_h = set_style_sheet('QPushButton:hover', style_h)
        btn_s_sheet = s_sheet_b + s_sheet_h
        btn_finish.setStyleSheet(btn_s_sheet)
        layout.addWidget(btn_finish)

    # ===========[[ Call Backs ]]==============================================

    def callback_button_change_user(self):
        """ ボタン「ユーザ名変更」押下時の処理
        """
        self.signal_disp_user_view.emit()

    def callback_button_start_game(self):
        """ ボタン「ゲーム画面表示」押下時の処理
        """
        self.g_model.current_conditions = self.get_current_game_conditions()
        self.signal_disp_game_view.emit()

    def callback_button_disp_grades(self):
        """ ボタン「成績画面表示」押下時の処理
        """
        self.g_model.current_conditions = self.get_current_game_conditions()
        self.signal_disp_grades_view.emit()

    def callback_button_finish(self):
        """ ボタン「終了」押下時の処理
        """
        # Model 内、ユーザ名称変更
        self.signal_button_finish.emit(0)

    # ===========[[ 内部 処理 ]]===================================================
    def set_cur_user(self, u_name):
        """ ゲームユーザ名表示

        Args:
            u_name (str): 現在のゲームユーザ名
        """
        self.u_name.setText(u_name)

    def get_current_game_conditions(self):
        """ 現在の画面上のゲーム条件取得
        """
        num_q = int(self.spin_quest_num.value())
        c_type = int(self.combo_calc_type.currentIndex())
        dig_1 = int(self.spin_digits_1.value())
        dig_2 = int(self.spin_digits_2.value())
        # print(f"ViewMain get_current_game_conditions {num_q=}, {c_type=}, {dig_1=} , {dig_2=}")
        return num_q, c_type, dig_1, dig_2
