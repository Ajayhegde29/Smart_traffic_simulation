# Eco Lifestyle Tracker (Django + MySQL)

Implements the project synopsis: **Eco Lifestyle Tracker** with modules:
- User registration & login
- Carbon footprint calculator + reports
- Daily eco challenges (gamified)
- Green score + badges
- Tips
- Admin module to manage challenges, tips, badges, and view users
- Modern dashboard UI (Bootstrap 5 + Chart.js)

## 1) Prerequisites
- Python 3.10+
- MySQL 8+
- Windows / Linux

## 2) Create MySQL database
```sql
CREATE DATABASE eco_tracker CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 3) Setup (Windows PowerShell)
```powershell
cd eco_lifestyle_tracker
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

copy .env.example .env
# Edit .env with your MySQL credentials

python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## 4) Roles
- Normal users: Register/Login and use tracker, calculator, challenges, tips.
- Admin: Create superuser and login to **Admin Dashboard**: http://127.0.0.1:8000/adminpanel/

## 5) Carbon Footprint Calculation (Approximate)
This app calculates a simplified CO2 value based on:
- Transport km + mode factor
- Electricity units factor
- Waste level factor
- Food type factor (veg/non-veg)

**Green score rules**
- Completing a challenge adds its points.
- Submitting a carbon log awards eco-points based on how low your CO2 is:
  `eco_points = max(0, int(100 - co2_value))` (capped 0..100)

> You can adjust factors in: `carbon/utils.py`

## 6) Student tasks (for project evaluation)
- Add more challenge categories and schedules
- Improve calculator inputs and add per-city emission factors
- Add leaderboard and reward redemption
- Export reports to PDF
- Deploy to VPS with Nginx + Gunicorn

---

Made for academic projects (150 marks level).
