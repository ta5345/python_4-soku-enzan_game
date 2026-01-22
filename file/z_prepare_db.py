""" DBの事前準備
"""
import sys

from db_info import DbInfo
from game_model import GameModel
from game_control import ControlGame


def create_user_info(t_name):
    sql_script = f"""
        create table if not exists {t_name}
            ( u_id integer PRIMARY KEY AUTOINCREMENT
            , u_name text  not null
            , password text  not null
            , created_at text  not null
            , deleted_at text
            );
        """
    return sql_script


def create_game_info(t_name):
    sql_script = f"""
        create table  if not exists {t_name}
            ( g_id integer PRIMARY KEY AUTOINCREMENT
            , g_type integer  not null
            , num_q integer  not null
            , digit_1 integer  not null
            , digit_2 integer  not null
            , created_at text  not null
            , deleted_at text
            );
        """
    return sql_script


def create_game_score(t_name):
    sql_script = f"""
        create table  if not exists {t_name}
            (s_id integer PRIMARY KEY AUTOINCREMENT
            , u_id integer not null
            , g_id integer not null
            , c_count integer not null
            , use_time integer not null
            , created_at text not null
            , deleted_at text
            );
        """
    return sql_script


def delete_table(t_name):
    return f"delete from {t_name};"


# dict : Table Name
script_arr = [{"t_name": "user_info", "create_spt": create_user_info("user_info")},
              {"t_name": "game_info", "create_spt": create_game_info("game_info")},
              {"t_name": "game_score", "create_spt": create_game_score("game_score")},
              ]


if __name__ == "__main__":
    model = GameModel()
    err_msg = ControlGame.get_yaml(model)
    if err_msg is not None:
        print(err_msg)
        sys.exit(1)
    db_file = model.db_file
    # Open DB
    db_info = DbInfo()
    err_msg = db_info.open_db(db_file)
    if err_msg is not None:
        print(f"{err_msg}")
        sys.exit(1)
    #
    # ===[ Table Create ]=====================
    for dict_script in script_arr:
        err_msg = db_info.exec_comm(dict_script["create_spt"])
        if err_msg is not None:
            print(f"Table {dict_script["t_name"]} create error : {err_msg}")
            db_info.close_db()
            sys.exit(1)
    # ===[ Table Delete ]=====================
    for dict_script in script_arr:
        err_msg = db_info.exec_comm(delete_table(dict_script["t_name"]))
        if err_msg is not None:
            print(f"Table {dict_script["t_name"]} delete error : {err_msg}")
            db_info.close_db()
            sys.exit(1)
    # ==[ Insert user_info ]=====================
    current_user = model.current_user
    err_msg = db_info.insert_user(current_user[1], current_user[2])
    if err_msg is not None:
        print(f"insert_user error : {err_msg}")
        db_info.close_db()
        sys.exit(1)
    # Select User
    err_msg = db_info.select_user(current_user[1])
    if err_msg is not None:
        print(f"select user error : {err_msg}")
        db_info.close_db()
        sys.exit(1)
    records = db_info.get_records()
    if len(records) == 0:
        print(f"table user is not exist init user")
        db_info.close_db()
        sys.exit(1)
    for rec in records:
        print(rec)

    db_info.commit()
    print(f"Table create OK!")

    db_info.close_db()
    sys.exit(0)
