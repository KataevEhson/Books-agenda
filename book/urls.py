from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import *


router = DefaultRouter()

router.register('category', CategoryViewSet)









urlpatterns = [
    path('', include(router.urls)),
    path('book/', BookGenerics.as_view()),
    path('book/<int:pk>', BookDetailGenerics.as_view()),
    path('request', RequestApiView.as_view()),
    path('request/<int:pk>/', RequestAcceptView.as_view()),
]



