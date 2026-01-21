# TaskFlow - Visual User Guide

## 🖼️ Application Screens & Features

### 1. Login Page
**URL**: `http://127.0.0.1:8000/`

**Features**:
- Clean, modern login interface
- Gradient background (blue to purple)
- Username and password fields
- "Sign up" link for new users
- Auto-redirect if already logged in

**What to see**:
- White card on colorful gradient
- TaskFlow branding
- Easy-to-use form fields
- Clear call-to-action buttons

---

### 2. Sign Up Page
**URL**: `http://127.0.0.1:8000/signup/`

**Features**:
- User registration form
- Fields: Username, First Name, Last Name, Email, Password, Confirm Password
- Gradient background (purple to pink)
- Password validation
- Link back to login

**What to see**:
- All form fields styled with Tailwind
- Clear labels
- Validation messages for errors
- Professional purple theme

---

### 3. Dashboard
**URL**: `http://127.0.0.1:8000/dashboard/`

**Features**:
- Welcome message with username
- "Create New Project" button (prominent)
- Grid of project cards
- Each card shows:
  - Project name
  - Description
  - Owner/Member badge
  - Number of lists
  - Number of members
  - Creation date
  - "Open" and "Edit" buttons
- Empty state if no projects

**What to see**:
- Clean navigation bar at top
- Blue "Create New Project" button
- 3-column grid on desktop
- Hover effects on project cards
- Shadow and elevation effects

---

### 4. Create Project
**URL**: `http://127.0.0.1:8000/project/create/`

**Features**:
- Simple form with 2 fields:
  - Project Name (required)
  - Description (optional)
- Create and Cancel buttons
- Auto-creates default lists on save

**What to see**:
- Clean white card
- Large form fields
- Blue "Create Project" button
- Gray "Cancel" button

---

### 5. Project Board (Kanban View)
**URL**: `http://127.0.0.1:8000/project/<id>/`

**This is the main screen - Trello-like board!**

**Header Section**:
- Project name and description
- Buttons: "+ Add List", "+ Invite Member", "Edit"
- Member avatars (showing first 5)
- Member count

**Board Section**:
- Horizontal scrolling lists
- Each list shows:
  - List name
  - "+" button to add task
  - Delete icon (for admins)
  - Tasks displayed as cards
- Tasks show:
  - Title
  - Description preview
  - Priority badge (color-coded)
  - Assigned user avatar
  - Due date
  - Comment count icon
  - Attachment count icon
- "Add Task" button at bottom of each list

**What to see**:
- Beautiful gradient background (blue to indigo)
- White list containers
- Colorful task cards
- Drag handles (cursor changes on hover)
- Smooth shadows and hover effects
- Horizontal scroll for many lists

**Interactions**:
- Click task to view details
- Drag task to move between lists
- Hover over tasks for elevation effect
- Click "+" to add new tasks

---

### 6. Task Detail View
**URL**: `http://127.0.0.1:8000/task/<id>/`

**Header**:
- Gradient header (blue to purple)
- Task title
- List name and project name
- Edit and Delete buttons

**Task Information Section**:
- Assigned To: Shows user with avatar
- Priority: Colored badge
- Due Date: With overdue indicator if applicable

**Description Section**:
- Full task description in gray box

**Attachments Section**:
- File upload form
- List of all attachments with:
  - File icon
  - Filename (clickable to download)
  - Uploader name
  - Upload time
  - Delete button

**Comments Section**:
- Comment form (textarea)
- "Add Comment" button
- List of all comments with:
  - User avatar (colored circle with initials)
  - Username
  - Time ago
  - Comment content

**Footer**:
- Creation info: Creator and time
- "Back to Project" link

**What to see**:
- Rich detail page
- All task information at a glance
- Interactive comment section
- File management
- Beautiful spacing and typography

---

### 7. Create/Edit Task
**URL**: `http://127.0.0.1:8000/list/<id>/task/create/`
**URL**: `http://127.0.0.1:8000/task/<id>/edit/`

**Fields**:
- Title (text input)
- Description (textarea)
- Assigned To (dropdown of project members)
- Priority (dropdown: Low/Medium/High)
- Due Date (datetime picker)

**What to see**:
- All fields with Tailwind styling
- Clear labels
- Dropdown menus for selection
- Blue "Create Task" or "Save Changes" button
- Gray "Cancel" button

---

### 8. Invite Member
**URL**: `http://127.0.0.1:8000/project/<id>/invite/`

**Fields**:
- Username (text input)
- Role (dropdown: Admin/Member)

**Features**:
- Checks if user exists
- Prevents duplicate memberships
- Purple "Invite Member" button

**What to see**:
- Simple, focused form
- Clear instructions
- Error messages if user not found
- Success message on invite

---

### 9. Create List
**URL**: `http://127.0.0.1:8000/project/<id>/list/create/`

**Fields**:
- List Name (text input)

**Features**:
- Simple one-field form
- Auto-orders lists
- Green "Create List" button

**What to see**:
- Minimal, fast form
- Clear purpose
- Quick to use

---

### 10. Edit Project
**URL**: `http://127.0.0.1:8000/project/<id>/edit/`

**Fields**:
- Project Name
- Description

**What to see**:
- Pre-filled with current values
- Same style as create form
- Blue "Save Changes" button

---

### 11. Delete Project Confirmation
**URL**: `http://127.0.0.1:8000/project/<id>/delete/`

**Features**:
- Warning icon (triangle with exclamation)
- Red warning box with project details
- Clear warning about permanent deletion
- Red "Yes, Delete Project" button
- Gray "Cancel" button

**What to see**:
- Serious, cautionary design
- Red color scheme for danger
- Clear consequences explained
- Easy to cancel

---

## 🎨 Design Elements Throughout

### Navigation Bar
- Present on all authenticated pages
- White background with shadow
- TaskFlow logo (clickable to dashboard)
- "Dashboard" link
- "New Project" button (blue)
- Username display
- "Logout" link (red)

### Message Notifications
- Appear at top of page
- Color-coded:
  - Green: Success
  - Red: Error
  - Yellow: Warning
  - Blue: Info
- Auto-dismissible
- Clear, concise text

### Cards
- White background
- Rounded corners (rounded-lg)
- Shadow effects
- Hover elevation (translateY + bigger shadow)
- Smooth transitions (0.3s ease)

### Buttons
- Primary: Blue (#2563eb)
- Secondary: Gray
- Success: Green
- Danger: Red
- Special: Purple (for invites)
- Rounded corners
- Hover effects (darker shade)
- Clear text and icons

### Forms
- All fields have:
  - Clear labels
  - Border styling
  - Focus effects (blue ring)
  - Proper spacing
  - Validation messages
- Consistent sizing
- Good contrast

### Icons
- SVG icons throughout
- Consistent size (w-5 h-5 for most)
- Meaningful and clear
- Hover states

### Avatars
- Circular
- Colored backgrounds
- White text (initials)
- Consistent sizing

### Badges
- Priority badges (Low/Medium/High)
- Role badges (Owner/Admin/Member)
- Color-coded
- Rounded pill shape
- Clear text

---

## 🎯 User Flow Visualization

```
1. Landing (Login)
   ↓
2. Sign Up (if new user)
   ↓
3. Dashboard (see all projects)
   ↓
4. Create Project
   ↓
5. Project Board (Kanban view)
   ├─→ Add Lists
   ├─→ Invite Members
   ├─→ Create Tasks
   │   ↓
   │   Task Detail
   │   ├─→ Add Comments
   │   ├─→ Upload Files
   │   └─→ Edit/Delete
   ├─→ Drag & Drop Tasks
   └─→ Edit/Delete Project
```

---

## 📱 Responsive Design

### Mobile (< 640px)
- Single column layout
- Stack project cards vertically
- Hamburger menu (if implemented)
- Touch-friendly buttons (larger)
- Vertical scroll for lists
- Full-width cards

### Tablet (640px - 1024px)
- 2-column grid for projects
- Horizontal scroll for board
- Medium-sized cards
- Comfortable spacing

### Desktop (> 1024px)
- 3-column grid for projects
- Full board visibility
- Optimal spacing
- Hover effects work perfectly
- All features accessible

---

## 🎨 Color Palette Reference

### Primary Colors
- **Blue-600**: #2563eb (Primary buttons, links)
- **Blue-700**: #1d4ed8 (Hover states)
- **Blue-100**: #dbeafe (Light backgrounds)

### Secondary Colors
- **Purple-600**: #9333ea (Special actions)
- **Purple-700**: #7e22ce (Hover states)

### Status Colors
- **Green-600**: #16a34a (Success, Low priority)
- **Yellow-600**: #ca8a04 (Warning, Medium priority)
- **Red-600**: #dc2626 (Danger, High priority)

### Neutral Colors
- **Gray-50**: #f9fafb (Page backgrounds)
- **Gray-100**: #f3f4f6 (Card backgrounds)
- **Gray-900**: #111827 (Text)

### Gradients
- Login: `from-blue-500 to-purple-600`
- Signup: `from-purple-500 to-pink-600`
- Board: `from-blue-50 to-indigo-100`
- Task Header: `from-blue-600 to-purple-600`

---

## 🖱️ Interactive Elements

### Hover Effects
- **Cards**: Slight up movement + larger shadow
- **Buttons**: Darker background color
- **Links**: Color change
- **Task Cards**: Elevation effect

### Click Effects
- **Buttons**: Subtle press effect
- **Forms**: Focus ring appears
- **Dropdowns**: Expand smoothly

### Drag Effects
- **Dragging**: Card becomes semi-transparent (opacity: 0.5)
- **Drop Zone**: Background color changes, dashed border
- **Cursor**: Changes to 'move' on hover

---

## ✨ Animation Highlights

1. **Task Card Hover**: 0.3s ease transform and shadow
2. **Button Hover**: 0.2s color transition
3. **Drag and Drop**: Visual feedback during drag
4. **Page Transitions**: Smooth navigation
5. **Form Focus**: Blue ring animation

---

## 🎬 What to Demonstrate

### For Screenshots/Demo:
1. **Login page** - Show beautiful gradient
2. **Dashboard with projects** - Show 3+ projects
3. **Project board** - Show multiple lists with tasks
4. **Task being dragged** - Show drag state
5. **Task detail page** - Show comments and attachments
6. **Create task form** - Show form styling
7. **Mobile view** - Show responsiveness
8. **Member avatars** - Show collaboration

---

**The application is visually polished and ready to impress! 🎨✨**
