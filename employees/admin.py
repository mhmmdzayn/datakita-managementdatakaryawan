from django.contrib import admin
from .models import Employee, Attendance, Leave, Payroll, Recruitment, Performance

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    # 'department' dan 'position' diganti menjadi 'job_position'
    list_display = ['employee_id', 'full_name', 'email', 'job_position', 'employment_status']
    list_filter = ['employment_status']
    search_fields = ['employee_id', 'full_name', 'email', 'job_position']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['employee', 'date', 'status', 'check_in', 'check_out']
    list_filter = ['status', 'date']
    search_fields = ['employee__full_name']

@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ['employee', 'leave_type', 'start_date', 'end_date', 'status']
    list_filter = ['leave_type', 'status']
    search_fields = ['employee__full_name']

@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ['employee', 'month', 'year', 'net_salary', 'is_paid']
    list_filter = ['month', 'year', 'is_paid']
    search_fields = ['employee__full_name']

@admin.register(Recruitment)
class RecruitmentAdmin(admin.ModelAdmin):
    # 'position' diganti menjadi 'target_position'
    list_display = ['applicant_name', 'target_position', 'status', 'interview_date']
    list_filter = ['status']
    search_fields = ['applicant_name', 'applicant_email', 'target_position']

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ['employee', 'review_period', 'review_date', 'average_score']
    list_filter = ['review_date']
    search_fields = ['employee__full_name']