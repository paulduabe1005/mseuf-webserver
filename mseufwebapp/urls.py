from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),        # 🌐 Campus Selection Page
    path('login/', views.user_login, name='login'),   # 🔐 Login
    path('register/', views.register, name='register'),  # 📝 Registration
    path('dashboard/', views.dashboard, name='dashboard'),  # 📊 Dashboard
    path('logout/', views.user_logout, name='user_logout'),  # 🚪 Logout
    path('student-info/', views.student_info, name='student_info'),
    path('registration-summary/', views.registration_summary, name='registration_summary'),
    path('enrollment/', views.enrollment_summary, name='enrollment_summary'),
    path('grades/', views.grades_view, name='grades'),
    path('faculty-evaluation/', views.faculty_evaluation, name='faculty_evaluation'),
    path('ledger/', views.ledger_view, name='ledger'),
    path('upload-payment-proof/', views.upload_payment_proof, name='upload_payment_proof'),
    path('payment-proof/', views.payment_proof_list, name='payment_proof_list'),
]
