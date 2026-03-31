from django.db import transaction
from masters.models import Quota
from admissions.models import Admission

@transaction.atomic
def allocate_seat(applicant, program, quota):
    quota = Quota.objects.select_for_update().get(id=quota.id)

    if quota.filled_seats >= quota.total_seats:
        raise Exception("Quota full")

    quota.filled_seats += 1
    quota.save()

    return Admission.objects.create(
        applicant=applicant,
        program=program,
        quota=quota
    )