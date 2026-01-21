# TaskFlow - Mini Trello-like Task Management Application

TaskFlow is a comprehensive web-based task management application inspired by Trello. It allows users to create projects, manage tasks, and collaborate with team members efficiently.

## Features

### ✨ Core Features

- **User Authentication**
  - User registration (sign up)
  - User login/logout
  - Secure password management

- **Project Management**
  - Create, edit, and delete projects/boards
  - Invite team members via username
  - Role-based permissions (Admin/Member)
  - Project ownership system

- **Task Organization**
  - Create multiple lists within projects (To Do, In Progress, Done, etc.)
  - Add, edit, and delete tasks
  - Drag-and-drop tasks between lists (real-time updates)
  - Visual Kanban-style board layout

- **Task Details**
  - Assign tasks to project members
  - Set due dates and track overdue tasks
  - Priority levels (Low, Medium, High)
  - Rich task descriptions
  - File attachments
  - Comment threads

- **Beautiful UI/UX**
  - Modern, responsive design with Tailwind CSS
  - Smooth transitions and hover effects
  - Mobile-friendly interface
  - Gradient backgrounds and professional styling

## Technologies Used

- **Backend**: Django 5.2
- **Frontend**: HTML, CSS, Tailwind CSS
- **Database**: SQLite
- **JavaScript**: Vanilla JS for drag-and-drop functionality
- **Authentication**: Django built-in authentication system

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone the repository** (if not already done)
   ```bash
   cd c:\Users\rafay\Documents\GitHub\task-flow
   ```

2. **Install Django** (already done if you followed the setup)
   ```bash
   python -m pip install django
   ```

3. **Run migrations** (already completed)
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create an admin account.

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Open your browser and navigate to: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Usage Guide

### Getting Started

1. **Sign Up**: Create a new account at the signup page
2. **Login**: Sign in with your credentials
3. **Create a Project**: Click "Create New Project" from the dashboard
4. **Add Lists**: Create lists like "To Do", "In Progress", "Done"
5. **Create Tasks**: Add tasks to your lists
6. **Collaborate**: Invite team members to your project
7. **Manage Tasks**: Drag and drop tasks, set priorities, add comments

### User Roles

- **Owner**: Full control over the project, can delete projects
- **Admin**: Can edit project, manage members, create/delete lists
- **Member**: Can create and edit tasks, add comments

### Drag and Drop

- Click and hold any task card
- Drag it to another list
- Release to drop and automatically save the change

## Project Structure

```
task-flow/
├── manage.py
├── db.sqlite3
├── taskflow/              # Main project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tasks/                 # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── forms.py           # Form definitions
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   └── templates/         # HTML templates
│       └── tasks/
│           ├── base.html
│           ├── dashboard.html
│           ├── login.html
│           ├── signup.html
│           ├── project_detail.html
│           ├── task_detail.html
│           └── ...
├── static/                # Static files (CSS, JS, images)
└── media/                 # User uploads (attachments)
```

## Database Models

- **Project**: Project/board container
- **ProjectMember**: User membership in projects with roles
- **TaskList**: Lists within projects (columns)
- **Task**: Individual task items
- **TaskComment**: Comments on tasks
- **TaskAttachment**: File attachments for tasks

## API Endpoints

### Authentication
- `/` - Login page
- `/signup/` - User registration
- `/logout/` - Logout

### Dashboard & Projects
- `/dashboard/` - User dashboard
- `/project/create/` - Create new project
- `/project/<id>/` - View project board
- `/project/<id>/edit/` - Edit project
- `/project/<id>/delete/` - Delete project

### Members
- `/project/<id>/invite/` - Invite member
- `/project/<id>/member/<id>/remove/` - Remove member

### Lists
- `/project/<id>/list/create/` - Create list
- `/list/<id>/delete/` - Delete list

### Tasks
- `/list/<id>/task/create/` - Create task
- `/task/<id>/` - View task details
- `/task/<id>/edit/` - Edit task
- `/task/<id>/delete/` - Delete task
- `/task/move/` - AJAX endpoint for drag-and-drop

### Attachments
- `/task/<id>/upload/` - Upload attachment
- `/attachment/<id>/delete/` - Delete attachment

## Features Breakdown

### Implemented ✅

- [x] User authentication (signup, login, logout)
- [x] Project CRUD operations
- [x] Member invitation system
- [x] Role-based permissions
- [x] Task lists management
- [x] Task CRUD operations
- [x] Drag-and-drop functionality
- [x] Task assignments
- [x] Due dates with overdue tracking
- [x] Priority levels
- [x] Task descriptions
- [x] File attachments
- [x] Comment system
- [x] Responsive Tailwind CSS design
- [x] Smooth animations and transitions

### Future Enhancements (Optional)

- [ ] Email notifications
- [ ] Task labels/tags
- [ ] Search functionality
- [ ] Task filtering and sorting
- [ ] Activity timeline
- [ ] User profiles
- [ ] Project templates
- [ ] Export functionality

## Customization

### Changing Colors

The application uses Tailwind CSS. You can customize colors by modifying the class names in templates:
- `bg-blue-600` → Change blue to your preferred color
- `text-purple-600` → Modify text colors
- `hover:bg-green-700` → Adjust hover states

### Adding New Features

1. Update models in `tasks/models.py`
2. Create migrations: `python manage.py makemigrations`
3. Apply migrations: `python manage.py migrate`
4. Add views in `tasks/views.py`
5. Update URLs in `tasks/urls.py`
6. Create templates in `tasks/templates/tasks/`

## Troubleshooting

### Common Issues

**Issue**: Static files not loading
- **Solution**: Run `python manage.py collectstatic` (for production)

**Issue**: Database errors
- **Solution**: Delete `db.sqlite3` and run migrations again

**Issue**: Permission denied errors
- **Solution**: Check user roles and project membership

## Contributing

This is a learning project. Feel free to:
- Add new features
- Improve the UI/UX
- Fix bugs
- Optimize performance

## License

This project is open-source and available for educational purposes.

## Credits

- **Framework**: Django
- **CSS**: Tailwind CSS
- **Inspiration**: Trello
- **Developer**: Created as a full-stack web development learning project

## Support

For questions or issues:
1. Check the Django documentation: https://docs.djangoproject.com/
2. Review the Tailwind CSS docs: https://tailwindcss.com/docs
3. Examine the code comments in the project files

---

**Enjoy using TaskFlow! 🚀**
