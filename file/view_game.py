""" ゲーム実施画面 """
import time
from PySide6.QtWidgets import (QDialog,
                               QVBoxLayout,
                               QHBoxLayout,
                               QGridLayout,
                               QWidget,
                               )
from PySide6.QtCore import Signal

from create_widgets import (sub_create_window, sub_create_layout,
                            create_label_1, create_label_2,
                            create_line_edit_1, create_line_edit_2,
                            create_push_button_1,
                            )

from make_questions import make_game_questions
from game_model import EnumCalc


class ViewGame(QDialog):
    # Signals
    signal_store_grades = Signal(tuple)

    def __init__(self):
        super().__init__()
        #
        self.con_num_q = 0
        self.con_c_type = 0
        self.con_dig_1 = 0
        self.con_dig_2 = 0
        # 問題と答え
        self.arr_question_1 = list()
        self.arr_question_2 = list()
        self.arr_ans_val = list()
        self.stop_btn = None
        # 解答と判定表示欄
        self.arr_answer = list()
        self.arr_judge = list()
        # Scoreと使用時間表示欄
        self.dsp_score = None
        self.dsp_time = None
        # 解答開始タイム
        self.start_time = 0

    def create_view(self, control, game_title, current_conditions):
        # Signal
        self.signal_store_grades.connect(control.store_game_grades)
        # print(f"ViewGame create_view in")
        (self.con_num_q, self.con_c_type, self.con_dig_1, self.con_dig_2) = current_conditions
        # print(f"ViewGame create_view {self.con_num_q=} {self.con_c_type=} {self.con_dig_1=} {self.con_dig_2=}")
        #
        self.create_window(game_title)
        # 構成レイアウト群定義
        layout_arr = self.create_layout()
        #
        self.create_game_widgets(layout_arr["Game"])
        #
        self.create_button_game_widgets(layout_arr["Button_game"])
        #
        self.create_display_score_widgets(layout_arr["disp_score"])
        #
        self.create_button_cancel_widgets(layout_arr["Button_Cancel"])

    def create_window(self, game_title):
        """  ゲーム ウインド 作成
        """
        # ウィンドウサイズを指定（px単位）
        window_width = 320  # ウィンドウの横幅
        window_height = self.con_num_q * 30 + 200  # ウィンドウの高さ
        b_color = 'lime'
        # ウィンドウ表示
        sub_create_window(self, game_title,
                          window_width, window_height, b_color)

    def create_layout(self):
        """ 構成レイアウト群定義

        Returns:
            (dict[Layout]): 構成レイアウト群
         """
        layout_arr = {'Game': QGridLayout(),
                      'Button_game': QHBoxLayout(),
                      'disp_score': QGridLayout(),
                      'Button_Cancel': QVBoxLayout(),
                      }
        # left, top, right, bottom
        l_margin = {'Game': [10, 0, 10, 10],
                    'Button_game': [20, 0, 20, 0],
                    'disp_score': [20, 0, 20, 0],
                    'Button_Cancel': [50, 10, 50, 0],
                    }
        #
        layout_all = QVBoxLayout()
        sub_create_layout(layout_all, layout_arr, l_margin)
        self.setLayout(layout_all)
        return layout_arr

    def create_game_widgets(self, layout):
        """ 問題欄、解答欄、評価欄 表示用ウイジェット作成

        Args:
            layout (QGridLayout): 作成元レイアウト
        """
        #
        # print(f"ViewGame create_game_widgets {self.con_num_q=}")
        self.arr_question_1 = [""] * self.con_num_q
        self.arr_question_2 = [""] * self.con_num_q
        self.arr_answer = [""] * self.con_num_q
        self.arr_judge = [""] * self.con_num_q
        c_mark = [elm.value['mark'] for elm in EnumCalc if elm.value['index'] == self.con_c_type][0]
        # print(f"ViewGame create_game_widgets {c_mark=}")
        #
        for i in range(self.con_num_q):
            # print(f"ViewGame create_game_widgets {i=}")
            lbl_q1 = create_label_1(self, "")
            layout.addWidget(lbl_q1, i, 0)
            lbl_mark = create_label_2(self, c_mark)
            layout.addWidget(lbl_mark, i, 1)
            lbl_q2 = create_label_1(self, "")
            layout.addWidget(lbl_q2, i, 2)
            lbl_equ = create_label_2(self, "=")
            layout.addWidget(lbl_equ, i, 3)
            g_ans = create_line_edit_1(self, 40, "", False, "right")
            layout.addWidget(g_ans, i, 4)
            g_judge = create_line_edit_2(self, 60, "", "left")
            layout.addWidget(g_judge, i, 5)
            self.arr_question_1[i] = lbl_q1
            self.arr_question_2[i] = lbl_q2
            self.arr_answer[i] = g_ans
            self.arr_judge[i] = g_judge

    def create_button_game_widgets(self, layout):
        """ '解答開始'、'解答終了'ボタンウイジェット作成

        Args:
            layout (QHBoxLayout): 作成元レイアウト
        """
        start_btn = create_push_button_1(self, '解答開始', self.callback_button_start_game)
        layout.addWidget(start_btn)
        start_btn.setFocus()
        stop_btn = create_push_button_1(self, '解答終了', self.callback_button_stop_game)
        for i in range(self.con_num_q - 1):
            QWidget.setTabOrder(self.arr_answer[i], self.arr_answer[i + 1])
        QWidget.setTabOrder(start_btn, self.arr_answer[0])
        QWidget.setTabOrder(self.arr_answer[self.con_num_q-1], stop_btn)
        stop_btn.setEnabled(False)
        self.stop_btn = stop_btn

        layout.addWidget(stop_btn)

    def create_display_score_widgets(self, layout):
        """ 採点結果表示ウイジェット作成

        Args:
            layout (QGridLayout): 作成元レイアウト
        """
        lbl_score = create_label_1(self, "採点")
        layout.addWidget(lbl_score, 0, 0)
        self.dsp_score = create_line_edit_2(self, 50, "", "right")
        layout.addWidget(self.dsp_score, 0, 1)
        lbl_time = create_label_1(self, "使用時間(m:s)")
        layout.addWidget(lbl_time, 1, 0)
        self.dsp_time = create_line_edit_2(self, 50, "", "right")
        layout.addWidget(self.dsp_time, 1, 1)

    def create_button_cancel_widgets(self, layout):
        """ '戻る'ボタンウイジェット作成

        Args:
            layout (QHBoxLayout): 作成元レイアウト
        """
        c_btn = create_push_button_1(self, '戻る', self.callback_button_cancel)
        layout.addWidget(c_btn)

    # ===========[[ Call Backs ]]==============================================
    def callback_button_start_game(self):
        """ ボタン「解答開始」押下時の処理 :　問題表示
        """
        # print(f"ViewGame callback_button_start_game")
        # 問題作成
        (arr_q1, arr_q2, self.arr_ans_val) = make_game_questions(self.con_num_q, self.con_c_type, self.con_dig_1, self.con_dig_2)
        # 問題表示＆解答欄、評価欄クリア
        for i in range(self.con_num_q):
            self.arr_question_1[i].setText(str(arr_q1[i]))
            self.arr_question_2[i].setText(str(arr_q2[i]))
            self.arr_answer[i].setText("")
            self.arr_judge[i].setText("")
        #
        self.stop_btn.setEnabled(True)      # 「解答終了」ボタン押下許可
        self.arr_answer[0].setFocus()

        self.start_time = time.perf_counter()  # 計測開始

    def callback_button_stop_game(self):
        """ ボタン「解答終了」押下時の処理 : 解答の評価＆DB結果登録
        """
        # print(f"ViewGame callback_button_stop_game")
        end_time = time.perf_counter()  # 計測終了
        c_count = 0     # 正解数カウンタ
        # 正解判定
        for i in range(self.con_num_q):
            answer = self.arr_answer[i].text()
            # print(f"ViewGame callback_button_stop_game {answer=}  {self.arr_ans_val[i]=}")
            if answer == str(self.arr_ans_val[i]):
                self.arr_judge[i].setText("OK")
                c_count += 1
            else:
                self.arr_judge[i].setText(f"X({self.arr_ans_val[i]})")
        # 点数(小数点以下1桁表示)
        g_sore = "{:.1f}".format((c_count / self.con_num_q) * 100)
        self.dsp_score.setText(g_sore)
        # 使用時間（分:秒）
        use_time_b = int(end_time - self.start_time)
        use_time_m = int(use_time_b / 60)
        use_time_s = use_time_b % 60
        # print(f"ViewGame callback_button_stop_game {use_time_b=}")
        self.dsp_time.setText(f"{use_time_m}:{use_time_s:02d}")
        # ゲーム結果DB登録
        self.store_game_grades(c_count, use_time_b)
        self.stop_btn.setEnabled(False)  # 「解答終了」ボタン押下不可

    def callback_button_cancel(self):
        """ ボタン「戻る」押下時の処理 : 画面を閉じる
        """
        self.close()

    # ===========[[ Functions ]]===============================================
    def store_game_grades(self, c_count, use_time):
        """ ゲーム結果のDB登録

        Args:
            c_count (int): 正解数
            use_time (int): 使用時間
        """
        self.signal_store_grades.emit((c_count, use_time))
