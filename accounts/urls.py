from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path(
    'logout/',
    auth_views.LogoutView.as_view(template_name='registration/logged_out.html'),
    name='logout'
    ),
    path('profile/', views.profile, name='profile'),
]


