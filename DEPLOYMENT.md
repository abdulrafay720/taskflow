# TaskFlow - Deployment Guide

## 🚀 Deploying TaskFlow to Production

This guide covers deploying your TaskFlow application to various hosting platforms.

## 🔐 Pre-Deployment Checklist

Before deploying, ensure you:

- [ ] Set up environment variables
- [ ] Configure production database (PostgreSQL recommended)
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Set up static file serving
- [ ] Configure media file storage
- [ ] Set up email backend (for notifications)
- [ ] Add proper logging
- [ ] Review security settings
- [ ] Test locally with production settings

---

## 📝 Production Settings Configuration

### 1. Create Production Settings File

Create `taskflow/production_settings.py`:

```python
from .settings import *
import os

# Security
DEBUG = False
SECRET_KEY = os.environ.get('SECRET_KEY')
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': '5432',
    }
}

# Static Files
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATIC_URL = '/static/'

# Media Files
MEDIA_ROOT = BASE_DIR / 'media'
MEDIA_URL = '/media/'

# Security Settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# Email Configuration (example with Gmail)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_USER')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_PASSWORD')
```

### 2. Environment Variables

Create `.env` file (never commit this!):

```
SECRET_KEY=your-very-secret-key-here
DB_NAME=taskflow_db
DB_USER=taskflow_user
DB_PASSWORD=strong-password-here
DB_HOST=localhost
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
```

### 3. Install python-decouple

```bash
pip install python-decouple
```

Update settings to use environment variables:

```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
```

---

## 🌐 Deployment Options

## Option 1: Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Steps

1. **Install required packages**:
```bash
pip install gunicorn dj-database-url psycopg2-binary whitenoise
pip freeze > requirements.txt
```

2. **Create Procfile**:
```
web: gunicorn taskflow.wsgi
```

3. **Update settings.py**:
```python
import dj_database_url

# Whitenoise for static files
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')

# Database
DATABASES = {
    'default': dj_database_url.config(
        default='sqlite:///db.sqlite3'
    )
}

# Static files
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

4. **Create runtime.txt**:
```
python-3.11.0
```

5. **Deploy**:
```bash
heroku login
heroku create your-taskflow-app
heroku config:set SECRET_KEY=your-secret-key
heroku config:set DEBUG=False
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
heroku open
```

---

## Option 2: PythonAnywhere

### Steps

1. **Sign up** at https://www.pythonanywhere.com

2. **Upload your code**:
```bash
# From bash console
git clone https://github.com/yourusername/task-flow.git
cd task-flow
```

3. **Create virtual environment**:
```bash
mkvirtualenv --python=/usr/bin/python3.10 taskflow-env
pip install -r requirements.txt
```

4. **Set up web app**:
- Go to Web tab
- Add new web app
- Choose Manual Configuration
- Python 3.10
- Set Source code directory
- Set Virtualenv path

5. **Configure WSGI file**:
```python
import os
import sys

path = '/home/yourusername/task-flow'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'taskflow.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

6. **Set up static files**:
- URL: /static/
- Directory: /home/yourusername/task-flow/staticfiles/

7. **Run migrations**:
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic
```

8. **Reload web app** from Web tab

---

## Option 3: DigitalOcean App Platform

### Steps

1. **Push code to GitHub**

2. **Create App**:
- Go to DigitalOcean App Platform
- Create new app
- Connect to GitHub repo
- Select branch

3. **Configure build settings**:
```yaml
# .do/app.yaml
name: taskflow
services:
- name: web
  github:
    repo: yourusername/task-flow
    branch: main
  run_command: gunicorn taskflow.wsgi
  environment_slug: python
  envs:
  - key: SECRET_KEY
    scope: RUN_TIME
    value: ${SECRET_KEY}
  - key: DEBUG
    scope: RUN_TIME
    value: "False"
databases:
- name: taskflow-db
  engine: PG
```

4. **Deploy** and configure environment variables in dashboard

---

## Option 4: AWS Elastic Beanstalk

### Steps

1. **Install EB CLI**:
```bash
pip install awsebcli
```

2. **Initialize**:
```bash
eb init -p python-3.11 taskflow
```

3. **Create `.ebextensions/django.config`**:
```yaml
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: taskflow.wsgi:application
  aws:elasticbeanstalk:application:environment:
    DJANGO_SETTINGS_MODULE: taskflow.settings
```

4. **Deploy**:
```bash
eb create taskflow-env
eb setenv SECRET_KEY=your-secret-key
eb setenv DEBUG=False
eb deploy
eb open
```

---

## Option 5: Railway

### Steps

1. **Push to GitHub**

2. **Deploy on Railway**:
- Visit railway.app
- New Project from GitHub
- Select repository
- Add environment variables

3. **Configure start command**:
```
gunicorn taskflow.wsgi --bind 0.0.0.0:$PORT
```

4. **Add PostgreSQL** from Railway database services

---

## Option 6: Render

### Steps

1. **Create `render.yaml`**:
```yaml
services:
  - type: web
    name: taskflow
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "gunicorn taskflow.wsgi:application"
    envVars:
      - key: SECRET_KEY
        generateValue: true
      - key: DEBUG
        value: false
databases:
  - name: taskflow-db
    databaseName: taskflow
    user: taskflow
```

2. **Push to GitHub and connect to Render**

---

## 🗄️ Database Setup

### PostgreSQL (Recommended)

1. **Install psycopg2**:
```bash
pip install psycopg2-binary
```

2. **Update settings.py**:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'taskflow_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. **Create database**:
```sql
CREATE DATABASE taskflow_db;
CREATE USER your_username WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE taskflow_db TO your_username;
```

---

## 📁 Static Files Configuration

### Using WhiteNoise (Recommended)

1. **Install**:
```bash
pip install whitenoise
```

2. **Update settings.py**:
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Add this
    # ... other middleware
]

STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

3. **Collect static files**:
```bash
python manage.py collectstatic
```

### Using AWS S3

1. **Install boto3**:
```bash
pip install boto3 django-storages
```

2. **Update settings.py**:
```python
INSTALLED_APPS += ['storages']

AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID')
AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY')
AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
AWS_S3_REGION_NAME = 'us-east-1'
AWS_S3_CUSTOM_DOMAIN = f'{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com'

STATIC_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/static/'
STATICFILES_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'

MEDIA_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/media/'
DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
```

---

## 📧 Email Configuration

### Using Gmail

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_USER')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_PASSWORD')  # Use App Password
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

### Using SendGrid

```bash
pip install sendgrid
```

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.sendgrid.net'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'apikey'
EMAIL_HOST_PASSWORD = os.environ.get('SENDGRID_API_KEY')
```

---

## 🔒 Security Best Practices

### Essential Security Settings

```python
# settings.py for production

DEBUG = False

ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# HTTPS
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Security Headers
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Additional
CSRF_COOKIE_HTTPONLY = True
SESSION_COOKIE_HTTPONLY = True
```

---

## 📊 Monitoring & Logging

### Using Sentry

```bash
pip install sentry-sdk
```

```python
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

sentry_sdk.init(
    dsn=os.environ.get('SENTRY_DSN'),
    integrations=[DjangoIntegration()],
    traces_sample_rate=1.0,
)
```

### Basic Logging

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

---

## 🧪 Testing Before Deployment

```bash
# Run with production settings locally
python manage.py runserver --settings=taskflow.production_settings

# Check for issues
python manage.py check --deploy

# Test static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate
```

---

## 📋 Deployment Checklist

- [ ] Environment variables configured
- [ ] Secret key is secret and strong
- [ ] DEBUG = False
- [ ] ALLOWED_HOSTS set correctly
- [ ] Database configured (PostgreSQL)
- [ ] Static files collected and served
- [ ] Media files storage configured
- [ ] HTTPS enabled
- [ ] Security headers configured
- [ ] Email backend configured
- [ ] Logging set up
- [ ] Error monitoring (Sentry) installed
- [ ] Backup strategy in place
- [ ] Domain configured
- [ ] DNS records set
- [ ] SSL certificate installed
- [ ] Tested thoroughly

---

## 🎯 Post-Deployment

1. **Create superuser**:
```bash
python manage.py createsuperuser
```

2. **Test all features**:
- User registration
- Login/logout
- Project creation
- Task management
- File uploads
- Drag and drop

3. **Monitor**:
- Check error logs
- Monitor performance
- Watch database size
- Check email delivery

4. **Backup**:
- Set up automated database backups
- Backup media files
- Version control code

---

## 🔄 Updating After Deployment

```bash
# Pull latest code
git pull origin main

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Restart server
# (depends on hosting platform)
```

---

## 📞 Support Resources

- **Django Deployment**: https://docs.djangoproject.com/en/5.2/howto/deployment/
- **Heroku Django**: https://devcenter.heroku.com/articles/django-app-configuration
- **AWS EB**: https://docs.aws.amazon.com/elasticbeanstalk/
- **DigitalOcean**: https://www.digitalocean.com/community/tags/django

---

**Your TaskFlow app is ready for the world! 🚀**
