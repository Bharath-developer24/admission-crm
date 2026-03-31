from django.db import models

class Applicant(models.Model):
    CATEGORY_CHOICES = [
        ("GM", "GM"),
        ("SC", "SC"),
        ("ST", "ST"),
    ]

    DOCUMENT_STATUS = [
        ("PENDING", "Pending"),
        ("SUBMITTED", "Submitted"),
        ("VERIFIED", "Verified"),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    marks = models.FloatField()
    entry_type = models.CharField(max_length=20)
    quota_type = models.CharField(max_length=20)
    document_status = models.CharField(max_length=20, choices=DOCUMENT_STATUS, default="PENDING")