# JobNexa – Job Portal Application

**Connecting Talent with Opportunity**

JobNexa is a web-based job portal application developed using Python and Django. It connects job seekers with employers by providing a platform to post job openings, explore opportunities, and manage job applications.

The application provides separate functionalities for administrators and job seekers, making the recruitment process easier and more organized.

## Key Features

### Admin Module
- Admin login and authentication
- Add new job opportunities
- View and manage job listings
- Update and delete job postings
- View job applicants
- Manage application statuses

### Job Seeker Module
- User registration and login
- Browse available job opportunities
- View detailed job descriptions
- Apply for jobs
- Save and remove bookmarked jobs
- View submitted job applications

### General Features
- User-friendly interface
- Separate access for administrators and job seekers
- Database management using SQLite

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML5 | Page structure |
| CSS3 | Styling and layout |
| SQLite | Database management |
| JavaScript | Frontend interactivity |
| Git & GitHub | Version control and project hosting |
| VS Code | Development environment |

## Project Structure

```text
JobNexa/
│
├── JobNexa/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── JobNexa_App/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── README.md
└── manage.py
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/Synabegum/JobNexa.git
```

### 2. Navigate to the project directory

```bash
cd JobNexa
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

### 5. Install Django

```bash
pip install Django==5.2.19
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

## Author

**Dudekula Syna Begum**

- GitHub: [Synabegum](https://github.com/Synabegum)
- Project: [JobNexa](https://github.com/Synabegum/JobNexa)

---

*Thank you for visiting JobNexa!*