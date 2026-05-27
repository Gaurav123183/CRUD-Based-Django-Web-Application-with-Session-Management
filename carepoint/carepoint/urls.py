"""
URL configuration for carepoint project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from . import views

urlpatterns = [

    path('admin/', admin.site.urls),
    # path('', views.dashboard_page),
    path('dashboard_page/', views.dashboard_page, name="dashboard_page"),
    path('insert_data/', views.insert_data, name="insert_data"),
    path('insert_success/', views.insert_success, name="insert_success"),
    path('insert_failed/', views.insert_failed, name="insert_failed"),
    path('update_data/', views.update_data, name="update_data"),
    path('update_success/', views.update_success, name="update_success"),
    path('update_failed/', views.update_failed, name="update_failed"),
    path('delete_data/', views.delete_data, name="delete_data"),
    path('display_data/', views.display_data,name="display_data"),
    path('signup_page/',views.signup_page),
    path('login_page/',views.login_page),
    path('signup/',views.signup),
    path('login/',views.login,name="login")

]