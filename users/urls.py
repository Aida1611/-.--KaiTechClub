from django.urls import path
from .views import (
    login_view,
    register_view,
    home,
    user_list,
    user_detail,
    logout_view,
    RegisterAPIView,
    LoginAPIView,
    ProfileAPIView,
)
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # DRF API
    path('auth/register/', RegisterAPIView.as_view(), name='api_register'),
    path('auth/login/', LoginAPIView.as_view(), name='api_login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', ProfileAPIView.as_view(), name='api_profile'),

    # HTML views
    path('', login_view, name='login'),           # корень — логин
    path('register/', register_view, name='register'),
    path('home/', home, name='home'),            # после логина
    path('users/', user_list, name='user_list'),
    path('users/<int:user_id>/', user_detail, name='user_detail'),
    path('logout/', logout_view, name='logout'),


]
