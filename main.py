from flask import Flask, request, render_template
from datetime import datetime
import random

app = Flask(__name__)

@app.route('/')
def index():
    # 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
    return render_template('index.html')

@app.route('/janken')
def janken():
    # 2. じゃんけんアプリの入力フォーム
    return render_template('janken_form.html')

@app.route('/uranai')
def uranai():
    # 3. 占いアプリの入力フォーム
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    # 4. 占いデータ送信先と占い結果表示画面
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "")

    # 入力された生年月日と名前から占い結果を計算
    messages = {
        5: "とてもいい1日になります。散歩をすると猫に会えるでしょう。",
        4: "まあまあの1日です。窓を開けると猫がこちらを見ているでしょう。",
        3: "普通の1日です。公園で昼寝をすると猫に囲まれるでしょう。",
        2: "少し危ない1日です。夜道を歩くと猫に襲われます。",
        1: "あまり良くない1日です。家に帰ると猫が先にベッドで寝ているでしょう。"
    }

    try:
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
        today_int = int(datetime.now().strftime("%Y%m%d"))
        birth_int = int(birth_date.strftime("%Y%m%d"))
        result = [5, 1, 3, 2, 4][(abs(today_int - birth_int) * len(name)) % 5]
        message = messages[result]
        if not name:
            raise ValueError
    except ValueError:
        result = 1
        message = "入力不備で占えませんでした"

    # 占い結果からラッキーアイテムを決定
    lucky_items = {
        5: "バーチャルボーイ",
        4: "ゲームボーイミクロ",
        3: "ニンテンドー2DS",
        2: "Wii U",
        1: "ゲームボーイライト"
    }

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday,
        result=result,
        message=message,
        lucky_item=lucky_items[result]
    )

@app.route('/janken/play', methods=["POST"])
def janken_play():
    # 3. じゃんけんデータ送信先とじゃんけん結果表示画面
    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)
    is_settai = request.form.get("is_settai")

    # リストの中からランダムに選ぶ
    if is_settai:
        if not hand:
            hand = "rock"
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        else:
            cpu = "rock"
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    is_win = False
    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{} の勝ち".format(name)
                is_win = True
            else:
                result_message = "{} の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{} の勝ち".format(name)
                is_win = True
            else:
                result_message = "{} の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{} の勝ち".format(name)
                is_win = True
            else:
                result_message = "{} の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


if __name__ == "__main__":
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)
