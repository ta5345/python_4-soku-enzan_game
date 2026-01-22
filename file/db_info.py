import datetime

import sqlite3


class DbInfo:
    def __init__(self):
        self.db_attr = None
        self.db_file = ""
        #
        self.conn = None
        self.cursor = None
        #
        self.res = None

    def open_db(self, db_file):
        """ DBオープン

        Args:
            db_file (str): sqlite3 DBファイル名

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        try:
            self.conn = sqlite3.connect(db_file)
            self.cursor = self.conn.cursor()
        except sqlite3.Error as e:
            print(f"DEBUG open_db Error {str(e)=}")
            return f"DB オープンエラー {str(e)}"
        return None

    def exec_comm(self, sql_script):
        """ select以外のSQL処理実行

        Args:
            sql_script (str): SQL実行構文

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        try:
            self.cursor.execute(sql_script)
            return None
        except sqlite3.OperationalError as e:
            return str(e)

    def exec_select(self, sql_script):
        """ レコード検索処理実行

        Args:
            sql_script (str): select構文

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo exec_select {sql_script=}")
        self.res = None
        try:
            self.res = self.cursor.execute(sql_script)
            return None
        except sqlite3.OperationalError as e:
            return str(e)

    def get_records(self):
        """ selectしたレコード取得

        Returns:
            recs (list[tuple]): 取得レコード　/ None 対象レコードなし
        """
        if self.res is None:
            return None
        recs = self.res.fetchall()
        # print(f"DbInfo get_records {len(recs)=}")
        return recs

    def get_record_id(self):
        """ selectしたレコードのID(先頭レコードの先頭カラム)の取得

        Returns:
            id (int): レコードのID / 0 レコードなし
        """
        recs = self.get_records()
        if len(recs) == 0:
            return 0
        return recs[0][0]

    def get_last_rowid(self):
        """ Insertしたレコードの自動採番されたIDを取得

        Returns:
            last_rowid (int): rowid
        """
        return self.cursor.lastrowid

    def commit(self):
        """ コミット
        """
        self.conn.commit()

    def close_db(self):
        """ DB クローズ
        """
        self.cursor.close()

# ---------------------------------------------------------------------
    def insert_user(self, u_name, pw):
        """ ユーザ情報(User_Infoテーブル) 登録

        Args:
            u_name (str): ユーザ名
            pw (str): パスワード

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo insert_user　{u_name=} {pw=}")
        sql_script = f"""
                        insert into user_info
                            (u_name, password, created_at)
                            values
                            ( '{u_name}', '{pw}', '{self.get_now()}' );
                    """
        err_msg = self.exec_comm(sql_script)
        if err_msg is not None:
            return "user_info Insert Error " + err_msg
        self.conn.commit()
        # print(f"last_id = {self.get_last_rowid()}")
        return None

    def select_user(self, u_name, pw=""):
        """ ユーザ情報(User_Infoテーブル) 検索

        Args:
            u_name (str): ユーザID
            pw (str): パスワード(省略時：条件としない)

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo select_user　{u_name=} {pw=}")
        add_pw = ""
        if pw != "":
            add_pw = f" and password = '{pw}'"
        sql_script = f"select u_id from user_info where u_name = '{u_name}'{add_pw} and deleted_at is null;"
        #
        err_msg = self.exec_select(sql_script)
        return err_msg

    def insert_game_info_tuple(self, tuple_param):
        """ ゲーム条件情報(game_infoテーブル) 登録 (引数： tuple)

        Args:
            tuple_param (tuple): ゲーム条件
                                    [0]: ゲーム個数
                                    [1]: ゲーム種類
                                    [2]: 桁数１
                                    [3]: 桁数２

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        return self.insert_game_info(tuple_param[0], tuple_param[1], tuple_param[2], tuple_param[3])

    def insert_game_info(self, num, g_type, d1, d2):
        """ ゲーム条件情報(game_infoテーブル) 登録

        Args:
            num (int): ゲーム個数
            g_type (int):ゲーム種類
            d1 (int): 桁数１
            d2 (int): 桁数２

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo insert_game_info {g_type=} {num=} {d1=} {d2=}")
        sql_script = f"""
                        insert into game_info
                            (g_type, num_q, digit_1, digit_2, created_at)
                            values
                            ( {g_type}, {num}, {d1}, {d2}, '{self.get_now()}' );
                    """
        err_msg = self.exec_comm(sql_script)
        if err_msg is not None:
            return "game_info Insert Error " + err_msg
        self.conn.commit()
        return None

    def select_game_info_tuple(self, tuple_param):
        """ ゲーム条件情報(game_infoテーブル) 検索 (引数： tuple)

                Args:
                    tuple_param (tuple): ゲーム条件
                                            [0]: ゲーム個数
                                            [1]: ゲーム種類
                                            [2]: 桁数１
                                            [3]: 桁数２

                Returns:
                    err_msg (str): エラーメッセージ(エラー時) / 正常時:None
                """
        return self.select_game_info(tuple_param[0], tuple_param[1], tuple_param[2], tuple_param[3])

    def select_game_info(self, num, g_type, d1, d2):
        """ ゲーム条件情報(game_infoテーブル) 検索

        Args:
            num (int): ゲーム個数
            g_type (int):ゲーム種類
            d1 (int): 桁数１
            d2 (int): 桁数２

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo select_game_info {g_type=} {num=} {d1=} {d2=}")
        sql_script = f"""
                        select g_id from game_info
                        where g_type = {g_type} and num_q = {num}
                          and digit_1 = {d1} and digit_2 = {d2}
                          and deleted_at is null
                    """
        err_msg = self.exec_select(sql_script)
        return err_msg

    def insert_game_score(self, u_id, g_id, c_count, use_time):
        """ ゲーム成績情報(game_scoreテーブル) 登録

        Args:
            u_id (int): ユーザID
            g_id (int): ゲーム条件ID
            c_count (int): 正解数
            use_time (int): 使用時間(秒)

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo insert_game_score {u_id=} {g_id=} {c_count=} {use_time=}")
        sql_script = f"""
                        insert into game_score
                            (u_id, g_id, c_count, use_time, created_at)
                            values
                            ( {u_id}, {g_id}, {c_count}, {use_time}, '{self.get_now()}' );
                    """
        err_msg = self.exec_comm(sql_script)
        if err_msg is not None:
            return "game_score Insert Error " + err_msg
        self.conn.commit()
        return None

    def select_game_score(self, u_id, g_id):
        """ ゲーム成績情報(game_scoreテーブル) 検索

        Args:
            u_id (int): ユーザID
            g_id (int): ゲーム条件ID

        Returns:
            err_msg (str): エラーメッセージ(エラー時) / 正常時:None
        """
        # print(f"DbInfo select_game_score {u_id=} {g_id=}")
        sql_script = f"""
                        select s_id, c_count, use_time, created_at from game_score
                            where u_id = {u_id} and g_id = {g_id}
                            and deleted_at is null
                            order by created_at
                        """
        err_msg = self.exec_select(sql_script)
        return err_msg

    @staticmethod
    def get_now():
        """ 現在日時取得

        Returns:
            str_now (str): 現在日時(YYYY-MM-DD HH:MM:DD)
        """
        now = datetime.datetime.now()
        str_now = now.strftime("%Y-%m-%d %H:%M:%S")
        return str_now
