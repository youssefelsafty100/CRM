# Django CRM

[![tests](https://github.com/youssef-elsafty/CRM/actions/workflows/tests.yml/badge.svg)](https://github.com/youssef-elsafty/CRM/actions/workflows/tests.yml)

A small customer relationship management app built with Django. Staff register, log in, and manage client records from one dashboard.

**Live demo:** https://youssef-django-crm.vercel.app (user `demo`, password `demo-crm-2026`). The clients are fake and the data resets every 30 minutes.

![Client dashboard with demo data](docs/dashboard.png)

## Features

- Registration, login and logout using Django's auth system
- New accounts wait for admin approval: in `/admin/`, open Users, select the account and choose "Approve selected accounts"
- Create, view, update and delete client records (login required)
- Client categories (many-to-many)
- Search by first name or record ID
- Bootstrap interface with crispy forms

## Run it locally

```bash
git clone https://github.com/youssef-elsafty/CRM.git
cd CRM
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

export DEBUG=True             # Windows PowerShell: $env:DEBUG="True"
cd crm
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/. Add categories from `/admin/` before creating the first client.

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| `DJANGO_SECRET_KEY` | Required when `DEBUG` is off | none |
| `DEBUG` | Development mode | `False` |
| `ALLOWED_HOSTS` | Comma separated host names | `localhost,127.0.0.1` |
| `DEMO_MODE` | Public demo with fake data that resets itself. Do not use it for real data | `False` |

## Tests

```bash
cd crm
python manage.py test
```

## Author

**Youssef Elsafty**: [LinkedIn](https://www.linkedin.com/in/youssef-elsafty) · [GitHub](https://github.com/youssef-elsafty)
