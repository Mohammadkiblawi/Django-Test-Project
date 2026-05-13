
# Django Test Project

A small django project (blog app) typically serves as a hands-on introduction to the framework by guiding users through the creation of a functional web application from scratch.





## Features

- Django MVT Architect 
- solving runtime errors ( rendering issues, searching for the errors types)
- adding roles Superuser, user 
- configuration for the settings.py (registering apps, login-url, npm)
- migrating and creating tables for blog posts
- installing django-tailwind css to use it with django-html templates
- adding sign in with google (Oauth) using django-allauth and google auth platfrom

## 🚀 Setup Instructions

Follow these steps to get the project running locally.

### 1. Environment Setup
Clone the repository and create a virtual environment:
```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```
### 2. Install Dependencies
```bash
pip install -r requirements.txt
python manage.py tailwind install
```
### 3. Environment Variables
Create a .env file in the root directory (where manage.py lives) and add the following:
```
SECRET_KEY=your_secret_key_here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
GOOGLE_CLIENT_ID=your_id
GOOGLE_CLIENT_SECRET=your_secret
```
###  4. Database Migrations
``` python manage.py migrate ```

###  5. Database Migrations
``` python manage.py createsuperuser ```
 
### 6. Running the Project
You need two Terminals running simultaneously

**Terminal 1 Django Server**
``` python manage.py runserver ```

**Terminal 2 Tailwind Watcher**
``` python manage.py tailwind start ```
