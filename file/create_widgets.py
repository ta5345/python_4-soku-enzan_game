""" Widgets 定義
"""
from PySide6.QtWidgets import (QPushButton,
                               QLabel,
                               QLineEdit,
                               QComboBox,
                               QSpinBox,
                               QMessageBox,
                               QSizePolicy,
                               )
from PySide6.QtGui import Qt

SIZE_HIGH = 5
# StyleSheet
DD_Label = 'QLabel {background-color: cyan;}'
SS_Line_Edit = 'QLineEdit {border:2 solid black}'


def sub_create_window(widget, title, size_w, size_h, b_color=None):
    """" ウインド 作成

    Args:
            widget (QWidget): ベースWidget
            title(str): タイトル
            size_w(int): サイズ 幅
            size_h(int): サイズ 高さ
            b_color(str): 背景色

    """
    # ウィンドウタイトル
    widget.setWindowTitle(title)
    # ウィンドウサイズの固定
    widget.setFixedSize(size_w, size_h)
    # 背景色
    if b_color is not None:
        widget.setStyleSheet(f"background-color: {b_color}")


def sub_create_layout(base_layout, sub_layouts, margins):
    """ 構成レイアウト群定義

    Args:
        base_layout(Q*Layout): 親のレイアウト
        sub_layouts(dict[layout]): 子のレイアウト
        margins(dict[str,list[int]]): レイアウト間のマージン  left, top, right, bottom
     """
    for key, val in sub_layouts.items():
        val.setContentsMargins(margins[key][0], margins[key][1], margins[key][2], margins[key][3])
        base_layout.addLayout(val)


def create_label_1(widget, title):
    """ ラベル 1 : 表示項目用
    
    Args:
        widget (QWidget): ベースWidget
        title (str): ラベル表示文字
    """
    lbl = create_label(widget, title)
    lbl_style_bs = set_style_base(20, 90, 'cyan', 'black', 14)
    lbl_style_br = set_style_border(s='solid', w=2, bc='gray')
    lbl_style = set_style_sheet('QLabel', lbl_style_bs + lbl_style_br)
    lbl.setStyleSheet(lbl_style)
    return lbl


def create_label_2(widget, title):
    """ ラベル 2 : データ指定項目用
    
    Args:
        widget (QWidget): ベースWidget
        title (str): ラベル表示文字
    """
    lbl = create_label(widget, title)
    lbl_style_bs = set_style_base(h=20, w=30, c='black', f=14)
    # lbl_style_br = set_style_border(s='solid', w=2, bc='gray')
    lbl_style = set_style_sheet('QLabel', lbl_style_bs)
    lbl.setStyleSheet(lbl_style)
    lbl.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Preferred)

    return lbl


def create_label(widget, title):
    """ ラベル

    Args:
        widget (QWidget): ベースWidget
        title (str): タイトル

    Returns:
        my_label(QLabel); 作成ラベル

    """
    my_label = QLabel(widget)
    my_label.setText(title)
    my_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignCenter)
    return my_label


def create_line_edit_1(widget, size_w, text, is_pw, alignment='', readonly=False):
    """ 文字入力(行) 1 : 文字入力用

    Args:
        widget (QWidget): ベースWidget
        size_w (int): 幅
        text (str): 表示文字
        is_pw (bool): true:パスワード項目 false:通常
        alignment (str): Alignment
        readonly (bool): 書き込み不可(省略時：可)

    Returns:
        l_edit(QLineEdit); 文字入力

    """
    l_edit = create_line_edit(widget, size_w, text, alignment, readonly)
    l_edit_style_bs = set_style_base(20, size_w, 'white', 'black', 16)
    l_edit_style_br = set_style_border(s='solid', w=2, bc='orange')
    l_edit.setStyleSheet(l_edit_style_bs + l_edit_style_br)
    if is_pw:
        l_edit.setEchoMode(QLineEdit.Password)
    return l_edit


def create_line_edit_2(widget, size_w, text, alignment=''):
    """ 文字入力(行) 2 : 文字表示用

    Args:
        widget (QWidget): ベースWidget
        size_w (int): 幅
        text (str): 表示文字
        alignment (str): Alignment

    Returns:
        l_edit(QLineEdit); 文字入力

    """
    l_edit = create_line_edit(widget, size_w, text, alignment, True)
    l_edit_style_bs = set_style_base(20, size_w, 'lightgray', 'black', 16)
    l_edit_style_br = set_style_border(s='solid', w=2, bc='blue')
    l_edit.setStyleSheet(l_edit_style_bs + l_edit_style_br)
    return l_edit


def create_line_edit(widget, size_w, text, alignment='', readonly=False):
    """ 文字入力(行)

    Args:
        widget (QWidget): ベースWidget
        size_w (int): 幅
        text (str): 表示文字
        alignment (str): Alignment
        readonly (bool): 書き込み不可(省略時：可)

    Returns:
        my_line_edit(QLineEdit); 文字入力

    """
    # print(f"create_line_edit {text=}")
    my_line_edit = QLineEdit(widget)
    my_line_edit.resize(size_w, SIZE_HIGH)
    my_line_edit.setFixedWidth(size_w)
    set_alignment(my_line_edit, alignment)
    my_line_edit.setReadOnly(readonly)
    # my_line_edit.setStyleSheet(SS_Line_Edit)
    if text is not None:
        my_line_edit.setText(text)
    return my_line_edit


def create_spin_box(widget, size_w, min_max, initial_value):
    """ スピンボックス(上下ボタンの数字入力)

    Args:
        widget (QWidget): ベースWidget
        size_w (int): 幅
        min_max (list[int]): 最小/最大
        initial_value (int): 初期値

    Returns:
        my_spin_box(QSpinBox); スピンボックス

    """
    my_spin_box = QSpinBox(widget)
    my_spin_box.setRange(min_max[0], min_max[1])
    my_spin_box.setValue(initial_value)
    my_spin_box.setEnabled(True)
    my_spin_box.resize(size_w, 20)
    return my_spin_box


def create_combo_box(widget, size_w, add_items, initial_index):
    """ コンボボックス(プルダウン)

    Args:
        widget (QWidget): ベースWidget
        size_w (int): 幅
        add_items (list[any]):  表示項目
        initial_index (): 初期項目番号

    Returns:
        my_combo_box(QComboBox); コンボボックス

    """
    my_combo_box = QComboBox(widget)
    my_combo_box.resize(size_w, SIZE_HIGH)
    my_combo_box.setEditable(False)
    my_combo_box.addItems(add_items)
    my_combo_box.setCurrentIndex(initial_index)
    return my_combo_box


def create_push_button_1(widget, title, call_back):
    """ プッシュボタン 1 : 通常

    Args:
        widget (QWidget): ベースWidget
        title (str): タイトル
        call_back (func): CallBack関数

    Returns:
        p_btn(QPushButton); プッシュボタン

    """
    p_btn = create_push_button(widget, title, call_back)
    style_b = set_style_base(20, 300, '#4169e1', 'yellow', 16)
    style_h = set_style_border('solid', 3, 6, bc='orange')
    s_sheet_b = set_style_sheet('QPushButton', style_b)
    s_sheet_h = set_style_sheet('QPushButton:hover', style_h)
    btn_s_sheet = s_sheet_b + s_sheet_h
    p_btn.setStyleSheet(btn_s_sheet)
    return p_btn


def create_push_button(widget, title, call_back):
    """ プッシュボタン

    Args:
        widget (QWidget): ベースWidget
        title (str): タイトル
        call_back (func): CallBack関数

    Returns:
        my_button(QPushButton); プッシュボタン

    """
    my_button = QPushButton(widget)
    my_button.setText(title)
    my_button.pressed.connect(call_back)
    return my_button


def msg_box_error(text):
    """ エラーダイアログ表示
    
    Args:
        text (str): 表示文字
    """
    m_box = QMessageBox()
    m_box.setText(text)
    m_box.setIcon(QMessageBox.Critical)
    m_box.setWindowTitle("エラー")
    m_box.setStandardButtons(QMessageBox.Ok)
    m_box.exec()


def set_alignment(widget, position):
    """ Alignment 設定

    Args:
        widget (QWidget): 設定先 QWidget
        position (str): Alignment(right,center) Other:left

    """
    if position == 'right':
        widget.setAlignment(Qt.AlignmentFlag.AlignRight)
    elif position == 'center':
        widget.setAlignment(Qt.AlignmentFlag.AlignCenter)
    else:
        widget.setAlignment(Qt.AlignmentFlag.AlignLeft)


def set_style_base(h=None, w=None, bc=None, c=None, f=None):
    """ スタイルシート指定内容設定(本体用) (引数は省略時は未設定)

    Args:
        h (int): 高さ(単位：px)
        w (int): 幅(単位：px)
        bc (str): 背景色
        c (str): 文字色
        f (int): フォントサイズ(単位：px)

    Returns:
        s_sheet(str): スタイルシート指定文字列

    """
    s_sheet = ''
    if h is not None:
        s_sheet += f' height: {h}px;'
    if w is not None:
        s_sheet += f' width: {w}px;'
    if bc is not None:
        s_sheet += f' background-color: {bc};'
    if c is not None:
        s_sheet += f' color: {c};'
    if f is not None:
        s_sheet += f' font: {f}px;'
    return s_sheet


def set_style_border(s=None, r=None, w=None, bc=None):
    """ スタイルシート指定内容設定(Border用) (引数は省略時は未設定)

    Args:
        s (str): style
        r (int): 半径(単位：px)
        w (int): 太さ(単位：px)
        bc (str): 背景色

    Returns:
        s_sheet(str): スタイルシート指定文字列

    """
    s_sheet = ''
    if s is not None:
        s_sheet += f' border-style: {s};'
    if r is not None:
        s_sheet += f' border-radius: {r}px;'
    if w is not None:
        s_sheet += f' border-width: {w}px;'
    if bc is not None:
        s_sheet += f' border-color: {bc};'

    return s_sheet


def set_style_sheet(widget, s_style):
    """ スタイルシート完成

    Args:
        widget (str): 設定先widget
        s_style (str): スタイルシート

    Returns:
        s_sheet(str): スタイルシート指定文字列

    """
    return widget + ' {' + s_style + ' }'


if __name__ == '__main__':
    print(set_style_sheet('QLabel', set_style_base(f=12)))
    print(set_style_sheet('QLabel', set_style_base(f=12, h=10, w=50, bc='black', c='pink')))
