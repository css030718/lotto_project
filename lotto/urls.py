from django.urls import path
from . import views

urlpatterns = [
    path('', views.index), 
    path('auto/', views.auto_lotto),
    path('manual/', views.manual_lotto),
    path('history/', views.history),
    path('winning/', views.create_winning),
    path('result/', views.result),
    path('signup/', views.signup_view),
    path('login/', views.login_view),
    path('logout/', views.logout_view),
    path('user/', views.user_home),
    path('adminpage/', views.admin_home),
    path('admin/history/', views.admin_history),
]