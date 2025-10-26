# mseufwebapp/forms.py
from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()

class SimpleRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        help_texts = {         
            'username': None,
            'email': None,
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data


# mseufwebapp/forms.py
from django import forms

class SimpleLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


from django import forms
from .models import StudentInformation

class StudentInformationForm(forms.ModelForm):
    class Meta:
        model = StudentInformation
        fields = [
            'student_name',
            'student_id',
            'course',
            'year_level',
            'contact_number',
            'address',
            'campus',
        ]
        widgets = {
            'student_name': forms.TextInput(attrs={'placeholder': 'Enter full name'}),
            'student_id': forms.TextInput(attrs={'placeholder': 'Enter student ID'}),
            'course': forms.TextInput(attrs={'placeholder': 'Enter course'}),
            'year_level': forms.TextInput(attrs={'placeholder': 'Enter year level'}),
            'contact_number': forms.TextInput(attrs={'placeholder': 'Enter contact number'}),
            'address': forms.Textarea(attrs={'placeholder': 'Enter address', 'rows': 3}),
            'campus': forms.TextInput(attrs={'placeholder': 'Enter campus'}),
        }


from .models import PaymentProof

class PaymentProofForm(forms.ModelForm):
    class Meta:
        model = PaymentProof
        fields = [
            'school_year',
            'semester',
            'payment_channel',
            'payment_for_type',
            'payment_for',
            'contact_number',
            'date_of_payment',
            'proof_image',
        ]
        widgets = {
            'date_of_payment': forms.DateInput(attrs={'type': 'date'}),
        }
