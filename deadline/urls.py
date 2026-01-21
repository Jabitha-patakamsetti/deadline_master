from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.deadline_list, name='deadline_list'),
    path('admin-panel/', views.admin_deadlines, name='admin_deadlines'),
    path('add/', views.add_deadline, name='add_deadline'),
    path('edit/<int:id>/', views.edit_deadline, name='edit_deadline'),
    path('delete/<int:id>/', views.delete_deadline, name='delete_deadline'),
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    # LogoutView in Django 5.0+ requires POST. We will handle the form in the template, 
    # but the view still needs to be available. 
    # Or we can wrap it if we want GET support, but sticking to standard is better.
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]
