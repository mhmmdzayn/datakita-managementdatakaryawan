from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    path('', views.dashboard, name='dashboard'),
    path('gallery/', views.employee_gallery, name='employee_gallery'),
    path('about/', views.about_us, name='about_us'),
    
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/create/', views.employee_create, name='employee_create'),
    path('employees/<int:pk>/update/', views.employee_update, name='employee_update'),
    path('employees/<int:pk>/delete/', views.employee_delete, name='employee_delete'),
    
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/create/', views.attendance_create, name='attendance_create'),
    path('attendance/<int:pk>/update/', views.attendance_update, name='attendance_update'),
    path('attendance/<int:pk>/delete/', views.attendance_delete, name='attendance_delete'),
    
    path('leaves/', views.leave_list, name='leave_list'),
    path('leaves/create/', views.leave_create, name='leave_create'),
    path('leaves/<int:pk>/update/', views.leave_update, name='leave_update'),
    path('leaves/<int:pk>/delete/', views.leave_delete, name='leave_delete'),
    
    path('payroll/', views.payroll_list, name='payroll_list'),
    path('payroll/create/', views.payroll_create, name='payroll_create'),
    path('payroll/<int:pk>/update/', views.payroll_update, name='payroll_update'),
    path('payroll/<int:pk>/delete/', views.payroll_delete, name='payroll_delete'),
    
    path('recruitment/', views.recruitment_list, name='recruitment_list'),
    path('recruitment/create/', views.recruitment_create, name='recruitment_create'),
    path('recruitment/<int:pk>/update/', views.recruitment_update, name='recruitment_update'),
    path('recruitment/<int:pk>/delete/', views.recruitment_delete, name='recruitment_delete'),
    
    path('performance/', views.performance_list, name='performance_list'),
    path('performance/create/', views.performance_create, name='performance_create'),
    path('performance/<int:pk>/update/', views.performance_update, name='performance_update'),
    path('performance/<int:pk>/delete/', views.performance_delete, name='performance_delete'),
]