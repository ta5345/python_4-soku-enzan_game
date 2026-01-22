""" 成績表示画面
"""
import os
import datetime
from PySide6.QtWidgets import (QDialog,
                               QVBoxLayout,
                               QHBoxLayout,
                               QTableWidget, QTableWidgetItem,
                               QFileDialog,
                               )
from PySide6.QtCore import Qt

from create_widgets import (sub_create_window, sub_create_layout,
                            create_push_button,
                            set_style_base, set_style_border, set_style_sheet,
                            msg_box_error
                            )
import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl import load_workbook
from openpyxl.styles.borders import Border, Side
from openpyxl.styles import Alignment, PatternFill, Font
from openpyxl.chart import LineChart, Reference

from game_model import EnumCalc


class ViewGrades(QDialog):
    def __init__(self):
        super().__init__()
        self.control = None             # ゲーム処理クラス
        self.game_title = ""            # ゲームタイトル
        self.game_user = ""             # ユーザ名
        self.quest_num = 0              # ゲーム問題数
        self.digits_1 = 0               # 問題の桁数 1
        self.digits_2 = 0               # 問題の桁数 2
        self.calc_name = ''             # 演算種類の日本語
        # self.calc_index = 0             # 演算種類のindex
        self.game_grades_rec = None     # ゲーム成績

    def create_view(self, control, game_title, game_user, game_conditions, game_grades_rec):
        """ ゲーム結果表示画面作成

        Args:
            control (ControlGame): ゲーム制御クラス
            game_title (str): ゲームタイトル
            game_user (str): ユーザ名
            game_conditions(dict): ゲーム条件
            game_grades_rec(list[tuple[any]]): ゲーム成績のDB検索結果
        """
        self.control = control
        self.game_title = game_title
        self.game_user = game_user
        (self.quest_num, c_type, self.digits_1, self.digits_2) = game_conditions
        self.game_grades_rec = game_grades_rec
        # 演算種類より対象の名称取り出し
        self.calc_name = [elm.value['calc'] for elm in EnumCalc if elm.value['index'] == c_type][0]
        print(f"ViewGrades create_view in")
        print(f"   {self.game_title=} {self.game_user=}")
        print(f"   {self.quest_num=} {self.calc_name=} {self.digits_1=} {self.digits_2=} ")
        print(f"   {game_grades_rec=}")
        #
        self.create_window()
        # 構成レイアウト群定義
        layout_arr = self.create_layout()
        # 「ゲーム結果」表示部内作成
        self.create_list_widgets(layout_arr["List"])
        # 「ファイル出力」ボタンの処理
        self.create_button_export(layout_arr['Button_Export'])
        # 「戻る」ボタンの処理
        self.create_button_finish(layout_arr['Button_Finish'])

    def create_window(self):
        """ ゲーム ウインド 作成 """
        # ウィンドウタイトル
        title = f"{self.game_title} [{self.calc_name}]"
        # ウィンドウサイズを指定（px単位）
        window_width = 350  # ウィンドウの横幅
        window_height = 440  # ウィンドウの高さ
        b_color = 'lime'
        # ウィンドウ表示
        sub_create_window(self, title,
                          window_width, window_height, b_color)

    def create_layout(self):
        """ 構成レイアウト群定義

        Returns:
            (dict[Layout]): 構成レイアウト群
         """
        layout_all = QVBoxLayout()
        layout_arr = {'List': QVBoxLayout(),
                      'Button_Export': QHBoxLayout(),
                      'Button_Finish': QVBoxLayout(),
                      }
        # left, top, right, bottom
        l_margin = {'List': [20, 10, 10, 20],
                    'Button_Export': [60, 0, 60, 0],
                    'Button_Finish': [80, 0, 80, 0]
                    }
        #
        sub_create_layout(layout_all, layout_arr, l_margin)
        self.setLayout(layout_all)
        return layout_arr

    def create_list_widgets(self, layout):
        """ 「ゲーム結果」表示部内作成

        Args:
            layout (Layout): 配置レイアウト

        """
        g_elm_head, g_elm_val = self.make_table_elm(self.game_grades_rec)
        #
        table = QTableWidget(self)
        table.setStyleSheet(set_style_sheet('QTableWidget ', set_style_base(c='white', bc='black', f=15)))
        table.setColumnCount(4)
        table.setRowCount(len(self.game_grades_rec))
        table.setColumnWidth(0, 80)
        table.setColumnWidth(1, 60)
        table.setColumnWidth(2, 45)
        table.setColumnWidth(3, 70)
        # table.setColumnWidth(4, 50)
        # self.set_table_data(table, g_elm_head, g_elm_val)
        table.setStyleSheet("""
        QHeaderView::section {
            background-color: lightblue;
            color: darkblue;
            font-weight: bold;
        }
        QTableWidget {
            background-color: black;   /* 全体の背景色 */
            color: white;              /* 文字色 */
        }
        """)

        table.setHorizontalHeaderLabels(g_elm_head)
        for row, rec in enumerate(g_elm_val):
            for col in range(4):
                item = QTableWidgetItem(rec[col])
                if col in (2, 3, 4):
                    item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                table.setItem(row, col, item)
        #
        layout.addWidget(table)

    def create_button_export(self, layout):
        """ 「ファイル出力」ボタンの処理

        Args:
            layout (Layout): 配置レイアウト:

        """
        # set style sheet
        style_b = set_style_base(20, 100, '#4169e1', 'yellow', 16)
        style_h = set_style_border('solid', 3, 6, bc='orange')
        s_sheet_b = set_style_sheet('QPushButton', style_b)
        s_sheet_h = set_style_sheet('QPushButton:hover', style_h)
        btn_s_sheet = s_sheet_b + s_sheet_h
        #
        btn_start = create_push_button(self, 'ファイル出力', self.callback_button_export)
        btn_start.setStyleSheet(btn_s_sheet)
        layout.addWidget(btn_start)

    def create_button_finish(self, layout):
        """ 「戻る」ボタンの処理

        Args:
            layout (Layout): 配置レイアウト:

        """
        btn_finish = create_push_button(self, '戻る', self.callback_button_finish)
        style_b = set_style_base(15, 300, '#4169ef', 'yellow', 12)
        style_h = set_style_border('solid', 3, 6, bc='black')
        s_sheet_b = set_style_sheet('QPushButton', style_b)
        s_sheet_h = set_style_sheet('QPushButton:hover', style_h)
        btn_s_sheet = s_sheet_b + s_sheet_h
        btn_finish.setStyleSheet(btn_s_sheet)
        layout.addWidget(btn_finish)

    # ===========[[ Call Backs ]]==============================================
    def callback_button_export(self):
        """ ボタン「ファイル出力」押下時の処理 """
        # 出力Excelファイル名
        f_name, ok = QFileDialog.getSaveFileName(self)
        # print(f"DEBUG callback_button_export {f_name=} {ok=}")
        if len(f_name) == 0:
            return
        # print(f"DEBUG callback_button_export {is_file=} {os.path.splitext(f_name)=}")
        # 拡張子チェック
        _, extension = os.path.splitext(f_name)
        if extension == '':
            f_name += ".xlsx"
        elif extension != '.xlsx':
            print('Error Excelファイル(拡張子が[.xlsx])ではありません')
            msg_box_error(f"Excelファイル(拡張子が[.xlsx])ではありません。\n"
                          f"[{os.path.basename(f_name)}]")
            return
        # シート名
        s_name = datetime.datetime.now().strftime('%m月-%d日_%H時-%M分-%S秒')
        # Pandas DataFrameへ変換
        # print(f"DEBUG callback_button_export {self.quest_num=} {self.calc_name=}")
        # print(f"DEBUG callback_button_export {self.digits_1=} {self.digits_2=}")
        # print(f"DEBUG callback_button_export {self.game_grades_rec=}")
        # rec[0] : 問題数
        # rec[1] : 正解数
        # rec[2] : 使用時間
        # rec[3] : 実施日時
        game_df = pd.DataFrame(
            {'実施日': [rec[3][:10] for rec in self.game_grades_rec],
             '実施時': [rec[3][11:] for rec in self.game_grades_rec],
             '正解数': [str(rec[1]) for rec in self.game_grades_rec],
             '得点': [self.cal_score(rec[1], self.quest_num) for rec in self.game_grades_rec],
             '経過時間': [self.sep_min_sec(rec[2]) for rec in self.game_grades_rec]
             })
        # print(f"DEBUG callback_button_export {game_df=}")
        # ヘッダー
        header = [["ユーザ名", self.game_user],
                  ["ゲーム数", self.quest_num],
                  ['ゲーム種類', self.calc_name],
                  ['問題桁数 1', f"{self.digits_1}桁"],
                  ['問題桁数 2', f"{self.digits_2}桁"],
                  ['', '']
                  ]
        # ヘッダー : alignment
        data_alignment = ['left', 'left', 'right', 'right', 'right']
        # ヘッダー : カラム幅
        col_width = [18, 12, 8, 8, 10]
        # pandas DataFrame を openpyxl のシートにコピー
        wk_book, wk_sheet = self.copy_excel_sheet(f_name, s_name, header, game_df)
        # シート内表示形式編集
        col_s = 1
        col_e = 5
        row_s = len(header)+1
        row_e = len(header)+1+len(game_df)
        self.setting_attr(wk_sheet, header, data_alignment, col_width, col_s, col_e, row_s, row_e)
        # グラフ作成
        # self.make_graph(wk_sheet,  col_s, col_e, row_s, row_e)
        # ファイルへ書き出し
        try:
            wk_book.save(f_name)
        except PermissionError as e:
            print(f"DEBUG PermissionError {str(e)=}")
            msg_box_error(f"作業中のファイルを指定しました。\n"
                          f"[{os.path.basename(f_name)}]\n"
                          f"該当のファイルを閉じるか、別ファイルを指定してください。"
                          )

    def callback_button_finish(self):
        """ ボタン「戻る」押下時の処理 """
        self.close()

    # ===========[[ Sub Functions ]]===========================================
    @staticmethod
    def set_table_data(table, g_elm_head, g_elm_val):
        """　Table Widget にデータを設定する

        Args:
            table (QTableWidget): 設定先 Table
            g_elm_head (list[str]): ヘッダ用表示文字列
            g_elm_val (list[list[any]]): データ本体
        """
        for row, record in enumerate(g_elm_val):
            for col, elm in enumerate(record):
                new_item = QTableWidgetItem(elm)
                table.setItem(row, col, new_item)
        #
        table.setHorizontalHeaderLabels(g_elm_head)

    def make_table_elm(self, game_records):
        """ DB取得データを表示形式に編集する

        Args:
            game_records (list[tuple[any]]): DB取得データ

        Returns:
            g_elm_head(list[str]): ヘッダー
            g_elm_val(list[any]): 表示形式

        """
        g_elm_val = []
        for g_record in game_records:
            # g_score = str((float(g_record[1]) / g_record[0]) * 100.0) + '点'
            # g_time = str(g_record[2]) + '秒'
            (g_dt, g_tm) = self.sep_dt_tm(g_record[3])
            g_score = self.cal_score(g_record[1], self.quest_num)
            g_min_sec = self.sep_min_sec(g_record[2])
            # g_dt = g_record[3][0:10]
            # g_tm = g_record[3][11:]
            print(f"{g_dt=}  {g_tm=}  {g_score=}  {g_min_sec=}")
            g_elm_val.append([g_dt, g_tm, g_score, g_min_sec])
        g_elm_head = ['日', '時', '成績.点', 'タイム.分:秒']
        return g_elm_head, g_elm_val

    @staticmethod
    def copy_excel_sheet(f_name, s_name, header, df_records):
        """ pandasのDataFrameを、openpyxlのsheetにコピーする

        Args:
            f_name (str): Excelファイル名
            s_name (str): シート名
            header(list[any]): ヘッダ
            df_records (DataFrame): コピーデータ

        Returns:
            wk_book(Workbook): openpyxlのWork Book
            wk_sheet(Worksheet): openpyxlのWork Sheet

        """
        if os.path.exists(f_name):
            # 既にExcelファイルがある -> 既存ファイルに新規シート追加
            wk_book = load_workbook(f_name)
            wk_sheet = wk_book.create_sheet()
        else:
            # Excelファイルない -> 新規Book、デフォルトのシート
            wk_book = Workbook()
            wk_sheet = wk_book.active
        wk_sheet.title = s_name
        # Header
        for rec in header:
            print(f"ViewGrades copy_excel_sheet {rec=}")
            wk_sheet.append(rec)
        # pandas から openpyxl のシートにコピー
        for row in dataframe_to_rows(df_records, index=False, header=True):
            wk_sheet.append(row)
        return wk_book, wk_sheet

    @staticmethod
    def setting_attr(sheet, header, data_alignment, col_width,
                     data_col_s, data_col_e, data_row_s, data_row_e):
        """ シート内表示形式編集

        Args:
            sheet (openpyxl.sheet): 対象シート
            header (list[list[any]]): ヘッダ情報
            data_alignment (list[str]): ヘッダアライメント
            col_width (list[int]): ヘッダカラム幅
            data_col_s (int): データ本体 開始カラム番号
            data_col_e (int): データ本体 修了カラム番号
            data_row_s (int): データ本体 開始行番号
            data_row_e (int): データ本体 終了行番号

        """
        # Border
        side = Side(style='thick', color='000000')  # thin, thick, double
        border_spec = Border(top=side, bottom=side, left=side, right=side)
        for row in range(data_row_s, data_row_e + 1):
            for col in range(data_col_s, data_col_e + 1):
                sheet.cell(row=row, column=col).border = border_spec
        # Alignment (Header)
        for row in range(len(header)):
            sheet.cell(row=row+1, column=1).alignment = Alignment(horizontal="right")
        # Alignment (Title)
        for col in range(data_col_s, data_col_e + 1):
            sheet.cell(row=data_row_s, column=col).alignment = Alignment(horizontal="center")
        # Alignment (data)
        for row in range(data_row_s+1, data_row_e+2):
            for no, col in enumerate(range(data_col_s, data_col_e+1)):
                sheet.cell(row=row, column=col).alignment = Alignment(horizontal=data_alignment[no])
        # カラム幅
        for no, col in enumerate(range(data_col_s, data_col_e+1)):
            sheet.cell(row=data_row_s, column=col).alignment = Alignment(horizontal="center")
            col_name = sheet.cell(row=1, column=col).column_letter
            sheet.column_dimensions[col_name].width = col_width[no]
        # タイトル Font、背景色
        font_spec = Font(size=14, bold=True, italic=False)
        fill_spec = PatternFill(patternType='solid', fgColor='d3d3d3')
        for col in range(data_col_s, data_col_e + 1):
            sheet.cell(row=data_row_s, column=col).font = font_spec
            sheet.cell(row=data_row_s, column=col).fill = fill_spec

    @staticmethod
    def make_graph(wk_sheet, col_s, col_e, row_s, row_e):
        src = Reference(wk_sheet, min_col=col_s+2, min_row=row_s, max_col=col_s+2, max_row=row_e)
        chart = LineChart()
        chart.y_axis.scaling.max = 100
        chart.add_data(src, titles_from_data=True)
        wk_sheet.add_chart(chart)

    @staticmethod
    def sep_dt_tm(dt_tm):
        return dt_tm[0:10], dt_tm[11:]

    @staticmethod
    def cal_score(c_count, q_num):
        return str(round(float(c_count) / float(q_num) * 100.0, 1))

    @staticmethod
    def sep_min_sec(sec):
        return f"{int(sec / 60)}:{sec % 60:02d}"
