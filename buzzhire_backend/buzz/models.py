from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


#

# ============================
#   OTHER TABLES
# ============================
class CandidateProfile(models.Model):
    id = models.CharField(primary_key=True, max_length=30)
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    current_ctc = models.DecimalField(max_digits=10, decimal_places=2)
    expected_ctc = models.DecimalField(max_digits=10, decimal_places=2)
    notice_period = models.IntegerField()
    total_experience = models.DecimalField(max_digits=5, decimal_places=2)
    location = models.CharField(max_length=100)
    resume_link = models.TextField(blank=True, null=True)
    current_company = models.CharField(max_length=100, blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    education = models.TextField(blank=True, null=True)
    job_title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "candidate_profile"


class RecruiterProfile(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "recruiter_profile"


class Event(models.Model):
    title = models.CharField(max_length=255)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "event"


class EventParticipants(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    recruiter = models.ForeignKey(RecruiterProfile, null=True, blank=True, on_delete=models.SET_NULL)
    candidate = models.ForeignKey(CandidateProfile, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = "event_participants"
