# Hudba – katalog hudebníků a písní

Django aplikace pro evidenci hudebníků a jejich písní (vazba 1:n).

## Spuštění

1. Vytvoření virtuálního prostředí: `python -m venv venv`
2. Aktivace: `venv\Scripts\activate` (Windows) nebo `source venv/bin/activate` (macOS/Linux)
3. Instalace: `pip install -r requirements.txt`
4. Migrace: `python manage.py migrate`
5. Spuštění: `python manage.py runserver`
6. Aplikace běží na `http://127.0.0.1:8000/`

Volitelně: `python manage.py createsuperuser` pro přístup do administrace na `/admin/`.