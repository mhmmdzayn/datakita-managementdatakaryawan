from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.db.models import Count, Sum
from datetime import date
from .models import Employee, Attendance, Leave, Payroll, Recruitment, Performance
from .forms import EmployeeForm, AttendanceForm, LeaveForm, PayrollForm, RecruitmentForm, PerformanceForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Selamat datang, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Username atau password salah!')
    return render(request, 'employees/login.html')

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Anda telah logout')
    return redirect('login')

@login_required
def employee_gallery(request):
    employees = Employee.objects.all()
    return render(request, 'employees/employee_gallery.html', {'employees': employees})

@login_required
def about_us(request):
    """
    Menampilkan halaman profil perusahaan, visi, dan misi.
    """
    return render(request, 'employees/about_us.html')

@login_required
def dashboard(request):
    total_employees = Employee.objects.count()
    today_attendance = Attendance.objects.filter(date=date.today()).count()
    pending_leaves = Leave.objects.filter(status='pending').count()
    active_recruitments = Recruitment.objects.filter(status__in=['open', 'interview']).count()
    recent_employees = Employee.objects.order_by('-created_at')[:5]
    recent_leaves = Leave.objects.select_related('employee').order_by('-created_at')[:5]
    
    context = {
        'total_employees': total_employees,
        'today_attendance': today_attendance,
        'pending_leaves': pending_leaves,
        'active_recruitments': active_recruitments,
        'recent_employees': recent_employees,
        'recent_leaves': recent_leaves,
    }
    return render(request, 'employees/dashboard.html', context)

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees/employee_list.html', {'employees': employees})

@login_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Karyawan berhasil ditambahkan!')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Tambah Karyawan'})

@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data karyawan berhasil diupdate!')
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Edit Karyawan'})

@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Karyawan berhasil dihapus!')
        return redirect('employee_list')
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})

@login_required
def attendance_list(request):
    attendances = Attendance.objects.select_related('employee').all()
    return render(request, 'employees/attendance_list.html', {'attendances': attendances})

@login_required
def attendance_create(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data absensi berhasil ditambahkan!')
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'employees/attendance_form.html', {'form': form, 'title': 'Tambah Absensi'})

@login_required
def attendance_update(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data absensi berhasil diupdate!')
            return redirect('attendance_list')
    else:
        form = AttendanceForm(instance=attendance)
    return render(request, 'employees/attendance_form.html', {'form': form, 'title': 'Edit Absensi'})

@login_required
def attendance_delete(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        attendance.delete()
        messages.success(request, 'Data absensi berhasil dihapus!')
        return redirect('attendance_list')
    return render(request, 'employees/attendance_confirm_delete.html', {'attendance': attendance})

@login_required
def leave_list(request):
    leaves = Leave.objects.select_related('employee').all()
    return render(request, 'employees/leave_list.html', {'leaves': leaves})

@login_required
def leave_create(request):
    if request.method == 'POST':
        form = LeaveForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pengajuan cuti berhasil ditambahkan!')
            return redirect('leave_list')
    else:
        form = LeaveForm()
    return render(request, 'employees/leave_form.html', {'form': form, 'title': 'Tambah Cuti'})

@login_required
def leave_update(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    if request.method == 'POST':
        form = LeaveForm(request.POST, instance=leave)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data cuti berhasil diupdate!')
            return redirect('leave_list')
    else:
        form = LeaveForm(instance=leave)
    return render(request, 'employees/leave_form.html', {'form': form, 'title': 'Edit Cuti'})

@login_required
def leave_delete(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    if request.method == 'POST':
        leave.delete()
        messages.success(request, 'Data cuti berhasil dihapus!')
        return redirect('leave_list')
    return render(request, 'employees/leave_confirm_delete.html', {'leave': leave})

@login_required
def payroll_list(request):
    payrolls = Payroll.objects.select_related('employee').all()
    return render(request, 'employees/payroll_list.html', {'payrolls': payrolls})

@login_required
def payroll_create(request):
    if request.method == 'POST':
        form = PayrollForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data payroll berhasil ditambahkan!')
            return redirect('payroll_list')
    else:
        form = PayrollForm()
    return render(request, 'employees/payroll_form.html', {'form': form, 'title': 'Tambah Payroll'})

@login_required
def payroll_update(request, pk):
    payroll = get_object_or_404(Payroll, pk=pk)
    if request.method == 'POST':
        form = PayrollForm(request.POST, instance=payroll)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data payroll berhasil diupdate!')
            return redirect('payroll_list')
    else:
        form = PayrollForm(instance=payroll)
    return render(request, 'employees/payroll_form.html', {'form': form, 'title': 'Edit Payroll'})

@login_required
def payroll_delete(request, pk):
    payroll = get_object_or_404(Payroll, pk=pk)
    if request.method == 'POST':
        payroll.delete()
        messages.success(request, 'Data payroll berhasil dihapus!')
        return redirect('payroll_list')
    return render(request, 'employees/payroll_confirm_delete.html', {'payroll': payroll})

@login_required
def recruitment_list(request):
    recruitments = Recruitment.objects.all()
    return render(request, 'employees/recruitment_list.html', {'recruitments': recruitments})

@login_required
def recruitment_create(request):
    if request.method == 'POST':
        form = RecruitmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data recruitment berhasil ditambahkan!')
            return redirect('recruitment_list')
    else:
        form = RecruitmentForm()
    return render(request, 'employees/recruitment_form.html', {'form': form, 'title': 'Tambah Recruitment'})

@login_required
def recruitment_update(request, pk):
    recruitment = get_object_or_404(Recruitment, pk=pk)
    if request.method == 'POST':
        form = RecruitmentForm(request.POST, request.FILES, instance=recruitment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data recruitment berhasil diupdate!')
            return redirect('recruitment_list')
    else:
        form = RecruitmentForm(instance=recruitment)
    return render(request, 'employees/recruitment_form.html', {'form': form, 'title': 'Edit Recruitment'})

@login_required
def recruitment_delete(request, pk):
    recruitment = get_object_or_404(Recruitment, pk=pk)
    if request.method == 'POST':
        recruitment.delete()
        messages.success(request, 'Data recruitment berhasil dihapus!')
        return redirect('recruitment_list')
    return render(request, 'employees/recruitment_confirm_delete.html', {'recruitment': recruitment})

@login_required
def performance_list(request):
    performances = Performance.objects.select_related('employee').all()
    return render(request, 'employees/performance_list.html', {'performances': performances})

@login_required
def performance_create(request):
    if request.method == 'POST':
        form = PerformanceForm(request.POST)
        if form.is_valid():
            performance = form.save(commit=False)
            performance.reviewed_by = request.user
            performance.save()
            messages.success(request, 'Data performance berhasil ditambahkan!')
            return redirect('performance_list')
    else:
        form = PerformanceForm()
    return render(request, 'employees/performance_form.html', {'form': form, 'title': 'Tambah Performance'})

@login_required
def performance_update(request, pk):
    performance = get_object_or_404(Performance, pk=pk)
    if request.method == 'POST':
        form = PerformanceForm(request.POST, instance=performance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data performance berhasil diupdate!')
            return redirect('performance_list')
    else:
        form = PerformanceForm(instance=performance)
    return render(request, 'employees/performance_form.html', {'form': form, 'title': 'Edit Performance'})

@login_required
def performance_delete(request, pk):
    performance = get_object_or_404(Performance, pk=pk)
    if request.method == 'POST':
        performance.delete()
        messages.success(request, 'Data performance berhasil dihapus!')
        return redirect('performance_list')
    return render(request, 'employees/performance_confirm_delete.html', {'performance': performance})