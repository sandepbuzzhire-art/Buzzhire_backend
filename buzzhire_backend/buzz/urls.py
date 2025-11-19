from django.urls import path
from .views import CandidateListCreate, CandidateDetail, PipelineCounts, UpcomingInterviews

urlpatterns = [
    path("candidates/", CandidateListCreate.as_view()),
    path("candidates/<str:pk>/", CandidateDetail.as_view()),
    path("pipeline/<str:job_id>/counts/", PipelineCounts.as_view()),
    path("interviews/upcoming/", UpcomingInterviews.as_view()),


]
