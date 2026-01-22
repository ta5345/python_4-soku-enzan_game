""" Model & EnumCalc """
from enum import Enum


class GameModel:

    def __init__(self):
        self._game_title = "四則演算トレーニング V1.0"
        # Yaml file
        self._yaml_file = "./game_info.yaml"
        # db file (sqlite3)
        self._db_file = ""
        # ゲーム条件 名称
        self._condition_name = ("ゲーム種類", "ゲーム問題数", "桁数１" "桁数２")
        # ゲーム条件 範囲
        (self.__min_q_num, self.__max_q_num) = 1, 1
        (self.__min_digit, self.__max_digit) = 1, 1
        # 現在のユーザとゲーム条件
        self.__current_user = (-1, "", "")  # id, name, password
        self.__current_conditions = (1, 1, 1, 1)  # num, type, dig1, dig2

    @property
    def game_title(self):
        return self._game_title

    @property
    def yaml_file(self):
        return self._yaml_file

    @property
    def db_file(self):
        return self._db_file

    @db_file.setter
    def db_file(self, db_file):
        self._db_file = db_file

    @property
    def min_max_q_num(self):
        return self.__min_q_num, self.__max_q_num

    @min_max_q_num.setter
    def min_max_q_num(self, min_max):
        self.__min_q_num = min_max[0]
        self.__max_q_num = min_max[1]

    @property
    def min_max_digit(self):
        return self.__min_digit, self.__max_digit

    @min_max_digit.setter
    def min_max_digit(self, min_max):
        self.__min_digit = min_max[0]
        self.__max_digit = min_max[1]

    @property
    def condition_name(self):
        return self._condition_name

    @property
    def current_user(self):
        return self.__current_user

    @current_user.setter
    def current_user(self, cur_user):
        self.__current_user = cur_user

    @property
    def current_conditions(self):
        # print(f"GameModel current_conditions getter {self.__current_conditions=} {self.__dict__=}")
        return self.__current_conditions

    @current_conditions.setter
    def current_conditions(self, cur_condition):
        self.__current_conditions = cur_condition


class EnumCalc(Enum):
    """ 四則演算 情報 """
    addition =       {'calc': '足し算', 'mark': '＋', 'index': 0}
    subtraction =    {'calc': '引き算', 'mark': '－', 'index': 1}
    multiplication = {'calc': '掛け算', 'mark': '✖', 'index': 2}
    division =       {'calc': '割り算', 'mark': '➗', 'index': 3}


# Test
if __name__ == '__main__':
    # 一覧
    for elm in EnumCalc:
        print(f"{type(elm)=}")
        print(f"{elm.value=}")
        print(f"{elm.value['mark']=}")
    # Search
    for elm in EnumCalc:
        if elm.value['index'] == 3:
            print(f"{elm.value=}")
