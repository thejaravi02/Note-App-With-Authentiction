from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns=[
    path('register/',views.register_view,name='register'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('',auth_views.LoginView.as_view(template_name='noteapp/login.html'),name='login'),
    path('logout/',auth_views.LogoutView.as_view(next_page='login'),name='logout'),
    path('createnote/',views.createnote,name='createnote'),
    
]
