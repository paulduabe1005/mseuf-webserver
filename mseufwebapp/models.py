from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    student_id = models.CharField(max_length=20, blank=True, null=True)
    course = models.CharField(max_length=50, blank=True, null=True)
    year_level = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return self.username

# Student Information Model
class StudentInformation(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="student_info")
    student_name = models.CharField(max_length=100, blank=True, null=True)
    student_id = models.CharField(max_length=20)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=20)
    contact_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    campus = models.CharField(max_length=100)
    enrollment_status = models.CharField(max_length=50, default="Enrolled")
   
    def __str__(self):
        return f"{self.user.username} - {self.course}"
    

from django.db import models
from django.conf import settings

class Professor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    profile_image = models.ImageField(upload_to='professors/', blank=True, null=True)

    def __str__(self):
        return self.name


class Subject(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    units = models.IntegerField()
    hours = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Schedule(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    section = models.CharField(max_length=20)
    days = models.CharField(max_length=100)
    time = models.CharField(max_length=50)
    room = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.subject.code} ({self.section})"


class Enrollment(models.Model):
    student = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name='enrollments'
    )
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, null=True, blank=True)
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, null=True, blank=True)

class Grade(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    section = models.CharField(max_length=10)
    midterm_grade = models.IntegerField()
    student_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.student_name} - {self.subject.code}"

from django.db import models

class Evaluation(models.Model):
    faculty_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    evaluation_type = models.CharField(max_length=100)
    section = models.CharField(max_length=50)
    period = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.faculty_name} - {self.evaluation_type}"

from django.db import models

class PaymentLedger(models.Model):
    semester = models.CharField(max_length=50)
    date = models.DateField()
    adjustment = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.semester} - {self.date}"

class PaymentProof(models.Model):
    PAYMENT_CHANNEL_CHOICES = [
        ('BDO', 'BDO'),
        ('Gcash', 'GCash'),
        ('Paymaya', 'PayMaya'),
        ('Metrobank', 'Metrobank'),
    ]

    PAYMENT_FOR_TYPE_CHOICES = [
        ('Tuition', 'Tuition'),
        ('Alumni', 'Alumni'),
        ('Miscellaneous', 'Miscellaneous'),
    ]

    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='payment_proofs')
    school_year = models.CharField(max_length=20)
    semester = models.CharField(max_length=50)
    payment_channel = models.CharField(max_length=50, choices=PAYMENT_CHANNEL_CHOICES)
    payment_for_type = models.CharField(max_length=50, choices=PAYMENT_FOR_TYPE_CHOICES)
    payment_for = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)
    date_of_payment = models.DateField()
    proof_image = models.ImageField(upload_to='payment_proofs/')
    date_uploaded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.payment_for_type} ({self.date_of_payment})"
