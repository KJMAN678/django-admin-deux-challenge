```sh
$ uv sync

$ uv run django-admin startproject config .

$ uv run python manage.py makemigrations
$ uv run python manage.py migrate

$ touch .envrc
$ cp .envrc.example .envrc
$ direnv allow
$ uv run manage.py createsuperuser --noinput

$ uv run python manage.py runserver

# app 追加
$ mkdir book
$ uv run django-admin startapp book book

# ruff によるフォーマッターの実行
$ uv run ruff format
# ruff によるリンターの実行
$ uv run ruff check --fix

# mypy による型ヒントチェック
$ uv run mypy .
```

http://127.0.0.1:8000/
http://127.0.0.1:8000/admin/
http://127.0.0.1:8000/djadmin/

