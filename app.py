from flask import Flask, render_template, request, redirect, url_for # htmlを読み込む

# Flaskアプリケーションのインスタンスを作成
app = Flask(__name__)

# ToDoリストのデータを用意
# 今はサーバーが停止すると消える一時的なデータとしてリストを定義する
todo_list = [
    {"id": 1, "content": "Flaskの環境構築を完了する", "done": True},
    {"id": 2, "content": "ToDoリストのデータ表示機能を実装する", "done": False},
    {"id": 3, "content": "Git/Githubの使い方を復習する", "done": False}
]
# ルーティングの定義 : '/' (トップページ)にアクセスが来たら、index関数を実行する
@app.route('/')
def index():
    # ブラウザに返すレスポンス
    # 'todos'という名前で、上の todo_listをHTMLに送る
    return render_template('index.html', todos=todo_list)

@app.route('/add', methods=['post'])
def add_todo():
        # 1.フォームからデータを取得する
        new_content = request.form.get('content') # HTMLフォームのname="content"を取得

        # 2.新しいタスクのIDを決定(既存のリストのIDの最大値+1)
        new_id = len(todo_list) + 1

        # 3.新しいタスクをリストに追加する
        new_task = {"id": new_id, "content": new_content, "done": False}
        todo_list.append(new_task)

        # 4.トップページにリダイレクトして一覧を再表示する
        return redirect(url_for('index'))

@app.route('/complete/<int:todo_id>')
def complete_todo(todo_id):
     # 1.受け取ったIDに一致するタスクを見つける
     for todo in todo_list:
          if todo['id'] == todo_id:
               # 2.タスクの完了ステータスを反転させる (True <-> False)
               todo['done'] = not todo['done']
               break # 見つけたらループ終了
          
    #　3. トップページにリダイレクトして一覧を再表示する
     return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>', methods=['POST'])
def delete_todo(todo_id):
     # todo_listを新しいリストで上書きします
     # 受け取ったIDと異なるIDのタスクだけを残します (=一致するタスクは削除)
     global todo_list # todo_listを関数内で変更するために必要
     todo_list = [todo for todo in todo_list if todo['id'] != todo_id]

     # トップページにリダイレクト
     return redirect(url_for('index'))

# アプリケーションの起動
if __name__ == '__main__':
    # debug=True でコードの変更が自動で反映されるようになります
    app.run(debug=True)


# memo
# 次はGitのバージョン管理の導入