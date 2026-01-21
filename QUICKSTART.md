# TaskFlow - Quick Start Guide

## 🚀 Get Started in 3 Minutes!

### Step 1: Create a Superuser (Admin)
```bash
python manage.py createsuperuser
```
Enter your desired username, email, and password when prompted.

### Step 2: Start the Server
```bash
python manage.py runserver
```

### Step 3: Access the Application
- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📝 First-Time User Flow

### Creating Your First Project

1. **Sign Up**
   - Go to http://127.0.0.1:8000/
   - Click "Sign up" 
   - Fill in your details
   - You'll be automatically logged in

2. **Create a Project**
   - Click "Create New Project" button
   - Enter project name (e.g., "Website Redesign")
   - Add a description (optional)
   - Click "Create Project"

3. **Your Board is Ready!**
   - Default lists are created: "To Do", "In Progress", "Done"
   - Start adding tasks immediately

### Creating Tasks

1. Click the "+" icon on any list
2. Fill in task details:
   - Title (required)
   - Description
   - Assign to a member
   - Set priority (Low/Medium/High)
   - Set due date
3. Click "Create Task"

### Drag and Drop

- Simply click and hold any task card
- Drag it to another list
- Release to drop
- Changes are saved automatically!

### Inviting Team Members

1. Click "Invite Member" button
2. Enter the username of an existing user
3. Select their role (Admin or Member)
4. Click "Invite Member"

**Note**: The user must already have an account. Create multiple accounts to test collaboration features.

## 🎯 Key Features to Try

### Task Details
- Click on any task to open its detail view
- Add comments
- Upload attachments
- Edit task information
- View task history

### Project Management
- Edit project details
- Manage team members
- Create custom lists
- Organize your workflow

### User Roles

**Owner** (Project Creator)
- Full control
- Can delete the project
- Can manage all settings

**Admin**
- Edit project settings
- Invite/remove members
- Create/delete lists
- Full task management

**Member**
- Create and edit tasks
- Add comments and attachments
- View all project content

## 💡 Pro Tips

1. **Use Priority Wisely**: High priority tasks appear in red, helping you focus on what matters.

2. **Set Due Dates**: Tasks with due dates show the date in the card. Overdue tasks are highlighted.

3. **Visual Organization**: Use different lists for workflow stages (To Do → In Progress → Review → Done)

4. **Comments for Collaboration**: Use the comment feature to discuss tasks with team members.

5. **Attachments**: Upload relevant files directly to tasks for easy access.

## 🧪 Testing the Application

### Create Demo Data

1. **Create 2-3 user accounts**:
   ```
   User 1: alice (Owner)
   User 2: bob (Admin)
   User 3: charlie (Member)
   ```

2. **As alice**:
   - Create project "Product Launch"
   - Create lists: "Backlog", "Sprint", "Testing", "Live"
   - Add 5-10 tasks with different priorities

3. **Invite bob and charlie** to the project

4. **Test collaboration**:
   - Log in as bob, add comments to tasks
   - Log in as charlie, create new tasks
   - Drag tasks between lists as different users

## 🐛 Common Issues & Solutions

### "Static files not loading"
The application uses Tailwind CSS via CDN, so no local static files are needed for CSS.

### "Can't invite a user"
Make sure the user account exists. Create the user account first via signup.

### "Permission denied"
Check that you're logged in and have the appropriate role for the action.

### "Drag and drop not working"
Make sure JavaScript is enabled in your browser.

## 📱 Mobile Testing

The application is fully responsive. Test it on:
- Desktop browsers (Chrome, Firefox, Edge)
- Mobile browsers (iOS Safari, Android Chrome)
- Tablet devices

## 🎨 Customization Ideas

### Easy Customizations:

1. **Change Main Color**: Find and replace `blue-600` with `purple-600` in templates
2. **Add More Default Lists**: Edit `create_project` view in `views.py`
3. **Change Default Priority**: Modify `Task` model in `models.py`

## 📊 Sample Project Ideas

Try creating projects for:
- **Software Development**: Backlog, To Do, In Progress, Code Review, Done
- **Content Creation**: Ideas, Writing, Editing, Publishing
- **Event Planning**: Ideas, Planning, Execution, Follow-up
- **Personal Tasks**: Today, This Week, This Month, Someday

## 🔒 Security Notes

**For Development Only:**
- The secret key is visible in settings.py
- DEBUG is set to True
- No email verification

**For Production:**
- Change the SECRET_KEY
- Set DEBUG = False
- Use environment variables
- Add email verification
- Use a production database (PostgreSQL)
- Set up proper media file handling

## 📚 Next Steps

1. Explore all features
2. Create multiple projects
3. Test collaboration with friends
4. Customize the design
5. Add new features you need

## 🎉 You're All Set!

Open http://127.0.0.1:8000/ and start organizing your tasks!

**Happy Task Managing! 🚀**
