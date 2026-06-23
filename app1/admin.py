from django.contrib import admin
from app1.models import profile


class ProfileAdmin(admin.ModelAdmin):

    list_display = [
        'emp_id',
        'emp_name',
        'emp_mobile',
        'emp_email',
        'emp_salary',
        'emp_department'
    ]

    search_fields = [
        'emp_id',
        'emp_name',
        'emp_email'
    ]

    list_filter = [
        'emp_department'
    ]


admin.site.register(profile, ProfileAdmin)