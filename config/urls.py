from django.contrib import admin
from django.urls import path
from . import views
from students import views as student_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
 path('admin/', admin.site.urls),
 path('', views.home, name='home'),
 path('about/', views.about, name='about'),
 path('contact/', views.contact, name='contact'),
 path('students/', views.students, name='students'),
path('teachers/', views.teachers, name='teachers'),
path('register/', student_views.register, name='register'),
path('members/', student_views.member_list, name='member_list'),
 path('members/edit/<int:pk>/', student_views.member_edit, name='member_edit'),
 path('members/delete/<int:pk>/', student_views.member_delete, name='member_delete'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)