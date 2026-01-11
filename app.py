import random
import time


omikuji = ["大吉", "吉", "凶", "中吉"]  # 結果リストをまとめて定義する

# idx = random.randint(0, 2)  # ランダムに1つ取得するのはちょっと難しそうだ

# print(f"今日の運勢は... {omikuji[idx]}")  # これは簡単

# 入力値(もう一度引く)を代入する変数の初期値を"y"(引く)にする
again = "y"

while again == "y":

    result = random.choice(omikuji)

    # print(f"今日の運勢は... {result}")  # 配列からランダムに1つ取得

    # 出力時に改行しない(end = "")
    # バッファの処理をせずに強制的に出力する(flush = True)
    print("今日の運勢は", end="", flush=True)

    count = 0
    # "..."と3つ出力するため3回ループする条件を指定する
    while count <= 2:
        # 1秒止める
        time.sleep(1)
        # "."を出力する
        print(".", end="", flush=True)
        count += 1

    time.sleep(1)
    # 運勢を出力する(ここでは改行する)
    print(f"{result}")

    again = input("もう1回引きますか？ y/n")
