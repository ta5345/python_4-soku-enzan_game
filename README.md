# 四則演算トレーニング  V1.0

## 機能

四則演算（足し算、引き算、掛け算、割り算）の問題を表示しキーインで解答します。
・問題数、問題の桁数（1桁、２桁）が選べます。
・問題が表示され、各問題に解答を指定できます。
・解答後に各問題毎の正解/不正解と成績、使用時間が表示されます。
・ユーザごとに成績が保存されます。(DB:sqlite3)
・過去の成績が画面とファイル(Excel)に出力されます。

## 画面説明

   1. メイン画面 (view_main.py)
      ・起動時に表示
      ・他画面の表示ボタン表示
      ・現在のユーザ名表示
      ・ゲーム種類の設定
   2. ユーザ設定画面
      ・現在のユーザの切替
      ・新規ユーザの登録
   3. ゲーム画面
      ・四則演算実施
   4. 成績表示画面
      ・成績の点数と使用時間を表示
      ・Excelファイルへ出力

## ソースファイル

   main.py           メイン
   view_main.py      メイン画面
   view_user.py      ユーザ画面
   view_game.py      ゲーム画面
   view_grades.py    成績表示画面
   game_model.py     変数
   game_control.py   制御
   db_info.py        DBアクセス
   make_questions.py 問題作成
   create_widgets.py Widgets作成
   z_prepare_db.py   初期DB作成

## その他ファイル

   db_info.db        DBファイル
   game_info.yaml    初期値

## DB構成

   DBはsqlite3を使用
   テーブル構成
   ・user_info：ユーザ情報
   ・game_info：ゲーム種類(四則演算種類、問題数等)
   ・game_score：ゲーム成績(点数と使用時間)
   DBの初期化
   ・初期化用にz_prepare_db.pyを用意
      game_info.yamlのdb_file/file_nameで指定したファイルでDBを作成する。
      (3テーブルを作成し、ユーザsampleを登録)
      ファイルがなければ、作成する。
      ファイルがあれば、初期状態に戻す。

## Version

    Python  : 3.12.0
    pyside6 : 6.10.1
    numpy   : 2.4.1
    pandas  : 2.3.3
    openpyxl: 3.1.5
    pyYAML  : 6.0.3

## Bug

四則演算の解答を指定するとき、tabで項目間を移動するが、一部おかしい
