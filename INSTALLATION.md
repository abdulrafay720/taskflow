# TaskFlow - Installation & Troubleshooting Guide

## 🚀 Complete Installation Guide

### System Requirements
- **Python**: 3.8 or higher
- **pip**: Latest version recommended
- **Browser**: Chrome, Firefox, Safari, or Edge (latest versions)
- **Operating System**: Windows, macOS, or Linux

### Step-by-Step Installation

#### 1. Verify Python Installation
```bash
python --version
```
Should show Python 3.8 or higher.

If not installed, download from: https://www.python.org/downloads/

#### 2. Navigate to Project Directory
```bash
cd c:\Users\rafay\Documents\GitHub\task-flow
```

#### 3. Install Django (if not already installed)
```bash
python -m pip install django
```

#### 4. Verify Installation
```bash
python -m pip list
```
Should show Django 5.2.10 or similar.

#### 5. Run Database Migrations
```bash
python manage.py migrate
```

Expected output:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, tasks
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
  Applying tasks.0001_initial... OK
```

#### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

You'll be prompted for:
- **Username**: (e.g., admin)
- **Email**: (optional, can press Enter to skip)
- **Password**: (type carefully, won't be visible)
- **Password confirmation**: (retype password)

Example:
```
Username: admin
Email address: admin@example.com
Password: ********
Password (again): ********
Superuser created successfully.
```

#### 7. Start Development Server
```bash
python manage.py runserver
```

Expected output:
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
January 21, 2026 - 16:34:13
Django version 5.2.10, using settings 'taskflow.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

#### 8. Access the Application
Open your browser and navigate to:
- **Main App**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## 🔧 Common Issues & Solutions

### Issue 1: "django-admin not recognized"
**Symptom**: Command not found error

**Solution**:
```bash
# Use Python module syntax instead
python -m django startproject projectname
```

### Issue 2: "No module named 'django'"
**Symptom**: ImportError when running commands

**Solution**:
```bash
# Install Django
python -m pip install django

# Verify installation
python -m pip show django
```

### Issue 3: "Port already in use"
**Symptom**: Error starting server - address already in use

**Solution**:
```bash
# Use a different port
python manage.py runserver 8080

# Or kill the process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

### Issue 4: Migration Errors
**Symptom**: Database migration fails

**Solution**:
```bash
# Delete database and start fresh
# 1. Stop the server (Ctrl+C)
# 2. Delete db.sqlite3 file
# 3. Delete migration files (keep __init__.py)
# 4. Recreate migrations
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### Issue 5: Static Files Not Loading
**Symptom**: Page looks unstyled

**Solution**:
This app uses Tailwind CSS via CDN, so no local static files needed.
Check your internet connection. The CDN link is:
```html
<script src="https://cdn.tailwindcss.com"></script>
```

If offline, download Tailwind CSS locally or use another method.

### Issue 6: "CSRF verification failed"
**Symptom**: Form submission fails with CSRF error

**Solution**:
```python
# Make sure templates have {% csrf_token %}
# Already included in all forms in this project
```

### Issue 7: Login Redirects Don't Work
**Symptom**: After login, you're not redirected

**Solution**:
Check settings.py has:
```python
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'login'
```
(Already configured in this project)

### Issue 8: Can't Upload Files
**Symptom**: File upload fails or files not found

**Solution**:
```bash
# 1. Ensure media directory exists
mkdir media

# 2. Check settings.py has:
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 3. Restart server
```

### Issue 9: Database Locked Error
**Symptom**: "database is locked" error

**Solution**:
```bash
# SQLite doesn't handle concurrent writes well
# 1. Close all connections to database
# 2. Restart server
# 3. For production, use PostgreSQL instead
```

### Issue 10: Permission Denied Errors
**Symptom**: Can't perform actions even when logged in

**Solution**:
- Make sure you're logged in as the right user
- Check user has proper role (Admin/Member)
- Verify project membership
- Check if user is project owner (for delete operations)

---

## 🐛 Debugging Tips

### Check Errors in Terminal
When server is running, errors appear in the terminal. Look for:
- Tracebacks (shows exact error location)
- HTTP status codes (404, 500, etc.)
- Database query errors

### Use Django Debug Toolbar (Optional)
```bash
pip install django-debug-toolbar
```
Add to settings.py INSTALLED_APPS and middleware.

### Enable Detailed Error Pages
In settings.py:
```python
DEBUG = True  # Already set for development
```
Shows detailed error pages with traceback.

### Check Database Content
```bash
python manage.py dbshell
.tables
.schema tasks_project
SELECT * FROM tasks_project;
.exit
```

### Use Django Shell
```bash
python manage.py shell
```
```python
from tasks.models import Project, Task
projects = Project.objects.all()
print(projects)
```

---

## 📋 Pre-Launch Checklist

Before first use:
- [ ] Python 3.8+ installed
- [ ] Django installed
- [ ] Migrations applied
- [ ] Superuser created
- [ ] Server starts without errors
- [ ] Can access login page
- [ ] Can access admin panel
- [ ] Internet connection (for Tailwind CDN)

---

## 🔄 Resetting the Database

If you want to start fresh:

### Windows:
```bash
# 1. Stop server (Ctrl+C)
# 2. Delete database
del db.sqlite3

# 3. Delete migration files (keep __init__.py)
cd tasks\migrations
del 0*.py
cd ..\..

# 4. Recreate everything
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### macOS/Linux:
```bash
# 1. Stop server (Ctrl+C)
# 2. Delete database
rm db.sqlite3

# 3. Delete migration files
rm tasks/migrations/0*.py

# 4. Recreate everything
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## 🌐 Testing in Different Browsers

### Chrome/Edge
- Open DevTools (F12)
- Check Console for JavaScript errors
- Use Network tab to debug AJAX

### Firefox
- Open Developer Tools (F12)
- Check Console
- Use Network Monitor

### Safari
- Enable Developer Menu
- Open Web Inspector
- Check Console

### Mobile Testing
- Chrome DevTools: Toggle device toolbar (Ctrl+Shift+M)
- Or use actual mobile device on same network:
  ```bash
  python manage.py runserver 0.0.0.0:8000
  # Access via: http://<your-ip>:8000
  ```

---

## 🔐 Security Checklist

For development:
- [x] DEBUG = True (okay for development)
- [x] Secret key visible (okay for development)
- [x] SQLite database (okay for development)

For production (when deploying):
- [ ] Set DEBUG = False
- [ ] Use environment variables for SECRET_KEY
- [ ] Use PostgreSQL or MySQL
- [ ] Set ALLOWED_HOSTS properly
- [ ] Use HTTPS
- [ ] Configure email backend
- [ ] Set up logging
- [ ] Use production-grade server (Gunicorn + Nginx)

---

## 📦 Installing on Different Systems

### Windows
```bash
# All commands work as shown above
python manage.py runserver
```

### macOS
```bash
# May need to use python3
python3 --version
python3 -m pip install django
python3 manage.py runserver
```

### Linux (Ubuntu/Debian)
```bash
# Install Python and pip
sudo apt update
sudo apt install python3 python3-pip

# Install Django
pip3 install django

# Run migrations
python3 manage.py migrate

# Create superuser
python3 manage.py createsuperuser

# Start server
python3 manage.py runserver
```

---

## 🚀 Advanced: Running in Production

### Use Gunicorn (UNIX only)
```bash
pip install gunicorn
gunicorn taskflow.wsgi:application --bind 0.0.0.0:8000
```

### Use Waitress (Windows-compatible)
```bash
pip install waitress
waitress-serve --listen=*:8000 taskflow.wsgi:application
```

### Configure Static Files
```bash
# In settings.py, add:
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Collect static files
python manage.py collectstatic
```

### Use PostgreSQL
```bash
pip install psycopg2

# Update settings.py DATABASES
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'taskflow_db',
        'USER': 'youruser',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## 📞 Getting Help

### Resources
1. **Django Documentation**: https://docs.djangoproject.com/
2. **Tailwind CSS Docs**: https://tailwindcss.com/docs
3. **Python Docs**: https://docs.python.org/3/
4. **Stack Overflow**: Tag [django]

### Check Project Files
- **README.md**: Full overview
- **QUICKSTART.md**: Getting started guide
- **FEATURES.md**: Feature checklist
- **VISUAL_GUIDE.md**: UI/UX guide
- **Code Comments**: Throughout the codebase

### Common Questions

**Q: Can I use a different database?**
A: Yes, Django supports PostgreSQL, MySQL, MariaDB, Oracle, and more.

**Q: How do I deploy this?**
A: Follow Django deployment docs for your platform (Heroku, AWS, etc.)

**Q: Can I customize the design?**
A: Yes! Edit templates and change Tailwind classes.

**Q: Is this production-ready?**
A: With proper configuration (see Security Checklist), yes!

---

## ✅ Verification Steps

After installation, verify:

1. **Server Starts**: No errors when running `python manage.py runserver`
2. **Login Page Loads**: Visit http://127.0.0.1:8000/
3. **Can Sign Up**: Create a new account
4. **Dashboard Works**: See empty project list
5. **Can Create Project**: Add a new project
6. **Board View Works**: See the Kanban board
7. **Can Create Task**: Add tasks to lists
8. **Drag & Drop Works**: Move tasks between lists
9. **Admin Panel**: Login at /admin/ with superuser
10. **No Console Errors**: Check browser DevTools

---

## 🎉 Success Indicators

You're all set when:
- ✅ Server runs without errors
- ✅ Can create and login with user account
- ✅ Can create projects
- ✅ Can add tasks and move them
- ✅ All pages look styled (Tailwind loaded)
- ✅ Forms submit successfully
- ✅ File uploads work
- ✅ Comments save properly

---

**If you encounter any issues not covered here, check the error message carefully and search the Django documentation. Most errors are self-explanatory! 🔍**

**Happy coding! 🚀**
