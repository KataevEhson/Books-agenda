from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('acount/', include('acount.urls')),
    path('', include('book.urls'))
]

