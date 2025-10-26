from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, StudentInformation

# Extend built-in UserAdmin
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'first_name', 'last_name', 'student_id', 'course', 'year_level', 'is_staff', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('student_id', 'course', 'year_level')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('student_id', 'course', 'year_level')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)

# Student Info in Admin
@admin.register(StudentInformation)
class StudentInformationAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_name', 'student_id', 'course', 'year_level', 'campus')
    search_fields = ('user__username', 'student_name', 'student_id', 'course')


from django.contrib import admin
from .models import Professor, Subject, Schedule, Enrollment, Grade, Evaluation, PaymentLedger, PaymentProof

admin.site.register(Professor)
admin.site.register(Subject)
admin.site.register(Schedule)
admin.site.register(Enrollment)
admin.site.register(Grade)
admin.site.register(Evaluation)
admin.site.register(PaymentLedger)
admin.site.register(PaymentProof)


