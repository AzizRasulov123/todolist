from django.urls import path
from . import views

app_name = 'users'


urlpatterns = [
    path('login/', views.show_login_page, name='login'),
    path('registration/', views.show_registration_page, name='registration'),
    path('logout/', views.show_logout_page, name='logout')
]