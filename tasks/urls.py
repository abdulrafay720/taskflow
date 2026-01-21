from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # Projects
    path('project/create/', views.create_project, name='create_project'),
    path('project/<int:project_id>/', views.project_detail, name='project_detail'),
    path('project/<int:project_id>/edit/', views.edit_project, name='edit_project'),
    path('project/<int:project_id>/delete/', views.delete_project, name='delete_project'),
    
    # Members
    path('project/<int:project_id>/invite/', views.invite_member, name='invite_member'),
    path('project/<int:project_id>/member/<int:member_id>/remove/', views.remove_member, name='remove_member'),
    
    # Lists
    path('project/<int:project_id>/list/create/', views.create_list, name='create_list'),
    path('list/<int:list_id>/delete/', views.delete_list, name='delete_list'),
    
    # Tasks
    path('list/<int:list_id>/task/create/', views.create_task, name='create_task'),
    path('task/<int:task_id>/', views.task_detail, name='task_detail'),
    path('task/<int:task_id>/edit/', views.edit_task, name='edit_task'),
    path('task/<int:task_id>/delete/', views.delete_task, name='delete_task'),
    
    # AJAX
    path('task/move/', views.move_task, name='move_task'),
    
    # Attachments
    path('task/<int:task_id>/upload/', views.upload_attachment, name='upload_attachment'),
    path('attachment/<int:attachment_id>/delete/', views.delete_attachment, name='delete_attachment'),
]
