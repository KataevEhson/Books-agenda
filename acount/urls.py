from django.urls import path
from .views import *

urlpatterns = [
    path('', create_accoun_api_vievs),
    path('login', LoginAPIview.as_view()),
    # path('refresh', RefreshTokenAPIView.as_view()),
    # path('logout', LogoutAPIView.as_view()),
]
