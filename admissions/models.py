from django.db import models
from applicants.models import Applicant
from masters.models import Program, Quota

class Admission(models.Model):
    STATUS = [
        ("ALLOCATED", "Allocated"),
        ("CONFIRMED", "Confirmed"),
    ]

    FEE_STATUS = [
        ("PENDING", "Pending"),
        ("PAID", "Paid"),
    ]

    applicant = models.ForeignKey(Applicant, on_delete=models.CASCADE)
    program = models.ForeignKey(Program, on_delete=models.CASCADE)
    quota = models.ForeignKey(Quota, on_delete=models.CASCADE)

    admission_number = models.CharField(max_length=100, unique=True, null=True, blank=True)
    fee_status = models.CharField(max_length=20, choices=FEE_STATUS, default="PENDING")
    status = models.CharField(max_length=20, choices=STATUS, default="ALLOCATED")

    created_at = models.DateTimeField(auto_now_add=True)