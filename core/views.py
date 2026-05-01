from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.timezone import make_aware
from bson import ObjectId
from datetime import datetime, timedelta
from .models import Patient, Doctor, Appointment, Billing, Inventory
from .forms import PatientForm, DoctorForm, AppointmentForm, BillingForm, InventoryForm
import pytz

LOCAL_TZ = pytz.timezone('Asia/Phnom_Penh')


def _to_datetime(date_str, fmt='%Y-%m-%d'):
    """Convert date string to UTC-aware datetime."""
    try:
        dt = datetime.strptime(date_str, fmt)
        return LOCAL_TZ.localize(dt).astimezone(pytz.utc).replace(tzinfo=None)
    except (ValueError, TypeError):
        return None


# ──────────────────────────────────────────
# DASHBOARD
# ──────────────────────────────────────────

def dashboard(request):
    context = {
        'patient_count':     Patient.objects.count(),
        'doctor_count':      Doctor.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'unpaid_count':      Billing.objects(payment_status__in=['Unpaid', 'Partial']).count(),
        'recent_appointments': list(Appointment.objects.order_by('-scheduled_at')[:5]),
    }
    return render(request, 'core/dashboard.html', context)


# ──────────────────────────────────────────
# PATIENTS
# ──────────────────────────────────────────

def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'core/patients/list.html', {'patients': patients})


def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            Patient(
                full_name=d['full_name'],
                dob=_to_datetime(d['dob'].strftime('%Y-%m-%d')),
                gender=d['gender'],
                phone=d['phone'],
                email=d.get('email', ''),
                address=d.get('address', ''),
                blood_type=d.get('blood_type', 'Unknown') or 'Unknown',
                allergies=d.get('allergies', ''),
            ).save()
            messages.success(request, 'Patient registered successfully.')
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'core/patients/form.html', {'form': form, 'title': 'Register Patient'})


def patient_edit(request, pk):
    patient = Patient.objects.get(id=ObjectId(pk))
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            patient.full_name  = d['full_name']
            patient.dob        = _to_datetime(d['dob'].strftime('%Y-%m-%d'))
            patient.gender     = d['gender']
            patient.phone      = d['phone']
            patient.email      = d.get('email', '')
            patient.address    = d.get('address', '')
            patient.blood_type = d.get('blood_type', 'Unknown') or 'Unknown'
            patient.allergies  = d.get('allergies', '')
            patient.save()
            messages.success(request, 'Patient updated.')
            return redirect('patient_list')
    else:
        initial = {
            'full_name':  patient.full_name,
            'dob':        patient.dob.strftime('%Y-%m-%d') if patient.dob else '',
            'gender':     patient.gender,
            'phone':      patient.phone,
            'email':      patient.email,
            'address':    patient.address,
            'blood_type': patient.blood_type,
            'allergies':  patient.allergies,
        }
        form = PatientForm(initial=initial)
    return render(request, 'core/patients/form.html', {'form': form, 'title': 'Edit Patient', 'patient': patient})


def patient_delete(request, pk):
    Patient.objects.get(id=ObjectId(pk)).delete()
    messages.success(request, 'Patient deleted.')
    return redirect('patient_list')


# ──────────────────────────────────────────
# DOCTORS
# ──────────────────────────────────────────

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'core/doctors/list.html', {'doctors': doctors})


def doctor_create(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            Doctor(
                full_name=d['full_name'],
                specialization=d['specialization'],
                phone=d['phone'],
                email=d.get('email', ''),
                license_number=d['license_number'],
                department=d.get('department', ''),
            ).save()
            messages.success(request, 'Doctor registered successfully.')
            return redirect('doctor_list')
    else:
        form = DoctorForm()
    return render(request, 'core/doctors/form.html', {'form': form, 'title': 'Register Doctor'})


def doctor_edit(request, pk):
    doctor = Doctor.objects.get(id=ObjectId(pk))
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            doctor.full_name      = d['full_name']
            doctor.specialization = d['specialization']
            doctor.phone          = d['phone']
            doctor.email          = d.get('email', '')
            doctor.license_number = d['license_number']
            doctor.department     = d.get('department', '')
            doctor.save()
            messages.success(request, 'Doctor updated.')
            return redirect('doctor_list')
    else:
        initial = {k: getattr(doctor, k) for k in ['full_name', 'specialization', 'phone', 'email', 'license_number', 'department']}
        form = DoctorForm(initial=initial)
    return render(request, 'core/doctors/form.html', {'form': form, 'title': 'Edit Doctor', 'doctor': doctor})


def doctor_delete(request, pk):
    Doctor.objects.get(id=ObjectId(pk)).delete()
    messages.success(request, 'Doctor deleted.')
    return redirect('doctor_list')


# ──────────────────────────────────────────
# APPOINTMENTS
# ──────────────────────────────────────────

def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'core/appointments/list.html', {'appointments': appointments})


def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            Appointment(
                patient=Patient.objects.get(id=ObjectId(d['patient_id'])),
                doctor=Doctor.objects.get(id=ObjectId(d['doctor_id'])),
                scheduled_at=d['scheduled_at'],
                reason=d['reason'],
                status=d['status'],
                notes=d.get('notes', ''),
            ).save()
            messages.success(request, 'Appointment created.')
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'core/appointments/form.html', {'form': form, 'title': 'New Appointment'})


def appointment_edit(request, pk):
    appt = Appointment.objects.get(id=ObjectId(pk))
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            appt.patient      = Patient.objects.get(id=ObjectId(d['patient_id']))
            appt.doctor       = Doctor.objects.get(id=ObjectId(d['doctor_id']))
            appt.scheduled_at = d['scheduled_at']
            appt.reason       = d['reason']
            appt.status       = d['status']
            appt.notes        = d.get('notes', '')
            appt.save()
            messages.success(request, 'Appointment updated.')
            return redirect('appointment_list')
    else:
        initial = {
            'patient_id':   str(appt.patient.id),
            'doctor_id':    str(appt.doctor.id),
            'scheduled_at': appt.scheduled_at.strftime('%Y-%m-%dT%H:%M') if appt.scheduled_at else '',
            'reason':       appt.reason,
            'status':       appt.status,
            'notes':        appt.notes,
        }
        form = AppointmentForm(initial=initial)
    return render(request, 'core/appointments/form.html', {'form': form, 'title': 'Edit Appointment', 'appt': appt})


def appointment_delete(request, pk):
    Appointment.objects.get(id=ObjectId(pk)).delete()
    messages.success(request, 'Appointment deleted.')
    return redirect('appointment_list')


# ──────────────────────────────────────────
# BILLING
# ──────────────────────────────────────────

def billing_list(request):
    billings = Billing.objects.all()
    return render(request, 'core/billings/list.html', {'billings': billings})


def billing_create(request):
    if request.method == 'POST':
        form = BillingForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            Billing(
                patient=Patient.objects.get(id=ObjectId(d['patient_id'])),
                description=d['description'],
                amount=d['amount'],
                amount_paid=d.get('amount_paid', 0),
                payment_status=d['payment_status'],
                payment_method=d['payment_method'],
                billing_date=_to_datetime(d['billing_date'].strftime('%Y-%m-%d')),
                due_date=_to_datetime(d['due_date'].strftime('%Y-%m-%d')) if d.get('due_date') else None,
            ).save()
            messages.success(request, 'Billing record created.')
            return redirect('billing_list')
    else:
        form = BillingForm(initial={'billing_date': datetime.today().strftime('%Y-%m-%d')})
    return render(request, 'core/billings/form.html', {'form': form, 'title': 'New Billing'})


def billing_edit(request, pk):
    billing = Billing.objects.get(id=ObjectId(pk))
    if request.method == 'POST':
        form = BillingForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            billing.patient        = Patient.objects.get(id=ObjectId(d['patient_id']))
            billing.description    = d['description']
            billing.amount         = d['amount']
            billing.amount_paid    = d.get('amount_paid', 0)
            billing.payment_status = d['payment_status']
            billing.payment_method = d['payment_method']
            billing.billing_date   = _to_datetime(d['billing_date'].strftime('%Y-%m-%d'))
            billing.due_date       = _to_datetime(d['due_date'].strftime('%Y-%m-%d')) if d.get('due_date') else None
            billing.save()
            messages.success(request, 'Billing updated.')
            return redirect('billing_list')
    else:
        initial = {
            'patient_id':     str(billing.patient.id),
            'description':    billing.description,
            'amount':         billing.amount,
            'amount_paid':    billing.amount_paid,
            'payment_status': billing.payment_status,
            'payment_method': billing.payment_method,
            'billing_date':   billing.billing_date.strftime('%Y-%m-%d') if billing.billing_date else '',
            'due_date':       billing.due_date.strftime('%Y-%m-%d') if billing.due_date else '',
        }
        form = BillingForm(initial=initial)
    return render(request, 'core/billings/form.html', {'form': form, 'title': 'Edit Billing', 'billing': billing})


def billing_delete(request, pk):
    Billing.objects.get(id=ObjectId(pk)).delete()
    messages.success(request, 'Billing deleted.')
    return redirect('billing_list')


# ──────────────────────────────────────────
# INVENTORY
# ──────────────────────────────────────────

def inventory_list(request):
    items = Inventory.objects.all()
    return render(request, 'core/inventory/list.html', {'items': items})


def inventory_create(request):
    if request.method == 'POST':
        form = InventoryForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            Inventory(
                item_name=d['item_name'],
                category=d['category'],
                quantity=d['quantity'],
                unit=d['unit'],
                unit_price=d['unit_price'],
                supplier=d.get('supplier', ''),
                expiration_date=_to_datetime(d['expiration_date'].strftime('%Y-%m-%d')) if d.get('expiration_date') else None,
                reorder_level=d.get('reorder_level', 10),
            ).save()
            messages.success(request, 'Inventory item added.')
            return redirect('inventory_list')
    else:
        form = InventoryForm()
    return render(request, 'core/inventory/form.html', {'form': form, 'title': 'Add Inventory Item'})


def inventory_edit(request, pk):
    item = Inventory.objects.get(id=ObjectId(pk))
    if request.method == 'POST':
        form = InventoryForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            item.item_name       = d['item_name']
            item.category        = d['category']
            item.quantity        = d['quantity']
            item.unit            = d['unit']
            item.unit_price      = d['unit_price']
            item.supplier        = d.get('supplier', '')
            item.expiration_date = _to_datetime(d['expiration_date'].strftime('%Y-%m-%d')) if d.get('expiration_date') else None
            item.reorder_level   = d.get('reorder_level', 10)
            item.save()
            messages.success(request, 'Inventory updated.')
            return redirect('inventory_list')
    else:
        initial = {
            'item_name':       item.item_name,
            'category':        item.category,
            'quantity':        item.quantity,
            'unit':            item.unit,
            'unit_price':      item.unit_price,
            'supplier':        item.supplier,
            'expiration_date': item.expiration_date.strftime('%Y-%m-%d') if item.expiration_date else '',
            'reorder_level':   item.reorder_level,
        }
        form = InventoryForm(initial=initial)
    return render(request, 'core/inventory/form.html', {'form': form, 'title': 'Edit Inventory Item', 'item': item})


def inventory_delete(request, pk):
    Inventory.objects.get(id=ObjectId(pk)).delete()
    messages.success(request, 'Item deleted.')
    return redirect('inventory_list')


# ══════════════════════════════════════════
# REPORTS
# ══════════════════════════════════════════

def report_appointments_by_patient(request):
    """Report 1: List appointments by patient."""
    patients = Patient.objects.all()
    selected_patient = None
    appointments = []

    patient_id = request.GET.get('patient_id')
    if patient_id:
        try:
            selected_patient = Patient.objects.get(id=ObjectId(patient_id))
            appointments = Appointment.objects(patient=selected_patient).order_by('-scheduled_at')
        except Exception:
            pass

    return render(request, 'core/reports/appointments_by_patient.html', {
        'patients': patients,
        'selected_patient': selected_patient,
        'appointments': appointments,
    })


def report_appointments_by_doctor(request):
    """Report 2: List appointments by doctor."""
    doctors = Doctor.objects.all()
    selected_doctor = None
    appointments = []

    doctor_id = request.GET.get('doctor_id')
    if doctor_id:
        try:
            selected_doctor = Doctor.objects.get(id=ObjectId(doctor_id))
            appointments = Appointment.objects(doctor=selected_doctor).order_by('-scheduled_at')
        except Exception:
            pass

    return render(request, 'core/reports/appointments_by_doctor.html', {
        'doctors': doctors,
        'selected_doctor': selected_doctor,
        'appointments': appointments,
    })


def report_billing_history_by_patient(request):
    """Report 3: Billing history by patient."""
    patients = Patient.objects.all()
    selected_patient = None
    billings = []
    total_amount = 0
    total_paid = 0

    patient_id = request.GET.get('patient_id')
    if patient_id:
        try:
            selected_patient = Patient.objects.get(id=ObjectId(patient_id))
            billings = Billing.objects(patient=selected_patient).order_by('-billing_date')
            total_amount = sum(b.amount for b in billings)
            total_paid   = sum(b.amount_paid for b in billings)
        except Exception:
            pass

    return render(request, 'core/reports/billing_history.html', {
        'patients':         patients,
        'selected_patient': selected_patient,
        'billings':         billings,
        'total_amount':     total_amount,
        'total_paid':       total_paid,
        'total_balance':    total_amount - total_paid,
    })


def report_near_expiration(request):
    """Report 4: Inventory items near expiration (within 90 days)."""
    days = int(request.GET.get('days', 90))
    threshold = datetime.utcnow() + timedelta(days=days)
    items = Inventory.objects(
        expiration_date__lte=threshold,
        expiration_date__gt=datetime.utcnow()
    ).order_by('expiration_date')
    expired = Inventory.objects(expiration_date__lte=datetime.utcnow()).order_by('expiration_date')

    return render(request, 'core/reports/near_expiration.html', {
        'items': items,
        'expired': expired,
        'days': days,
    })


def report_unpaid_billings(request):
    """Report 5: Unpaid billing records."""
    billings = Billing.objects(payment_status__in=['Unpaid', 'Partial']).order_by('due_date')
    total_outstanding = sum((b.amount - b.amount_paid) for b in billings)

    return render(request, 'core/reports/unpaid_billings.html', {
        'billings': billings,
        'total_outstanding': total_outstanding,
    })
