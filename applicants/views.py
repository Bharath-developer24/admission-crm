from rest_framework.viewsets import ModelViewSet
from .models import Applicant
from .serializers import ApplicantSerializer

class ApplicantViewSet(ModelViewSet):
    queryset = Applicant.objects.all()
    serializer_class = ApplicantSerializer