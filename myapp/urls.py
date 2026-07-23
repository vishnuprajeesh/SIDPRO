"""project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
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
from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('about', views.about, name='about'),
    path('contact', views.contact, name='contact'),

    #### ADMIN

    path('admin_login', views.admin_login, name='admin_login'),
    path('admin_changepassword', views.admin_changepassword, name='admin_changepassword'),
    path('admin_logout', views.admin_logout, name='admin_logout'),
    path('admin_home', views.admin_home, name='admin_home'),

    path('admin_blacklist_master_add', views.admin_blacklist_master_add, name='admin_blacklist_master_add'),
    path('admin_blacklist_master_delete', views.admin_blacklist_master_delete, name='admin_blacklist_master_delete'),
    path('admin_blacklist_master_view', views.admin_blacklist_master_view, name='admin_blacklist_master_view'),

    path('admin_user_details_view', views.admin_user_details_view, name='admin_user_details_view'),

    path('admin_site_master_view', views.admin_site_master_view, name='admin_site_master_view'),
    
    path('admin_site_user_access_view', views.admin_site_user_access_view, name='admin_site_user_access_view'),
    path('admin_site_user_details_view', views.admin_site_user_details_view, name='admin_site_user_details_view'),
    
    path('admin_logs_view', views.admin_logs_view, name='admin_logs_view'),
    
    
    #### USER
    path('user_login', views.user_login_check, name='user_login'),
    path('user_logout', views.user_logout, name='user_logout'),
    path('user_home', views.user_home, name='user_home'),
    path('user_details_add', views.user_details_add, name='user_details_add'),
    path('user_changepassword', views.user_changepassword, name='user_changepassword'),

    path('user_site_master_add', views.user_site_master_add, name='user_site_master_add'),
    path('user_site_master_view', views.user_site_master_view, name='user_site_master_view'),
    path('user_site_master_delete', views.user_site_master_delete, name='user_site_master_delete'),

    path('user_site_user_access_view', views.user_site_user_access_view, name='user_site_user_access_view'),
    path('user_site_user_access_delete', views.user_site_user_access_delete, name='user_site_user_access_delete'),
    path('user_site_user_access_add', views.user_site_user_access_add, name='user_site_user_access_add'),

    path('user_site_user_details_view', views.user_site_user_details_view, name='user_site_user_details_view'),
    path('user_site_user_details_delete', views.user_site_user_details_delete, name='user_site_user_details_delete'),
    path('user_site_user_details_add', views.user_site_user_details_add, name='user_site_user_details_add'),

    path('user_blacklist_master_add', views.user_blacklist_master_add, name='user_blacklist_master_add'),
    path('user_blacklist_master_view', views.user_blacklist_master_view, name='user_blacklist_master_view'),



    path('user_logs_view', views.user_logs_view, name='user_logs_view'),
    path("show-urls/", views.list_urls_view, name="show_urls"),
    
]
