from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from applicants.models import Applicant
from masters.models import Program, Quota
from admissions.models import Admission

from services.allocation_service import allocate_seat
from services.admission_service import confirm_admission


class AllocateSeatAPI(APIView):
    def post(self, request):
        applicant = Applicant.objects.get(id=request.data["applicant_id"])
        program = Program.objects.get(id=request.data["program_id"])
        quota = Quota.objects.get(id=request.data["quota_id"])

        admission = allocate_seat(applicant, program, quota)

        return Response({"admission_id": admission.id})


class ConfirmAdmissionAPI(APIView):
    def post(self, request):
        admission = Admission.objects.get(id=request.data["admission_id"])
        admission.fee_status = "PAID"
        admission.save()

        admission = confirm_admission(admission)

        return Response({
            "admission_number": admission.admission_number
        })