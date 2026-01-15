from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Employee(models.Model):
    GENDER_CHOICES = [('M', 'Laki-laki'), ('F', 'Perempuan')]
    STATUS_CHOICES = [('permanent', 'Tetap'), ('contract', 'Kontrak'), ('intern', 'Magang')]
    
    employee_id = models.CharField(max_length=20, unique=True, verbose_name="ID Karyawan")
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=200, verbose_name="Nama Lengkap")
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, verbose_name="Telepon")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name="Jenis Kelamin")
    date_of_birth = models.DateField(verbose_name="Tanggal Lahir")
    address = models.TextField(verbose_name="Alamat")
    
    # Mengubah ForeignKey menjadi CharField biasa (Teks Manual)
    job_position = models.CharField(max_length=100, blank=True, null=True, verbose_name="Posisi/Jabatan")
    
    employment_status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name="Status Kepegawaian")
    join_date = models.DateField(verbose_name="Tanggal Bergabung")
    resign_date = models.DateField(null=True, blank=True, verbose_name="Tanggal Resign")
    basic_salary = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)], verbose_name="Gaji Pokok")
    photo = models.ImageField(upload_to='employee_photos/', null=True, blank=True, verbose_name="Foto")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Karyawan"
        verbose_name_plural = "Karyawan"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Hadir'),
        ('absent', 'Tidak Hadir'),
        ('late', 'Terlambat'),
        ('sick', 'Sakit'),
        ('permission', 'Izin'),
    ]
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Karyawan")
    date = models.DateField(verbose_name="Tanggal")
    check_in = models.TimeField(null=True, blank=True, verbose_name="Jam Masuk")
    check_out = models.TimeField(null=True, blank=True, verbose_name="Jam Keluar")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name="Status")
    notes = models.TextField(blank=True, verbose_name="Catatan")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Absensi"
        verbose_name_plural = "Absensi"
        unique_together = ['employee', 'date']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.date}"

class Leave(models.Model):
    LEAVE_TYPES = [
        ('annual', 'Cuti Tahunan'),
        ('sick', 'Cuti Sakit'),
        ('maternity', 'Cuti Melahirkan'),
        ('unpaid', 'Cuti Tanpa Gaji'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Menunggu'),
        ('approved', 'Disetujui'),
        ('rejected', 'Ditolak'),
    ]
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Karyawan")
    leave_type = models.CharField(max_length=20, choices=LEAVE_TYPES, verbose_name="Tipe Cuti")
    start_date = models.DateField(verbose_name="Tanggal Mulai")
    end_date = models.DateField(verbose_name="Tanggal Selesai")
    reason = models.TextField(verbose_name="Alasan")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Status")
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Disetujui Oleh")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Cuti"
        verbose_name_plural = "Cuti"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.get_leave_type_display()}"

class Payroll(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Karyawan")
    month = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(12)], verbose_name="Bulan")
    year = models.IntegerField(verbose_name="Tahun")
    basic_salary = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Gaji Pokok")
    allowances = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="Tunjangan")
    deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="Potongan")
    pph21 = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="PPh 21")
    bpjs_kesehatan = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="BPJS Kesehatan")
    bpjs_ketenagakerjaan = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="BPJS Ketenagakerjaan")
    gross_salary = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Gaji Bruto")
    net_salary = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Gaji Bersih")
    payment_date = models.DateField(null=True, blank=True, verbose_name="Tanggal Pembayaran")
    is_paid = models.BooleanField(default=False, verbose_name="Sudah Dibayar")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Payroll"
        verbose_name_plural = "Payroll"
        unique_together = ['employee', 'month', 'year']
        ordering = ['-year', '-month']
    
    def save(self, *args, **kwargs):
        self.gross_salary = self.basic_salary + self.allowances
        total_deductions = self.deductions + self.pph21 + self.bpjs_kesehatan + self.bpjs_ketenagakerjaan
        self.net_salary = self.gross_salary - total_deductions
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.month}/{self.year}"

class Recruitment(models.Model):
    STATUS_CHOICES = [
        ('open', 'Dibuka'),
        ('interview', 'Proses Interview'),
        ('offered', 'Ditawarkan'),
        ('hired', 'Diterima'),
        ('rejected', 'Ditolak'),
        ('closed', 'Ditutup'),
    ]
    
    # Mengubah ForeignKey menjadi CharField biasa
    target_position = models.CharField(max_length=100, verbose_name="Posisi yang Dilamar")
    
    applicant_name = models.CharField(max_length=200, verbose_name="Nama Pelamar")
    applicant_email = models.EmailField(verbose_name="Email Pelamar")
    applicant_phone = models.CharField(max_length=15, verbose_name="Telepon Pelamar")
    resume = models.FileField(upload_to='resumes/', null=True, blank=True, verbose_name="Resume")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open', verbose_name="Status")
    interview_date = models.DateTimeField(null=True, blank=True, verbose_name="Tanggal Interview")
    notes = models.TextField(blank=True, verbose_name="Catatan")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Recruitment"
        verbose_name_plural = "Recruitment"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.applicant_name} - {self.target_position}"

class Performance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Karyawan")
    review_period = models.CharField(max_length=50, verbose_name="Periode Review")
    review_date = models.DateField(verbose_name="Tanggal Review")
    quality_of_work = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Kualitas Kerja")
    productivity = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Produktivitas")
    communication = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Komunikasi")
    teamwork = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Kerja Tim")
    leadership = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Kepemimpinan")
    strengths = models.TextField(verbose_name="Kelebihan")
    areas_for_improvement = models.TextField(verbose_name="Area Perbaikan")
    goals = models.TextField(verbose_name="Target")
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Direview Oleh")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Performance"
        verbose_name_plural = "Performance"
        ordering = ['-created_at']
    
    def average_score(self):
        return (self.quality_of_work + self.productivity + self.communication + 
                self.teamwork + self.leadership) / 5
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.review_period}"