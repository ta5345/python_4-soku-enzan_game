""" 四則演算の問題を作成 """
import random


def make_game_questions(q_num, calc_type, digit_1, digit_2):
    """ ゲームの問題を作成する

    Args:
        q_num (int): ゲーム問題数
        calc_type (int): 演算種類
        digit_1 (int): 問題の桁数 最初
        digit_2 (int): 問題の桁数 次

    Returns:
        (list[int]): 問題 最初
        (list[int]): 問題 次
        (list[int]): 答え

    """
    # print(f"DEBUG make_game_questions --- {calc_type=} {digit_1=} {digit_2=}")
    dig_range = {1: (2, 9),         # 桁数=1 -> 2から9の範囲で数字を選ぶ
                 2: (11, 99),       # 桁数=2 -> 11から99の範囲で数字を選ぶ
                 3: (101, 999)      # 桁数=3 -> 101から999の範囲で数字を選ぶ
                 }
    # 問題間の重複を防ぐため、いったんsetに入れる
    s_save = set()     # Set Type
    while True:
        d_renge = dig_range[digit_1]
        qs1 = random.randint(d_renge[0], d_renge[1])
        d_renge = dig_range[digit_2]
        qs2 = random.randint(d_renge[0], d_renge[1])
        str_qu = str(qs1).zfill(4) + str(qs2).zfill(4)
        s_save.add(str_qu)      # setに格納 (既にあれば未登録)
        if len(s_save) >= q_num:
            break
    # 問題と解答を格納
    t_q1 = []
    t_q2 = []
    t_aw = []
    for s_val in s_save:
        qq1 = int(s_val[:4])
        qq2 = int(s_val[4:])
        # print(f"DEBUG make_game_questions --- {s_val=} {qq1=}  {qq2=}")
        if calc_type in (0, 1):  # 足し算、引き算
            wk = qq1 + qq2
        else:                    # 掛け算、割り算
            wk = qq1 * qq2
        if calc_type in (0, 2):  # 足し算、掛け算
            aw = wk
        else:                    # 引き算、割り算　-> 問題と答えを入れ替える
            aw = qq2
            qq2 = qq1
            qq1 = wk
        t_q1.append(qq1)
        t_q2.append(qq2)
        t_aw.append(aw)
    # print(f"make_game_questions --- {t_q1=}")
    # print(f"make_game_questions --- {t_q2=}")
    # print(f"make_game_questions --- {t_aw=}")
    return t_q1, t_q2, t_aw
