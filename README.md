# Django Todo App 🐇

Djangoの学習を目的として作成したTodoアプリです。

初めてDjangoを使用し、基本的なCRUD機能、フォームバリデーション、
正常系・異常系テストを実装しました。

## Features

- Create：タスクの追加
- Read：タスク一覧の表示
- Update：タスクを完了状態に変更
- Delete：タスクの削除
- Validation：タイトル・優先度の入力値チェック
- Error Handling：入力エラーを画面上に表示

## Tech Stack

- Python
- Django
- SQLite
- HTML
- CSS

## Learning

Djangoにおける基本的なデータの流れを学習しました。

画面 → URL → View → Form → ORM → Database → Redirect → 画面

また、Django TemplateとStatic Filesを利用して、
CSSおよび簡単なアニメーションを実装しています。

### Form Validation

Djangoの`ModelForm`を使用し、
入力値の検証処理をViewからFormへ分離しました。

- タイトルの必須入力チェック
- 優先度が「高・中・低」のいずれかであることをチェック
- 不正な入力の場合はデータを保存せず、エラーメッセージを画面に表示

## Security

Djangoの標準機能を適切に利用し、基本的なセキュリティ対策を行っています。

- ORMを利用し、SQLインジェクションのリスクを低減
- Django Templateの自動エスケープ機能を利用したXSS対策
- POSTフォームでCSRFトークンを使用

## Testing

Djangoのテスト機能を使用し、
CRUD処理およびフォームバリデーションのテストを実装しています。

### 正常系テスト

- Create：Todoが正常に作成されることを確認
- Update：完了状態が正常に更新されることを確認
- Delete：Todoが正常に削除されることを確認

### 異常系テスト

- 不正な優先度の場合、フォームが無効になることを確認
- タイトルが未入力の場合、フォームが無効になることを確認
- タイトルと優先度の両方が不正な場合、それぞれにエラーが設定されることを確認
- 不正な入力ではTodoがデータベースに保存されないことを確認

### テスト実行

```bash
python manage.py test
```

現在、正常系・異常系を含む6件のテストを実装しています。