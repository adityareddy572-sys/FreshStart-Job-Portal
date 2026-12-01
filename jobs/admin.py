from django.contrib import admin
from .models import JobApplication, SavedJob


# JOB APPLICATION ADMIN
@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'job_title',
        'company',
        'user',
        'status',
        'applied_at',
    )

    list_editable = ('status',)

    list_filter = ('status',)

    search_fields = ('job_title', 'company', 'user__username')


# SAVED JOB ADMIN
@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'job_title',
        'company',
        'location',
        'user',
        'saved_at',
    )

    list_filter = ('location',)

    search_fields = ('job_title', 'company', 'user__username')