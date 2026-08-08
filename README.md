# Django Todo App 🐇

Djangoの学習を目的として作成したTodoアプリです。

初めてDjangoを使用し、基本的なCRUD機能を実装しました。

## Features

- Create：タスクの追加
- Read：タスク一覧の表示
- Update：タスクを完了状態に変更
- Delete：タスクの削除

## Tech Stack

- Python
- Django
- SQLite
- HTML
- CSS

## Learning

Djangoにおける基本的なデータの流れを学習しました。

画面 → URL → View → ORM → Database → Redirect → 画面

また、Django TemplateとStatic Filesを利用して、
CSSおよび簡単なアニメーションを実装しています。

## Testing

Djangoのテスト機能を使用し、基本的なCRUD処理のテストを実装しています。

- Create：Todoが正常に作成されることを確認
- Update：完了状態が正常に更新されることを確認
- Delete：Todoが正常に削除されることを確認

テスト実行：

```bash
python manage.py test

```

現在は基本的な正常系テストを実装済みです。
今後、バリデーションの追加とあわせて異常系テストも実装予定です。