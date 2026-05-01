from mongoengine import (
    Document, StringField, DateTimeField, FloatField,
    BooleanField, IntField, ReferenceField, CASCADE
)
from datetime import datetime


class Patient(Document):
    """Patient collection."""
    full_name       = StringField(required=True, max_length=150)
    dob             = DateTimeField(required=True)
    gender          = StringField(required=True, choices=['Male', 'Female', 'Other'])
    phone           = StringField(required=True, max_length=20)
    email           = StringField(max_length=254)
    address         = StringField(max_length=300)
    blood_type      = StringField(max_length=5, choices=['A+','A-','B+','B-','AB+','AB-','O+','O-','Unknown'])
    allergies       = StringField(max_length=500)
    created_at      = DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'patients', 'ordering': ['-created_at']}

    def __str__(self):
        return self.full_name


class Doctor(Document):
    """Doctor collection."""
    full_name       = StringField(required=True, max_length=150)
    specialization  = StringField(required=True, max_length=150)
    phone           = StringField(required=True, max_length=20)
    email           = StringField(max_length=254)
    license_number  = StringField(required=True, max_length=50)
    department      = StringField(max_length=100)
    created_at      = DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'doctors', 'ordering': ['-created_at']}

    def __str__(self):
        return f"Dr. {self.full_name}"


class Appointment(Document):
    """Appointment collection."""
    STATUS_CHOICES = ['Scheduled', 'Completed', 'Cancelled', 'No-show']

    patient         = ReferenceField(Patient, required=True, reverse_delete_rule=CASCADE)
    doctor          = ReferenceField(Doctor, required=True, reverse_delete_rule=CASCADE)
    scheduled_at    = DateTimeField(required=True)
    reason          = StringField(required=True, max_length=500)
    status          = StringField(required=True, choices=STATUS_CHOICES, default='Scheduled')
    notes           = StringField(max_length=1000)
    created_at      = DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'appointments', 'ordering': ['-scheduled_at']}


class Billing(Document):
    """Billing collection."""
    PAYMENT_STATUS  = ['Paid', 'Unpaid', 'Partial', 'Waived']
    PAYMENT_METHOD  = ['Cash', 'Card', 'Insurance', 'Bank Transfer', 'Other']

    patient         = ReferenceField(Patient, required=True, reverse_delete_rule=CASCADE)
    appointment     = ReferenceField(Appointment, null=True, blank=True)
    description     = StringField(required=True, max_length=500)
    amount          = FloatField(required=True, min_value=0)
    amount_paid     = FloatField(default=0.0, min_value=0)
    payment_status  = StringField(required=True, choices=PAYMENT_STATUS, default='Unpaid')
    payment_method  = StringField(choices=PAYMENT_METHOD, default='Cash')
    billing_date    = DateTimeField(default=datetime.utcnow)
    due_date        = DateTimeField()
    created_at      = DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'billings', 'ordering': ['-billing_date']}


class Inventory(Document):
    """Inventory (medical supplies/drugs) collection."""
    CATEGORY_CHOICES = ['Medicine', 'Equipment', 'Consumable', 'PPE', 'Other']

    item_name       = StringField(required=True, max_length=200)
    category        = StringField(required=True, choices=CATEGORY_CHOICES)
    quantity        = IntField(required=True, min_value=0)
    unit            = StringField(required=True, max_length=30)   # e.g. "tablets", "boxes"
    unit_price      = FloatField(required=True, min_value=0)
    supplier        = StringField(max_length=150)
    expiration_date = DateTimeField()
    reorder_level   = IntField(default=10)
    created_at      = DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'inventory', 'ordering': ['-created_at']}
