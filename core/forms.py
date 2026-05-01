from django import forms
from .models import Patient, Doctor, Appointment, Billing, Inventory


class PatientForm(forms.Form):
    full_name   = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}))
    dob         = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    gender      = forms.ChoiceField(choices=[('', '-- Select --'), ('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')],
                                    widget=forms.Select(attrs={'class': 'form-control'}))
    phone       = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+855 ...'}))
    email       = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email (optional)'}))
    address     = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2}))
    blood_type  = forms.ChoiceField(
        choices=[('', '-- Unknown --'), ('A+','A+'), ('A-','A-'), ('B+','B+'), ('B-','B-'),
                 ('AB+','AB+'), ('AB-','AB-'), ('O+','O+'), ('O-','O-'), ('Unknown','Unknown')],
        required=False, widget=forms.Select(attrs={'class': 'form-control'}))
    allergies   = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Known allergies...'}))


class DoctorForm(forms.Form):
    full_name       = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}))
    specialization  = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Cardiology'}))
    phone           = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+855 ...'}))
    email           = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    license_number  = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Medical license #'}))
    department      = forms.CharField(required=False, max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Internal Medicine'}))


class AppointmentForm(forms.Form):
    patient_id      = forms.ChoiceField(widget=forms.Select(attrs={'class': 'form-control'}))
    doctor_id       = forms.ChoiceField(widget=forms.Select(attrs={'class': 'form-control'}))
    scheduled_at    = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}))
    reason          = forms.CharField(max_length=500, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Reason for visit'}))
    status          = forms.ChoiceField(
        choices=[('Scheduled', 'Scheduled'), ('Completed', 'Completed'),
                 ('Cancelled', 'Cancelled'), ('No-show', 'No-show')],
        widget=forms.Select(attrs={'class': 'form-control'}))
    notes           = forms.CharField(required=False, max_length=1000, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient_id'].choices = [('', '-- Select Patient --')] + [
            (str(p.id), p.full_name) for p in Patient.objects.all()
        ]
        self.fields['doctor_id'].choices = [('', '-- Select Doctor --')] + [
            (str(d.id), f"Dr. {d.full_name} ({d.specialization})") for d in Doctor.objects.all()
        ]


class BillingForm(forms.Form):
    patient_id      = forms.ChoiceField(widget=forms.Select(attrs={'class': 'form-control'}))
    description     = forms.CharField(max_length=500, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))
    amount          = forms.FloatField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}))
    amount_paid     = forms.FloatField(min_value=0, initial=0, widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}))
    payment_status  = forms.ChoiceField(
        choices=[('Unpaid', 'Unpaid'), ('Paid', 'Paid'), ('Partial', 'Partial'), ('Waived', 'Waived')],
        widget=forms.Select(attrs={'class': 'form-control'}))
    payment_method  = forms.ChoiceField(
        choices=[('Cash', 'Cash'), ('Card', 'Card'), ('Insurance', 'Insurance'),
                 ('Bank Transfer', 'Bank Transfer'), ('Other', 'Other')],
        widget=forms.Select(attrs={'class': 'form-control'}))
    billing_date    = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    due_date        = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient_id'].choices = [('', '-- Select Patient --')] + [
            (str(p.id), p.full_name) for p in Patient.objects.all()
        ]


class InventoryForm(forms.Form):
    item_name       = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Item name'}))
    category        = forms.ChoiceField(
        choices=[('Medicine', 'Medicine'), ('Equipment', 'Equipment'),
                 ('Consumable', 'Consumable'), ('PPE', 'PPE'), ('Other', 'Other')],
        widget=forms.Select(attrs={'class': 'form-control'}))
    quantity        = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    unit            = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. tablets, boxes'}))
    unit_price      = forms.FloatField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}))
    supplier        = forms.CharField(required=False, max_length=150, widget=forms.TextInput(attrs={'class': 'form-control'}))
    expiration_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    reorder_level   = forms.IntegerField(initial=10, min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
