from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.db.models import (
    Q,
    Avg,
    Max,
    Min
)

from django.core.paginator import Paginator

from app1.form import ProfileForm
from app1.models import profile


# -------------------------
# Add Employee
# -------------------------

def profile_form(request):

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            employee = form.save(commit=False)

            last_employee = profile.objects.order_by(
                '-id'
            ).first()

            if last_employee:

                last_num = int(
                    last_employee.emp_id[3:]
                )

                employee.emp_id = (
                    f"EMP{last_num + 1:04d}"
                )

            else:

                employee.emp_id = "EMP0001"

            employee.save()

            return redirect(
                'employee_list'
            )

    else:

        form = ProfileForm()

    return render(
        request,
        'profile.html',
        {'form': form}
    )

# -------------------------
# Employee List
# -------------------------

def employee_list(request):

    profiles = profile.objects.all().order_by('id')

    search = request.GET.get('search')

    if search:

        profiles = profiles.filter(

            Q(emp_id__icontains=search) |
            Q(emp_name__icontains=search) |
            Q(emp_email__icontains=search) |
            Q(emp_mobile__icontains=search)

        )

    department = request.GET.get('department')

    if department:

        profiles = profiles.filter(
            emp_department=department
        )

    paginator = Paginator(
        profiles,
        5
    )

    page_number = request.GET.get('page')

    profiles = paginator.get_page(
        page_number
    )

    return render(
        request,
        'employee_list.html',
        {
            'profiles': profiles
        }
    )


# -------------------------
# Update Employee
# -------------------------

def update_profile(request, id):

    employee = get_object_or_404(
        profile,
        id=id
    )

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            instance=employee
        )

        if form.is_valid():

            form.save()

            return redirect(
                'employee_list'
            )

    else:

        form = ProfileForm(
            instance=employee
        )

    return render(
        request,
        'update_profile.html',
        {
            'form': form,
            'employee': employee
        }
    )


# -------------------------
# Delete Employee
# -------------------------

def delete_profile(request, id):

    employee = get_object_or_404(
        profile,
        id=id
    )

    if request.method == "POST":

        employee.delete()

        return redirect(
            'employee_list'
        )

    return render(
        request,
        'delete_confirm.html',
        {
            'employee': employee
        }
    )


# -------------------------
# Dashboard
# -------------------------

from django.db.models import Count, Avg
from app1.models import profile

from django.db.models import Count, Avg, Max, Min
from app1.models import profile

def dashboard(request):

    total_employees = profile.objects.count()

    total_departments = profile.objects.values('emp_department').distinct().count()

    highest_salary = profile.objects.aggregate(Max('emp_salary'))['emp_salary__max'] or 0
    lowest_salary = profile.objects.aggregate(Min('emp_salary'))['emp_salary__min'] or 0
    average_salary = profile.objects.aggregate(Avg('emp_salary'))['emp_salary__avg'] or 0

    # 🔥 Department chart data (IMPORTANT FIX)
    dept_data = profile.objects.values('emp_department').annotate(count=Count('id'))

    department_labels = [item['emp_department'] for item in dept_data]
    department_counts = [item['count'] for item in dept_data]

    context = {
        'total_employees': total_employees,
        'total_departments': total_departments,
        'highest_salary': highest_salary,
        'lowest_salary': lowest_salary,
        'average_salary': round(average_salary, 2),

        # 👇 ADD THIS (FIX CHART ERROR)
        'department_labels': department_labels,
        'department_counts': department_counts,
    }

    return render(request, 'dashboard.html', context)
def employee_detail(request, id):
    employee = get_object_or_404(profile, id=id)
    
    return render(request, 'employee_detail.html', {
        'employee': employee
    })
from app1.models import PerformanceReview,profile
from app1.form import PerformanceReviewForm
from django.shortcuts import render, redirect
def add_review(request):

    if request.method == "POST":
        form = PerformanceReviewForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('review_list')

    else:
        form = PerformanceReviewForm()

    return render(request, 'add_review.html', {'form': form})
from django.shortcuts import render
from django.db.models import Q
from app1.models import PerformanceReview, profile


def review_list(request):

    reviews = PerformanceReview.objects.all().order_by('-review_date')

    search = request.GET.get('search', '')
    rating = request.GET.get('rating', 'all')
    employee = request.GET.get('employee', 'all')

    # SEARCH FILTER
    if search:
        reviews = reviews.filter(
            Q(employee__emp_name__icontains=search) |
            Q(reviewer_name__icontains=search)
        )

    # RATING FILTER (FIXED)
    if rating != 'all' and rating != '':
        try:
            reviews = reviews.filter(rating=int(rating))
        except ValueError:
            pass

    # EMPLOYEE FILTER
    if employee != 'all' and employee != '':
        reviews = reviews.filter(employee_id=employee)

    employees = profile.objects.all()

    context = {
        'reviews': reviews,
        'employees': employees,
        'search': search,
        'rating': rating,
        'employee_selected': employee
    }

    return render(request, 'review_list.html', context)