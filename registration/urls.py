from django.urls import path
from .views import EmailUpdate, LoginView, PasswordChange, ProfileUpdate, SignUpView

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('password_change/', PasswordChange.as_view(), name='password_change'),
    path('profile/', ProfileUpdate.as_view(), name='profile'),
    path('profile/email/', EmailUpdate.as_view(), name='profile_email'),
]
