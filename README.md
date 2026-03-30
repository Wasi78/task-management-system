# ITG Task Manager

A Django task management system with dashboard, kanban board, projects, and team management — built from the ITG design.

## Setup

```bash
# 1. Create & activate virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env — set SECRET_KEY, database URL, OAuth credentials

# 4. Apply migrations
python manage.py migrate

# 5. Create a superuser
python manage.py createsuperuser

# 6. Collect static files (production)python manage.py migrate
python manage.py runserver
python manage.py collectstatic

# 7. Run development server
python manage.py runserver
```

## URLs

| URL | Description |
|-----|-------------|
| `/` | Dashboard (redirects to `/dashboard/`) |
| `/dashboard/` | Main dashboard — stats, charts, contributors |
| `/accounts/login/` | Login page (dark card) |
| `/accounts/register/` | Register page (Member / Founder) |
| `/accounts/logout/` | Logout |
| `/tasks/` | Kanban board — all tasks |
| `/tasks/create/` | Create new task |
| `/tasks/<id>/` | Task detail |
| `/tasks/projects/` | All projects |
| `/tasks/projects/create/` | New project |
| `/tasks/projects/<id>/` | Project kanban board |
| `/admin/` | Django admin panel |
| `/dashboard/api/productivity/` | JSON — productivity chart data |
| `/dashboard/api/workload/` | JSON — workload donut data |

## Project Structure

```
itg_taskmanager/
├── config/               # Project settings, URLs, WSGI/ASGI
├── accounts/             # CustomUser, login, register, OAuth
├── dashboard/            # Dashboard view, Chart.js API endpoints
├── tasks/                # Task & Project CRUD, kanban, time logging
├── templates/
│   ├── base.html         # Sidebar + topbar shell
│   ├── accounts/         # login.html, register.html
│   ├── dashboard/        # index.html
│   └── tasks/            # task_list, task_detail, project views
├── static/
│   ├── css/main.css      # Full light/dark theme
│   ├── css/auth.css      # Login & register page styles
│   ├── js/main.js        # Theme toggle, sidebar, alerts
│   ├── js/charts.js      # Chart.js — productivity + donut
│   └── js/kanban.js      # Drag-and-drop kanban
├── media/                # User uploads (avatars)
├── manage.py
└── requirements.txt
```

## Features

- **Authentication** — Email login, Member/Founder registration, Google/Facebook/Apple OAuth (via django-allauth)
- **Dashboard** — Stats cards, productivity line chart, workload donut, top contributors table
- **Kanban Board** — Drag-and-drop between To Do / In Progress / In Review / Done
- **Tasks** — Create, edit, delete, assign, set priority & due date
- **Projects** — Create projects, assign members, track progress
- **Time Logging** — Log hours per task
- **Comments** — Per-task comment threads
- **Light / Dark Mode** — Persisted via localStorage
- **Responsive** — Works on tablet and mobile

## OAuth Setup (optional)

In your `.env`:
```
GOOGLE_CLIENT_ID=...
GOOGLE_CLIENT_SECRET=...
FACEBOOK_APP_ID=...
FACEBOOK_APP_SECRET=...
```

Then in Django admin → Social Applications, add your providers.
