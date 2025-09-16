from django.contrib import admin
from django.urls import path, include
from pointages_employer.views import contact, index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('contact/', contact, name='contact'),
    path('pointages/', include('pointages_employer.urls'), name='pointages'),
    path('auth/', include('authapp.urls'), name='auth'),
]
