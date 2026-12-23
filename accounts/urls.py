from django.urls import path
from django.contrib.auth import views as auth_views
from .views import SignUpView, profile, delete_account, CustomPasswordChangeView

app_name = "accounts"  

urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    path("login/", auth_views.LoginView.as_view(
        template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", profile, name="profile"),
    path("delete_account/", delete_account, name="delete_account"),
    path("password_change/",
         CustomPasswordChangeView.as_view(
             template_name="registration/password_change_form.html"
         ),
         name="password_change"),
    path("password_change/done/",
         auth_views.PasswordChangeDoneView.as_view(
             template_name="registration/password_change_done.html"
         ),
         name="password_change_done"),
]

