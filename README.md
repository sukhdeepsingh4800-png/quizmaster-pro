# QuizMaster Pro — Premium Django Quiz Platform

## Features
- Premium responsive landing page
- Authentication
- Dashboard analytics and chart
- Categories/search
- Timed quiz with question palette
- Results and answer review
- Quiz history
- Leaderboard
- Profile statistics
- PDF certificate
- Jazzmin admin
- WhiteNoise + PostgreSQL/SQLite support
- Render deployment config

## Windows
```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Admin:
```powershell
python manage.py createsuperuser
```

## Render
Build: `./build.sh`
Start: `python -m gunicorn online_quiz.wsgi:application`
