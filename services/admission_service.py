from admissions.models import Admission

def generate_admission_number(admission):
    count = Admission.objects.filter(
        program=admission.program,
        quota=admission.quota,
        status="CONFIRMED"
    ).count() + 1

    return f"INST/2026/{admission.program.course_type}/{admission.program.name}/{admission.quota.quota_type}/{count:04d}"


def confirm_admission(admission):
    if admission.fee_status != "PAID":
        raise Exception("Fee not paid")

    if admission.admission_number:
        raise Exception("Already confirmed")

    admission.admission_number = generate_admission_number(admission)
    admission.status = "CONFIRMED"
    admission.save()

    return admission