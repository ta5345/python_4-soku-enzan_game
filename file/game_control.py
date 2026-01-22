""" ゲーム制御 """
import sys
import yaml     # pip install pyyaml
from PySide6.QtCore import Slot

from game_model import GameModel
from view_user import ViewUser
from view_game import ViewGame
from view_grades import ViewGrades
from db_info import DbInfo
from create_widgets import msg_box_error


class ControlGame:
    def __init__(self, view_main):
        """ 初期設定

        Args:
            view_main (class ViewMain): メイン画面
        """
        self.view_main = view_main
        # Model
        self.g_model = GameModel()
        # DB Access
        self.db_info = DbInfo()
        #
        self.view_user = None
        # read yaml
        err_msg = self.get_yaml(self.g_model)
        if err_msg is not None:
            msg_box_error(err_msg)
            sys.exit(1)
        # メイン画面表示
        self.view_main.connect_model(self)
        self.view_main.create_view()
        # Open DB
        err_msg = self.db_info.open_db(self.g_model.db_file)
        if err_msg is not None:
            msg_box_error(f"DBオープンできません {err_msg}")
            sys.exit(1)
        # ユーザ選択
        u_name = self.g_model.current_user[1]
        err_msg = self.db_info.select_user(u_name)
        if err_msg is not None:
            msg_box_error(f"ユーザ検索 Error {err_msg}")
            sys.exit(1)
        u_id = self.db_info.get_record_id()
        #
        self.set_cur_user(u_name, u_id)

    # ===========[[ Slot ]]====================================================
    @Slot()
    def disp_user_view(self):
        """ 「ユーザ切替・登録画面」を呼び出し
        """
        self.view_user = ViewUser()
        self.view_user.create_view(self, self.g_model.game_title)
        self.view_user.disp_cur_user(self.g_model.current_user[1])
        self.view_user.exec()

    @Slot(dict)
    def disp_game_view(self):
        """ 「ゲーム実施画面」を呼び出し
        """
        # print(f"ControlGame disp_game_view")
        v_game = ViewGame()
        v_game.create_view(self, self.g_model.game_title, self.g_model.current_conditions)
        v_game.exec()

    @Slot(dict)
    def disp_grades_view(self):
        """ 「成績表示画面」表示
        """
        # print(f"ControlGame disp_grades_view in")
        # 成績検索
        u_id = self.g_model.current_user[0]
        err_msg = self.db_info.select_game_info_tuple(self.g_model.current_conditions)
        if err_msg is not None:
            print(f"DB Error : {err_msg}")
            msg_box_error(f"ゲーム条件検索 Error  {err_msg}")
            return
        g_id = self.db_info.get_record_id()
        if g_id == 0:
            msg_box_error(f"この条件でのゲームは未実施です。")
            return
        err_msg = self.db_info.select_game_score(u_id, g_id)
        if err_msg is not None:
            print(f"DB Error : {err_msg}")
            msg_box_error(f"ゲーム成績検索 Error  {err_msg}")
            return
        score_recs = self.db_info.get_records()
        if score_recs is None:
            msg_box_error(f"この条件でのゲームは未実施です。")
            return
        # 画面表示
        v_grades = ViewGrades()
        g_title = self.g_model.game_title
        g_user = self.g_model.current_user[1]
        v_grades.create_view(self, g_title, g_user, self.g_model.current_conditions, score_recs)
        v_grades.exec()

    @Slot(int)
    def push_finish_button(self, val):
        """ ゲーム終了

        Args:
            val (int): 終了コード

        """
        sys.exit(val)

    @Slot(dict)
    def change_user(self, dict_check_user):
        """ ユーザ切替 DB検索し登録済みを確認（未登録時はエラーダイアログ表示）

        Args:
            dict_check_user (dict): 切替先ユーザ
                                        [name]: ユーザ名
                                        [password]: パスワード
        """
        u_name = dict_check_user["name"]
        passwd = dict_check_user["passwd"]
        # print(f"ControlGame change_user {u_name=} {passwd=}")
        err_msg = self.db_info.select_user(u_name, passwd)
        # print(f"ControlGame change_user {u_name=} {passwd=} {err_msg}")
        if err_msg is not None:
            msg_box_error(err_msg)
            return
        u_id = self.db_info.get_record_id()
        # print(f"ControlGame change_user {u_id=}")
        if u_id == 0:
            msg_box_error("指定のユーザID、パスワードは未登録です。")
            return
        self.set_cur_user(u_name, u_id)
        return

    @Slot(dict)
    def create_user(self, dict_create_user):
        """ 新規ユーザ登録 DBに登録（ユーザ名登録済み時はエラーダイアログ表示）

        Args:
            dict_create_user (dict): 新規ユーザ
                                        [name]: ユーザ名
                                        [password]: パスワード
        """
        u_name = dict_create_user["name"]
        passwd = dict_create_user["passwd"]
        # print(f"ControlGame dict_create_user {u_name=} {passwd=}")
        # 登録済み確認
        err_msg = self.db_info.select_user(u_name)
        if err_msg is not None:
            msg_box_error(err_msg)
            return
        u_id = self.db_info.get_record_id()
        if u_id > 0:
            msg_box_error(f"{u_name}は既に登録済みです")
            return
        # ユーザ登録
        err_msg = self.db_info.insert_user(u_name, passwd)
        if err_msg is not None:
            msg_box_error(err_msg)
            return
        u_id = self.db_info.get_last_rowid()
        self.set_cur_user(u_name, u_id)
        return

    @Slot(dict)
    def store_game_grades(self, tuple_store_data):
        """ 成績登録 ゲーム条件が未登録ならば、登録する

        Args:
            tuple_store_data (tuple): 成績
                                        [0]: 正解数
                                        [1]: 使用時間(秒)

        Returns:

        """
        # print(f"ControlGame store_game_grades in {tuple_store_data=}")
        (c_count, use_time) = tuple_store_data
        # game_info 検索
        err_msg = self.db_info.select_game_info_tuple(self.g_model.current_conditions)
        if err_msg is not None:
            msg_box_error(f"ゲーム条件エラー　{err_msg}")
            return
        g_id = self.db_info.get_record_id()
        print(f"ControlGame store_game_grades {g_id=}")
        if g_id == 0:
            # 未登録 -> 新規登録
            err_msg = self.db_info.insert_game_info_tuple(self.g_model.current_conditions)
            if err_msg is not None:
                msg_box_error(f"ゲーム条件登録エラー　{err_msg}")
                return
            g_id = self.db_info.get_last_rowid()
        # 成績登録
        u_id = self.g_model.current_user[0]
        err_msg = self.db_info.insert_game_score(u_id, g_id, c_count, use_time)
        if err_msg is not None:
            msg_box_error(f"ゲーム成績登録エラー　{err_msg}")
            return

    # # ===========[[ Sub Functions ]]===========================================
    @staticmethod
    def get_yaml(g_model):
        """ yamlファイルより読み込み

        Args:
            g_model (class): 取り込み先

        Returns:
            err_mag (str): エラー時のメッセージ (正常時はNone)

        """
        yaml_keys = [{"key1": "db_file", "key2": "file_name", "val": None},     # DB file name
                     {"key1": "init_user", "key2": "id", "val": None},          # ユーザID 初期値
                     {"key1": "init_user", "key2": "name", "val": None},        # ユーザ名 初期値
                     {"key1": "init_user", "key2": "password", "val": None},    # パスワード 初期値
                     {"key1": "init_condition", "key2": "num", "val": None},    # ゲーム条件 問題数 初期値
                     {"key1": "init_condition", "key2": "type", "val": None},   # ゲーム条件 演算タイプ 初期値
                     {"key1": "init_condition", "key2": "dig", "val": None},    # ゲーム条件 問題桁数 初期値
                     {"key1": "min", "key2": "num", "val": None},               # 問題数 下限
                     {"key1": "min", "key2": "dig", "val": None},               # 桁数 下限
                     {"key1": "max", "key2": "num", "val": None},               # 問題数 上限
                     {"key1": "max", "key2": "dig", "val": None},               # 桁数 上限
                     ]
        # Open Yaml file
        file_name = g_model.yaml_file
        try:
            with open(file_name, encoding='utf-8') as f:
                yaml_data = yaml.safe_load(f)
        except FileNotFoundError:
            return f"Yaml ファイル Open エラー [{file_name}]"
        # データ取出し
        for item in yaml_keys:
            try:
                get_val = yaml_data[item["key1"]][item["key2"]]
            except KeyError as e:
                return f"Yamlキーエラー  {item["key1"]}/{item["key2"]} : {e}"
            item["val"] = get_val
        # データ設定
        g_model.db_file = yaml_keys[0]["val"]
        u_id = yaml_keys[1]["val"]
        u_name = yaml_keys[2]["val"]
        u_pw = yaml_keys[3]["val"]
        g_model.current_user = (u_id, u_name, u_pw)
        c_num = yaml_keys[4]["val"]
        c_type = yaml_keys[5]["val"]
        c_dig = yaml_keys[6]["val"]
        g_model.current_conditions = (c_num, c_type, c_dig, c_dig)
        min_num = yaml_keys[7]["val"]
        min_dig = yaml_keys[8]["val"]
        max_num = yaml_keys[9]["val"]
        max_dig = yaml_keys[10]["val"]
        g_model.min_max_q_num = (min_num, max_num)
        g_model.min_max_digit = (min_dig, max_dig)
        return None

    def set_cur_user(self, u_name, u_id):
        """ カレントユーザ表示

        Args:
            u_name (str): ユーザ名
            u_id (int): ユーザID
        """
        # print(f"ControlGame set_cur_user {u_name=} {u_id=}")
        # Model内データ更新
        self.g_model.current_user = (u_id, u_name)
        # 画面内表示更新
        self.view_main.set_cur_user(u_name)
        if self.view_user is not None:
            self.view_user.disp_cur_user(u_name)
        return
