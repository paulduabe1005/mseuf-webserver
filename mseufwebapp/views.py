from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from .forms import SimpleRegisterForm, SimpleLoginForm

User = get_user_model()

from django import forms

class SimpleRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data


# ✅ Simple Login Form
class SimpleLoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Enter username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'}))


def homepage(request):
    return render(request, 'mseufwebapp/homepage.html')


# ✅ User Registration
def register(request):
    if request.method == 'POST':
        form = SimpleRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Auto-login after registration
            login(request, user)
            messages.success(request, f"Welcome, {user.username}! Your account has been created successfully.")
            return redirect('student_info')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SimpleRegisterForm()

    return render(request, 'mseufwebapp/register.html', {'form': form})


# ✅ User Login
def user_login(request):
    if request.method == 'POST':
        form = SimpleLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = SimpleLoginForm()

    return render(request, 'mseufwebapp/login.html', {'form': form})


# ✅ User Logout
def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('login')


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import StudentInformation

@login_required
def dashboard(request):
    # Fetch student info if it exists
    student_info = StudentInformation.objects.filter(user=request.user).first()

    # Fetch enrollments related to the logged-in user
    enrollments = request.user.enrollments.select_related(
        'subject', 'professor', 'schedule'
    ).all()

    # ✅ Compute total units
    total_units = sum(e.subject.units for e in enrollments if e.subject)

    return render(request, 'mseufwebapp/dashboard.html', {
        'student_info': student_info,
        'enrollments': enrollments,
    })



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import StudentInformationForm

@login_required
def student_info(request):
    if request.method == 'POST':
        form = StudentInformationForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()
            return redirect('dashboard')  # or wherever you want after saving
    else:
        form = StudentInformationForm()

    return render(request, 'mseufwebapp/student_info.html', {'form': form})


@login_required
def registration_summary(request):
    student_info = StudentInformation.objects.filter(user=request.user).first()
    enrollments = request.user.enrollments.select_related(
        'subject', 'professor', 'schedule'
    ).all()

    return render(request, 'mseufwebapp/registration_summary.html', {
        'student_info': student_info,
        'enrollments': enrollments,
    })

from django.shortcuts import render, get_object_or_404
from .models import StudentInformation, Enrollment

@login_required
def enrollment_summary(request):
    # Get the StudentInformation for the logged-in user
    student_info = get_object_or_404(StudentInformation, user=request.user)

    # ✅ Use request.user for querying Enrollment (not student_info)
    enrollments = Enrollment.objects.filter(student=request.user)

    return render(request, 'mseufwebapp/enrollment_summary.html', {
        'student_info': student_info,
        'enrollments': enrollments
    })

from django.shortcuts import render
from .models import Grade

def grades_view(request):
    # Replace with actual filter for logged-in user later
    grades = Grade.objects.all()

    return render(request, 'mseufwebapp/grades.html', {'grades': grades})


from django.shortcuts import render
from .models import Evaluation

def faculty_evaluation(request):
    evaluations = Evaluation.objects.all()
    return render(request, 'mseufwebapp/faculty_evaluation.html', {'evaluations': evaluations})

from django.shortcuts import render
from .models import PaymentLedger
from django.db.models import Sum

def ledger_view(request):
    semesters = PaymentLedger.objects.values_list('semester', flat=True).distinct()
    selected_semester = request.GET.get('semester', semesters.first() if semesters else None)
    
    # Filter ledger data for selected semester
    payments = PaymentLedger.objects.filter(semester=selected_semester)
    
    # Compute dynamic totals
    total_paid = payments.aggregate(total=Sum('amount_paid'))['total'] or 0
    total_adjustment = payments.aggregate(total=Sum('adjustment'))['total'] or 0
    remaining_balance = payments.last().balance if payments.exists() else 0
    
    # Assume: Original Tuition = total paid + remaining balance + adjustment
    original_tuition = total_paid + remaining_balance + abs(total_adjustment)
    new_tuition = original_tuition - total_adjustment

    context = {
        'payments': payments,
        'semesters': semesters,
        'selected_semester': selected_semester,
        'original_tuition': original_tuition,
        'new_tuition': new_tuition,
        'remaining_balance': remaining_balance,
    }
    return render(request, 'mseufwebapp/ledger.html', context)


from .forms import PaymentProofForm
from .models import PaymentProof

@login_required
def upload_payment_proof(request):
    if request.method == 'POST':
        form = PaymentProofForm(request.POST, request.FILES)
        if form.is_valid():
            payment_proof = form.save(commit=False)
            payment_proof.student = request.user
            payment_proof.save()
            messages.success(request, "Payment proof uploaded successfully!")
            return redirect('upload_payment_proof')
    else:
        form = PaymentProofForm()

    student_info = StudentInformation.objects.filter(user=request.user).first()

    return render(request, 'mseufwebapp/upload_payment_proof.html', {
        'form': form,
        'student_info': student_info,
    })


# views.py
from django.shortcuts import render
from .models import PaymentProof

def payment_proof_list(request):
    payments = PaymentProof.objects.all()
    return render(request, 'mseufwebapp/payment_proof_list.html', {'payments': payments})
