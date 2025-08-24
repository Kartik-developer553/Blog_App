from django.urls import path
from . import views
urlpatterns = [
    path("register/",views.registration,name="registration"),
    path("login/",views.auth_login,name="login"),
    path("logout/",views.auth_logout,name="logout"),
]
