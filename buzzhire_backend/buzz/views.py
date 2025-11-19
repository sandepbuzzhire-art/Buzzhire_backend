from rest_framework.response import Response
from rest_framework.views import APIView
from .services.pipeline_service import get_pipeline_counts
from django.db import connection


# Create your views here.
from rest_framework import generics
from .models import CandidateProfile
from .serializers import CandidateProfileSerializer

class CandidateListCreate(generics.ListCreateAPIView):
    queryset = CandidateProfile.objects.all()
    serializer_class = CandidateProfileSerializer

class CandidateDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = CandidateProfile.objects.all()
    serializer_class = CandidateProfileSerializer




class PipelineCounts(APIView):
    def get(self, request, job_id):
        data = get_pipeline_counts(job_id)
        return Response(data)
    


class UpcomingInterviews(APIView):
    def get(self, request):
        query = """
            SELECT e.*, 
                   rp.name AS recruiter, 
                   cp.name AS candidate
            FROM event e
            JOIN event_participants ep ON ep.event_id = e.id
            LEFT JOIN recruiter_profile rp ON rp.id = ep.recruiter_id
            LEFT JOIN candidate_profile cp ON cp.id = ep.candidate_id
            WHERE e.start_time >= NOW()
            ORDER BY e.start_time;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()

        return Response(rows)