from django import forms
from .models import Employee, Attendance, Leave, Payroll, Recruitment, Performance

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        # Mengganti 'department' dan 'position' dengan 'job_position'
        fields = ['employee_id', 'full_name', 'email', 'phone', 'gender', 
                  'date_of_birth', 'address', 'job_position', 
                  'employment_status', 'join_date', 'basic_salary', 'photo']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'join_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'employee_id': forms.TextInput(attrs={'class': 'form-control'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            # Menggunakan TextInput karena sekarang hanya input teks manual
            'job_position': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan jabatan'}),
            'employment_status': forms.Select(attrs={'class': 'form-control'}),
            'basic_salary': forms.NumberInput(attrs={'class': 'form-control'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
        }

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['employee', 'date', 'check_in', 'check_out', 'status', 'notes']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'check_in': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'check_out': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class LeaveForm(forms.ModelForm):
    class Meta:
        model = Leave
        fields = ['employee', 'leave_type', 'start_date', 'end_date', 'reason']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-control'}),
            'leave_type': forms.Select(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'reason': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class PayrollForm(forms.ModelForm):
    class Meta:
        model = Payroll
        fields = ['employee', 'month', 'year', 'basic_salary', 'allowances', 
                  'deductions', 'pph21', 'bpjs_kesehatan', 'bpjs_ketenagakerjaan']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-control'}),
            'month': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 12}),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
            'basic_salary': forms.NumberInput(attrs={'class': 'form-control'}),
            'allowances': forms.NumberInput(attrs={'class': 'form-control'}),
            'deductions': forms.NumberInput(attrs={'class': 'form-control'}),
            'pph21': forms.NumberInput(attrs={'class': 'form-control'}),
            'bpjs_kesehatan': forms.NumberInput(attrs={'class': 'form-control'}),
            'bpjs_ketenagakerjaan': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class RecruitmentForm(forms.ModelForm):
    class Meta:
        model = Recruitment
        # Mengganti 'position' menjadi 'target_position'
        fields = ['target_position', 'applicant_name', 'applicant_email', 
                  'applicant_phone', 'resume', 'status', 'interview_date', 'notes']
        widgets = {
            'target_position': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Posisi yang dilamar'}),
            'applicant_name': forms.TextInput(attrs={'class': 'form-control'}),
            'applicant_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'applicant_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'resume': forms.FileInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'interview_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class PerformanceForm(forms.ModelForm):
    class Meta:
        model = Performance
        fields = ['employee', 'review_period', 'review_date', 'quality_of_work', 
                  'productivity', 'communication', 'teamwork', 'leadership', 
                  'strengths', 'areas_for_improvement', 'goals']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-control'}),
            'review_period': forms.TextInput(attrs={'class': 'form-control'}),
            'review_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'quality_of_work': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'productivity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'communication': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'teamwork': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'leadership': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'strengths': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'areas_for_improvement': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'goals': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }