from django import forms
from app1.models import profile


class ProfileForm(forms.ModelForm):

    class Meta:
        model = profile

        exclude = [
            'emp_id',
            'joining_date'
        ]

        widgets = {

            'emp_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Employee Name'
                }
            ),

            'emp_mobile': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Mobile Number'
                }
            ),

            'emp_email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Email Address'
                }
            ),

            'emp_salary': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Salary'
                }
            ),

            'emp_department': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'status': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'emp_image': forms.FileInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'resume': forms.FileInput(
                attrs={
                    'class': 'form-control'
                }
            ),
        }

    # Employee Name Validation
    def clean_emp_name(self):

        name = self.cleaned_data.get('emp_name')

        if len(name.strip()) < 3:
            raise forms.ValidationError(
                "Employee name must contain at least 3 characters."
            )

        return name

    # Mobile Validation
    def clean_emp_mobile(self):

        mobile = self.cleaned_data.get('emp_mobile')

        if not mobile.isdigit():
            raise forms.ValidationError(
                "Mobile number must contain digits only."
            )

        if len(mobile) != 10:
            raise forms.ValidationError(
                "Mobile number must be exactly 10 digits."
            )

        return mobile

    # Salary Validation
    def clean_emp_salary(self):

        salary = self.cleaned_data.get('emp_salary')

        if salary <= 0:
            raise forms.ValidationError(
                "Salary must be greater than zero."
            )

        return salary

    # Image Validation
    def clean_emp_image(self):

        image = self.cleaned_data.get('emp_image')

        if image:

            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    "Image size must be less than 2 MB."
                )

        return image

    # Resume Validation
    def clean_resume(self):

        resume = self.cleaned_data.get('resume')

        if resume:

            if not resume.name.endswith('.pdf'):
                raise forms.ValidationError(
                    "Only PDF resumes are allowed."
                )

            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    "Resume size must be less than 5 MB."
                )

        return resume
from app1.models import PerformanceReview

class PerformanceReviewForm(forms.ModelForm):

    class Meta:
        model = PerformanceReview
        fields = '__all__'

        widgets = {
            'employee': forms.Select(attrs={'class': 'form-control'}),
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'comments': forms.Textarea(attrs={'class': 'form-control'}),
            'reviewer_name': forms.TextInput(attrs={'class': 'form-control'}),
        }