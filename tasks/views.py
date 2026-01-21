from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse, HttpResponseForbidden
from django.db.models import Q
from django.utils import timezone
from .models import Project, ProjectMember, TaskList, Task, TaskComment, TaskAttachment
from .forms import (
    SignUpForm, ProjectForm, TaskListForm, TaskForm, 
    TaskCommentForm, InviteMemberForm
)
import json


# Authentication Views
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = SignUpForm()
    
    return render(request, 'tasks/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'tasks/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# Dashboard View
@login_required
def dashboard_view(request):
    # Get all projects where user is owner or member
    owned_projects = Project.objects.filter(owner=request.user)
    member_projects = Project.objects.filter(members__user=request.user)
    all_projects = (owned_projects | member_projects).distinct()
    
    context = {
        'projects': all_projects,
    }
    return render(request, 'tasks/dashboard.html', context)


# Project Views
@login_required
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            
            # Add owner as admin member
            ProjectMember.objects.create(
                project=project,
                user=request.user,
                role='admin'
            )
            
            # Create default lists
            TaskList.objects.create(project=project, name='To Do', order=1)
            TaskList.objects.create(project=project, name='In Progress', order=2)
            TaskList.objects.create(project=project, name='Done', order=3)
            
            messages.success(request, f'Project "{project.name}" created successfully!')
            return redirect('project_detail', project_id=project.id)
    else:
        form = ProjectForm()
    
    return render(request, 'tasks/create_project.html', {'form': form})


@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Check if user has access
    is_owner = project.owner == request.user
    is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
    
    if not (is_owner or is_member):
        messages.error(request, 'You do not have access to this project.')
        return redirect('dashboard')
    
    lists = project.lists.prefetch_related('tasks__assigned_to', 'tasks__comments')
    members = project.members.select_related('user')
    
    # Get user's role
    user_role = 'admin' if is_owner else ProjectMember.objects.get(project=project, user=request.user).role
    
    context = {
        'project': project,
        'lists': lists,
        'members': members,
        'user_role': user_role,
        'is_owner': is_owner,
    }
    return render(request, 'tasks/project_detail.html', context)


@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Check if user is owner or admin
    is_owner = project.owner == request.user
    is_admin = ProjectMember.objects.filter(project=project, user=request.user, role='admin').exists()
    
    if not (is_owner or is_admin):
        return HttpResponseForbidden("You don't have permission to edit this project.")
    
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Project updated successfully!')
            return redirect('project_detail', project_id=project.id)
    else:
        form = ProjectForm(instance=project)
    
    return render(request, 'tasks/edit_project.html', {'form': form, 'project': project})


@login_required
def delete_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Only owner can delete
    if project.owner != request.user:
        return HttpResponseForbidden("Only the project owner can delete the project.")
    
    if request.method == 'POST':
        project_name = project.name
        project.delete()
        messages.success(request, f'Project "{project_name}" deleted successfully!')
        return redirect('dashboard')
    
    return render(request, 'tasks/delete_project.html', {'project': project})


# Member Management
@login_required
def invite_member(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Check if user is owner or admin
    is_owner = project.owner == request.user
    is_admin = ProjectMember.objects.filter(project=project, user=request.user, role='admin').exists()
    
    if not (is_owner or is_admin):
        return HttpResponseForbidden("You don't have permission to invite members.")
    
    if request.method == 'POST':
        form = InviteMemberForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            role = form.cleaned_data['role']
            
            try:
                user = User.objects.get(username=username)
                
                # Check if already a member
                if ProjectMember.objects.filter(project=project, user=user).exists():
                    messages.warning(request, f'{username} is already a member of this project.')
                else:
                    ProjectMember.objects.create(project=project, user=user, role=role)
                    messages.success(request, f'{username} has been added to the project as {role}.')
                
                return redirect('project_detail', project_id=project.id)
            except User.DoesNotExist:
                messages.error(request, f'User "{username}" does not exist.')
    else:
        form = InviteMemberForm()
    
    return render(request, 'tasks/invite_member.html', {'form': form, 'project': project})


@login_required
def remove_member(request, project_id, member_id):
    project = get_object_or_404(Project, id=project_id)
    member = get_object_or_404(ProjectMember, id=member_id, project=project)
    
    # Check if user is owner or admin
    is_owner = project.owner == request.user
    is_admin = ProjectMember.objects.filter(project=project, user=request.user, role='admin').exists()
    
    if not (is_owner or is_admin):
        return HttpResponseForbidden("You don't have permission to remove members.")
    
    # Can't remove owner
    if member.user == project.owner:
        messages.error(request, "Cannot remove the project owner.")
        return redirect('project_detail', project_id=project.id)
    
    member.delete()
    messages.success(request, f'{member.user.username} has been removed from the project.')
    return redirect('project_detail', project_id=project.id)


# List Management
@login_required
def create_list(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Check access
    is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
    if not (project.owner == request.user or is_member):
        return HttpResponseForbidden("You don't have access to this project.")
    
    if request.method == 'POST':
        form = TaskListForm(request.POST)
        if form.is_valid():
            task_list = form.save(commit=False)
            task_list.project = project
            task_list.order = project.lists.count() + 1
            task_list.save()
            messages.success(request, f'List "{task_list.name}" created!')
            return redirect('project_detail', project_id=project.id)
    else:
        form = TaskListForm()
    
    return render(request, 'tasks/create_list.html', {'form': form, 'project': project})


@login_required
def delete_list(request, list_id):
    task_list = get_object_or_404(TaskList, id=list_id)
    project = task_list.project
    
    # Check access
    is_owner = project.owner == request.user
    is_admin = ProjectMember.objects.filter(project=project, user=request.user, role='admin').exists()
    
    if not (is_owner or is_admin):
        return HttpResponseForbidden("You don't have permission to delete lists.")
    
    task_list.delete()
    messages.success(request, 'List deleted successfully!')
    return redirect('project_detail', project_id=project.id)


# Task Management
@login_required
def create_task(request, list_id):
    task_list = get_object_or_404(TaskList, id=list_id)
    project = task_list.project
    
    # Check access
    is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
    if not (project.owner == request.user or is_member):
        return HttpResponseForbidden("You don't have access to this project.")
    
    if request.method == 'POST':
        form = TaskForm(request.POST, project=project)
        if form.is_valid():
            task = form.save(commit=False)
            task.task_list = task_list
            task.created_by = request.user
            task.order = task_list.tasks.count() + 1
            task.save()
            messages.success(request, f'Task "{task.title}" created!')
            return redirect('project_detail', project_id=project.id)
    else:
        form = TaskForm(project=project)
    
    return render(request, 'tasks/create_task.html', {'form': form, 'task_list': task_list, 'project': project})


@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    project = task.task_list.project
    
    # Check access
    is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
    if not (project.owner == request.user or is_member):
        return HttpResponseForbidden("You don't have access to this task.")
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task, project=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task, project=project)
    
    return render(request, 'tasks/edit_task.html', {'form': form, 'task': task, 'project': project})


@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    project = task.task_list.project
    
    # Check access
    is_owner = project.owner == request.user
    is_admin = ProjectMember.objects.filter(project=project, user=request.user, role='admin').exists()
    is_creator = task.created_by == request.user
    
    if not (is_owner or is_admin or is_creator):
        return HttpResponseForbidden("You don't have permission to delete this task.")
    
    project_id = project.id
    task.delete()
    messages.success(request, 'Task deleted successfully!')
    return redirect('project_detail', project_id=project_id)


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    project = task.task_list.project
    
    # Check access
    is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
    if not (project.owner == request.user or is_member):
        return HttpResponseForbidden("You don't have access to this task.")
    
    comments = task.comments.select_related('user')
    attachments = task.attachments.select_related('uploaded_by')
    
    if request.method == 'POST':
        form = TaskCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.task = task
            comment.user = request.user
            comment.save()
            messages.success(request, 'Comment added!')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskCommentForm()
    
    context = {
        'task': task,
        'project': project,
        'comments': comments,
        'attachments': attachments,
        'form': form,
    }
    return render(request, 'tasks/task_detail.html', context)


# AJAX Views for Drag and Drop
@login_required
def move_task(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        task_id = data.get('task_id')
        new_list_id = data.get('new_list_id')
        new_order = data.get('new_order', 0)
        
        task = get_object_or_404(Task, id=task_id)
        new_list = get_object_or_404(TaskList, id=new_list_id)
        
        # Check access
        project = task.task_list.project
        is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
        if not (project.owner == request.user or is_member):
            return JsonResponse({'success': False, 'error': 'No permission'})
        
        # Move task
        task.task_list = new_list
        task.order = new_order
        task.save()
        
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False})


@login_required
def upload_attachment(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    project = task.task_list.project
    
    # Check access
    is_member = ProjectMember.objects.filter(project=project, user=request.user).exists()
    if not (project.owner == request.user or is_member):
        return HttpResponseForbidden("You don't have access to this task.")
    
    if request.method == 'POST' and request.FILES.get('file'):
        file = request.FILES['file']
        attachment = TaskAttachment.objects.create(
            task=task,
            file=file,
            filename=file.name,
            uploaded_by=request.user
        )
        messages.success(request, f'File "{file.name}" uploaded successfully!')
    
    return redirect('task_detail', task_id=task.id)


@login_required
def delete_attachment(request, attachment_id):
    attachment = get_object_or_404(TaskAttachment, id=attachment_id)
    task = attachment.task
    
    # Check if user can delete (owner, admin, or uploader)
    project = task.task_list.project
    is_owner = project.owner == request.user
    is_admin = ProjectMember.objects.filter(project=project, user=request.user, role='admin').exists()
    is_uploader = attachment.uploaded_by == request.user
    
    if is_owner or is_admin or is_uploader:
        attachment.delete()
        messages.success(request, 'Attachment deleted!')
    else:
        messages.error(request, "You don't have permission to delete this attachment.")
    
    return redirect('task_detail', task_id=task.id)

