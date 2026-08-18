"""
URL configuration for Student_Management_App project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from app import views
from django.urls import path
from app.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',register,name='register'),
    path('display_student_details/',display_student_details,name='display_student_details'),
    path('delete_student/<int:sid>/',delete_student,name='delete_student'),
    path('update_student/<int:sid>/',update_student,name='update_student'),
    path('admin_login/',admin_login,name='admin_login'),
    path('new_admin_login/',new_admin_login,name='new_admin_login'),
    path("admin_logout/", views.admin_logout, name="admin_logout"),

    

    
]
