# python-project-example

Cấu trúc Django được tái tổ chức theo kiểu dự án lớn hơn:

- `manage.py`
- `config/` - package cấu hình Django
  - `settings/` - cấu hình base, development, production
  - `urls.py`, `asgi.py`, `wsgi.py`
- `apps/` - nơi chứa các app Django
  - `api/` - app API mẫu

## Chạy dự án

1. Tạo virtualenv và kích hoạt.
2. Cài đặt các thư viện từ `requirements.txt`.
3. Chạy `python manage.py migrate`.
4. Chạy `python manage.py runserver`.
