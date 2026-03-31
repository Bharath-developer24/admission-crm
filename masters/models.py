from django.db import models

class Institution(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=20, unique=True)


class Campus(models.Model):
    name = models.CharField(max_length=255)
    institution = models.ForeignKey(Institution, on_delete=models.CASCADE)


class Department(models.Model):
    name = models.CharField(max_length=255)
    campus = models.ForeignKey(Campus, on_delete=models.CASCADE)


class Program(models.Model):
    COURSE_TYPES = [("UG", "UG"), ("PG", "PG")]
    ENTRY_TYPES = [("REGULAR", "Regular"), ("LATERAL", "Lateral")]

    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    intake = models.IntegerField()
    course_type = models.CharField(max_length=10, choices=COURSE_TYPES)
    entry_type = models.CharField(max_length=10, choices=ENTRY_TYPES)


class Quota(models.Model):
    QUOTA_TYPES = [
        ("KCET", "KCET"),
        ("COMEDK", "COMEDK"),
        ("MGMT", "Management"),
    ]

    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name="quotas")
    quota_type = models.CharField(max_length=20, choices=QUOTA_TYPES)
    total_seats = models.IntegerField()
    filled_seats = models.IntegerField(default=0)

    class Meta:
        unique_together = ("program", "quota_type")