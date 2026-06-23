from django.contrib import admin
from django.urls import path
from app1.views import dashboard, profile_form, employee_list, update_profile, delete_profile,employee_detail,add_review, review_list

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('add-employee/', profile_form, name='profile_form'),
    path('employees/', employee_list, name='employee_list'),
    path('update/<int:id>/', update_profile, name='update_profile'),
    path('delete/<int:id>/', delete_profile, name='delete_profile'),
    path('employee/<int:id>/',employee_detail, name='employee_detail'),
    path('add-review/', add_review, name='add_review'),
    path('reviews/', review_list, name='review_list'),
]

# 👇 THIS IS REQUIRED FOR MEDIA FILES
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)